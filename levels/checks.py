"""Level validation and the balance report. findings() runs every check on a
compiled level and sorts the messages: playability (the map is broken: lines
crossing, things stuck or in the void, unreachable exit, secrets or monsters,
softlocks, unknown textures), style (house rules: sunken hazards, whole
pictures, no medusa, no running jump to the exit) and warnings. build()
decides what fails. Messages name sectors and coordinates, so they stay the
same across rebuilds (level modules list known ones in KNOWN_ISSUES).

Reachability comes from levels.reach, run once on the map lumps as built."""
import re
from collections import defaultdict, deque
from dataclasses import dataclass, field

from .doom2 import (ACTORS, AMMO_PICKUPS, ARMOR_PICKUPS, BOSSBRAIN, DAMAGE_PER_AMMO, DAMAGING, DROPS,
                    HEALTH_PICKUPS, KEEN, LABELS, LINE_SPECIALS, MAX_STEP, MONSTERS, PLAYER1, PLAYERS, SECRET_AREA,
                    SOLIDS, START_AMMO, THING_GAMES, THING_NAMES, is_decal)
from .measure import check_sector_overlaps
from .model import ALL, DOOR, NO_TEX, THING_BITS, crossings, floor_movers, floor_range, seg_dist
from .reach import BOSS, EXITS, solve, umapinfo_boss
from .wad import IWAD_VARS, IWADS, iwad_textures, umapinfo_keys
from .wadmap import ML_BLOCKING, ML_BLOCKMONSTERS, MULTI_ONLY, SKILLS, parse

GAMES = {"doom": "DOOM", "doom2": "DOOM II"}


@dataclass
class Findings:
    playability: list[str] = field(default_factory=list)
    style: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    # (wadmap.Map, reach.Model, its run) for the measurements; None without a player 1 start.
    reach: tuple | None = field(default=None, repr=False, compare=False)


_iwads = {}


def level_textures(level):
    """iwad_textures of the level's game IWAD plus its RESOURCES (cached), or
    None if that IWAD isn't set."""
    key = (level.game, tuple(level.resources))
    if key not in _iwads:
        _iwads[key] = iwad_textures(IWADS[level.game], level.resources)
    return _iwads[key]


def findings(level, compiled) -> Findings:
    """Every check on a level and its compile_level() output."""
    found = Findings()
    m = parse(level.game, level.map, dict(compiled.lumps[1:]))
    names = list(level.sectors)   # SECTORS lump order
    found.playability += (crossings(compiled.lines) + check_sector_overlaps(level)
                          + check_things(m, names))
    check_types(m, found)
    iwad = level_textures(level)
    if iwad is None:
        found.warnings.append(f"no {level.game}.wad at {IWAD_VARS[level.game]}={IWADS[level.game]} "
                              "(set it in .env, see .env.example); skipping texture checks")
    else:
        check_textures(level, compiled.lines, compiled.sides, iwad, found)
    check_slot(level, m, names, found, iwad[0] if iwad else None)
    p1 = next((t for t in reversed(m.things) if t.type == PLAYER1), None)   # earlier ones are voodoo dolls
    if p1 is None or m.sector_of_point(p1.x, p1.y) is None:
        found.playability.append("no player 1 start inside a sector")
    else:
        sizes = iwad[0] if iwad else {}
        try:
            boss = umapinfo_boss(level.umapinfo)
        except ValueError as e:
            found.playability.append(f"UMAPINFO {e}")
            boss = None
        md, res = solve(m, (sizes, next(iter(sizes.values()))[1] if sizes else 0), boss)
        found.reach = (m, md, res)
        check_reach(level, md, res, names, found)
    found.style += check_hazards(level, compiled.lines) + check_light_floors(compiled.lines)
    return found


def _thing(t):
    return f"{THING_NAMES.get(t.type, t.type)} at {t.x},{t.y}"


def _sector_of(m, x, y):
    """Sector index at (x, y); a point on a line counts as on its front side."""
    o = m.sector_of_point(x, y)
    if o is None:
        o = next((m.sides[l.front].sector for l in m.lines
                  if seg_dist((x, y), m.verts[l.v1], m.verts[l.v2]) == 0), None)
    return o


def _skills(t):
    return "" if t.flags & MULTI_ONLY else "".join(sk for sk in ALL if t.flags & THING_BITS[sk])


def check_things(m, names):
    """Things sit inside a sector; actors fit under its ceiling (a closed
    door has no room), don't clip walls, steps or closed doors, and don't
    overlap each other."""
    errors = []
    lines = [(m.verts[l.v1], m.verts[l.v2], l.flags, *m.line_sectors(l)) for l in m.lines]
    for t in m.things:
        o = _sector_of(m, t.x, t.y)
        if o is None:
            errors.append(f"{_thing(t)} is in the void")
            continue
        actor = ACTORS.get(t.type)
        if actor is None:
            continue
        s = m.sectors[o]
        if s.ceil - s.floor < actor.height:
            errors.append(f"{_thing(t)} lacks headroom in {names[o]}")
        block = ML_BLOCKING if t.type in PLAYERS else ML_BLOCKING | ML_BLOCKMONSTERS
        for p, q, flags, f, b in lines:
            d = seg_dist((t.x, t.y), p, q)
            if d >= actor.radius or f == b:
                continue
            if b is None or flags & block:
                errors.append(f"{_thing(t)} clips wall {p}-{q} ({d:.0f}<{actor.radius})")
                continue
            n = m.sectors[b if f == o else f]
            if (not actor.flies and n.floor - s.floor > MAX_STEP
                    or min(n.ceil, s.ceil) - max(n.floor, s.floor) < actor.height):
                errors.append(f"{_thing(t)} clips step/door {p}-{q}")
    return errors + check_overlaps(m)


def check_overlaps(m):
    """Actors that appear on a common skill don't overlap each other or a
    solid decoration. Doom blocks things as squares (|dx| and |dy| both
    under the summed radii), and overlapping ones start stuck."""
    radius = {**SOLIDS, **{t: a.radius for t, a in ACTORS.items()}}
    blockers = [t for t in m.things if t.type in radius]
    errors = []
    for i, a in enumerate(blockers):
        for b in blockers[i + 1:]:
            if a.type not in ACTORS and b.type not in ACTORS:
                continue
            actor, other = (a, b) if a.type in ACTORS else (b, a)
            shared = "".join(sk for sk in _skills(a) if sk in _skills(b))
            reach = radius[a.type] + radius[b.type]
            if shared and abs(a.x - b.x) < reach and abs(a.y - b.y) < reach:
                errors.append(f"{_thing(actor)} overlaps {_thing(other)} on skills {shared}")
    return errors


def check_types(m, found):
    """Thing types exist in the map's game; non-vanilla thing types and line
    actions are warnings (the checks don't know what they do)."""
    for t in m.things:
        if t.type not in THING_NAMES:
            found.warnings.append(f"thing type {t.type} at {t.x},{t.y} isn't a vanilla thing")
        elif m.game not in THING_GAMES[t.type]:
            found.playability.append(f"{_thing(t)} doesn't exist in {GAMES[m.game]}")
    unknown = defaultdict(list)
    for ln in m.lines:
        if ln.special and ln.special not in LINE_SPECIALS:
            unknown[ln.special].append(f"{m.verts[ln.v1]}-{m.verts[ln.v2]}")
    for action, places in sorted(unknown.items()):
        more = f" (+{len(places) - 1} more)" if len(places) > 1 else ""
        found.warnings.append(f"line action {action} isn't vanilla, at {places[0]}{more}")


# What the engine does by map slot unless the map's UMAPINFO entry says otherwise:
# id's g_game.c (G_WorldDone, G_DoCompleted, G_DoLoadLevel) and p_enemy.c
# (A_BossDeath), and the UMAPINFO spec's "Default handling".
TEXT_AFTER = {   # DOOM II's text screens after the normal exit, by how they open
    "MAP06": "YOU HAVE ENTERED DEEPLY INTO THE INFESTED STARPORT", "MAP11": "YOU HAVE WON!",
    "MAP20": "YOU ARE AT THE CORRUPT HEART OF THE CITY", "MAP30": "THE HORRENDOUS VISAGE OF THE BIGGEST DEMON",
}
TEXT_AFTER_SECRET = {"MAP15": "CONGRATULATIONS, YOU'VE FOUND THE SECRET LEVEL!",
                     "MAP31": "CONGRATULATIONS, YOU'VE FOUND THE SUPER SECRET LEVEL!"}
DOOM2_SECRET_SLOTS = ("MAP15", "MAP31")
DOOM_SECRET_FROM = {1: 3, 2: 5, 3: 6, 4: 2}   # episode -> ExMy whose secret exit is id's; ExM9 returns to ExM(y+1)
BOSS_VERBS = {"floor_LnF": "lowers", "floor_tex": "raises", "door_open": "opens"}


def slot_sky(level):
    """(sky texture, where it comes from): the UMAPINFO skytexture, else the
    slot's default (ports set it per map; vanilla DOOM II only when a game
    starts, so there it never changes in play)."""
    info = level.umapinfo
    if isinstance(info, str):
        found = re.search(r'(?im)^\s*skytexture\s*=\s*"([^"]+)"', info)
        sky = found.group(1) if found else None
    else:
        sky = next((v for k, v in info.items() if k.lower() == "skytexture"), None)
    if sky:
        return sky.upper(), "UMAPINFO skytexture"
    if level.game == "doom":
        return f"SKY{level.map[1]}", f"DOOM's sky for episode {level.map[1]}; UMAPINFO skytexture changes it"
    n = int(level.map[3:])
    first, last, sky = (1, 11, "SKY1") if n < 12 else (12, 20, "SKY2") if n < 21 else (21, 32, "SKY3")
    return sky, f"DOOM II's default for MAP{first:02}-MAP{last:02}; UMAPINFO skytexture changes it"


def check_slot(level, m, names, found, textures=None):
    """Warnings where what the engine does by slot would surprise the map:
    DOOM II's text screens after MAP06/11/20/30 and the MAP15/31 secret exits
    with no UMAPINFO text of the set's own; a secret exit from a slot with no
    secret level, or with no UMAPINFO nextsecret; boss deaths (the slot's
    built-in rules, or UMAPINFO bossactions in their place) that also move
    sectors a line moves, end a level that has its own exit, replace a
    built-in rule the map's tagged sectors relied on, or need a monster that
    is missing on some skill. A scratch build (level.scratch) isn't in its
    slot, so it only gets the UMAPINFO checks: an unknown skytexture is a
    playability finding (with `textures`, the IWAD's), and a quoted "clear"
    a warning."""
    slot, info, keys = level.map, level.umapinfo, umapinfo_keys(level.umapinfo)
    warn = found.warnings.append
    sky, source = slot_sky(level)
    if textures is not None and source == "UMAPINFO skytexture" and sky not in textures:
        found.playability.append(f"UMAPINFO skytexture {sky}: unknown texture")
    if isinstance(info, dict):
        for k, v in info.items():
            if k.lower() in ("intertext", "intertextsecret") and v.strip().lower() == "clear":
                warn(f'UMAPINFO {k} = "clear" is written quoted (the dict form quotes every value), so ports '
                     f"show the word; write the entry as a string body for {k} = clear")
    if level.scratch:
        return
    exits = {EXITS[ln.special] for ln in m.lines if ln.special in EXITS}
    if level.game == "doom2":
        if slot in TEXT_AFTER and "intertext" not in keys:
            warn(f'DOOM II shows its own text screen after {slot} ("{TEXT_AFTER[slot]} ..."); set UMAPINFO '
                 "intertext to the set's own text, or intertext = clear for none")
        if slot in TEXT_AFTER_SECRET and "secret_exit" in exits and "intertextsecret" not in keys:
            warn(f'DOOM II shows its own text screen after {slot}\'s secret exit ("{TEXT_AFTER_SECRET[slot]} ..."); '
                 "set UMAPINFO intertextsecret, or intertextsecret = clear for none")
    if "secret_exit" in exits:
        if level.game == "doom2" and slot not in DOOM2_SECRET_SLOTS:
            warn(f"without UMAPINFO, DOOM II only has secret exits on MAP15 and MAP31: the one on {slot} reloads "
                 f"{slot} (or goes to MAP01 if the game was started there)")
        if level.game == "doom":
            ep, n = int(slot[1]), int(slot[3])
            parent = DOOM_SECRET_FROM.get(ep)
            if parent and n not in (parent, 9):
                a, b = (parent + 1, n) if n > parent else (n + 1, parent)
                maps = f"E{ep}M{a}" if a == b else f"E{ep}M{a}-E{ep}M{b}"
                span = f"replays {maps}" if n > parent else f"skips {maps}"
                warn(f"without UMAPINFO, every secret exit in DOOM leads to E{ep}M9, which returns to "
                     f"E{ep}M{parent + 1}: from {slot} that {span}")
        if info and "nextsecret" not in keys:
            warn(f"in UMAPINFO ports the secret exit on {slot} goes where the normal exit does: its UMAPINFO "
                 "entry has no nextsecret")
    check_boss_rules(level, m, names, exits, warn)


def check_boss_rules(level, m, names, exits, warn):
    """check_slot's boss-death part. A UMAPINFO bossaction replaces the slot's
    A_BossDeath rules (not the Icon of Sin's or Keen's deaths, which aren't
    A_BossDeath). Sectors nothing moves on this slot, tagged as another slot's
    boss rule would move them, are a map built for that slot."""
    slot = level.map
    try:
        bossaction = umapinfo_boss(level.umapinfo)
    except ValueError:
        return   # findings() reports it
    builtin = [b for b in BOSS.get(slot, []) if not b[0] & {BOSSBRAIN, KEEN}]
    tagged = defaultdict(list)
    for o, s in enumerate(m.sectors):
        if s.tag:
            tagged[s.tag].append(names[o])
    line_tags = {ln.tag for ln in m.lines if ln.special and ln.tag}

    def skills(types):
        return [sk for sk, bit in SKILLS.items() if any(t.type in types and t.on(bit) for t in m.things)]

    def who(types):
        return " or ".join(LABELS[t] for t in sorted(types))

    def does(act, tag):
        if act == "exit":
            return "ends the level"
        return f"{BOSS_VERBS.get(act, 'moves')} the sectors tagged {tag} ({', '.join(tagged[tag])})"

    if bossaction is not None:
        kept = {(frozenset(t), a, g) for t, a, g in bossaction}
        for types, act, tag in builtin:
            if (frozenset(types), act, tag) not in kept and skills(types) and (act == "exit" or tagged[tag]):
                warn(f"{slot}'s UMAPINFO bossaction replaces the slot's built-in boss rule: killing the last "
                     f"{who(types)} no longer {does(act, tag)}")
    else:
        for types, act, tag in builtin:
            if not skills(types):
                continue
            if act == "exit" and "exit" in exits:
                warn(f"{slot}'s built-in boss rule ends the level when the last {who(types)} dies, whatever is "
                     "left; UMAPINFO bossaction = clear turns it off")
            elif act != "exit" and tagged[tag] and tag in line_tags:
                warn(f"{slot}'s built-in boss rule {does(act, tag)} when the last {who(types)} dies, and a line "
                     f"moves tag {tag} too")
    active = builtin if bossaction is None else bossaction
    moved = line_tags | {tag for _, act, tag in active if act != "exit"}
    for tag in sorted(set(tagged) - moved):
        for s, rs in BOSS.items():
            for types, act, t in rs:
                if s != slot and s.startswith("MAP") == slot.startswith("MAP") and t == tag and act != "exit" \
                        and skills(types):
                    warn(f"nothing on {slot} moves the sectors tagged {tag} ({', '.join(tagged[tag])}): {s}'s "
                         f"boss rule {BOSS_VERBS.get(act, 'moves')} them when the last {who(types)} dies")
    for types, act, tag in active:
        relies = "exit" not in exits if act == "exit" else (tagged[tag] and tag not in line_tags)
        missing = [sk for sk in SKILLS if sk not in skills(types)]
        if relies and missing:
            on = "any skill" if len(missing) == len(SKILLS) else " or ".join(missing)
            warn(f"on {slot} only the last {who(types)}'s death {does(act, tag)}, and there's no "
                 f"{who(types)} on {on}")


def check_reach(level, md, res, names, found):
    """With the reach model's run: every MUST_REACH sector, secret and the
    exit can be reached (a running jump to the exit is a style finding);
    every monster can be reached or walk (fly) to where the player can go,
    firing the walk lines monsters fire (100% kills; a sniper the player can
    only shoot at fails this too; the boss brain and Keen are shot); and
    the exit can still be reached from every damaging floor the player can
    get onto (no softlock in a pit of nukage)."""
    R = res["R"]
    reached = {md.nsec[r] for r in R}
    found.playability += [f"unreachable: {n}" for n in level.must_reach if names.index(n) not in reached]
    found.playability += [f"secret {names[o]} is unreachable" for o, s in enumerate(md.m.sectors)
                          if s.special == SECRET_AREA and o not in reached]
    base, man, keys = md.final_state(res)
    for t in md.m.things:
        if t.type not in MONSTERS or t.type in (BOSSBRAIN, KEEN) or not _skills(t):   # shot, never met
            continue
        r = md.region_of_point(t.x, t.y)
        if r is None or r in R:
            continue
        if not R & md.monster_closure(res, r, ACTORS[t.type]):
            found.playability.append(f"{_thing(t)} in {names[md.nsec[r]]} can't be reached and can't "
                                     f"come to the player")
    if not (any(kind == "exit" for kind, _, _ in md.exits) or md.exit_sectors
            or any(act == "exit" for _, act, _ in md.boss)):
        found.playability.append("no exit")
        return
    ex = md.normal_exit(res)
    if ex is None:
        found.playability.append("the exit can't be reached")
        return
    if md.use_jumps:
        found.style.append(f"the exit (from {names[md.nsec[ex[1]]]}) can only be reached with a running jump")
    # Regions the exit can be reached from at the end, by walking back from it.
    into = defaultdict(set)
    for a in R:
        for b, _, _ in md.moves(a, base, man, keys):
            into[b].add(a)
    out, q = {ex[1]}, deque([ex[1]])
    while q:
        for a in into[q.popleft()] - out:
            out.add(a)
            q.append(a)
    pits = {md.nsec[r] for r in R - out if md.sec(r).special in DAMAGING}
    found.playability += [f"damaging floor {names[o]} is a softlock: the exit can't be reached from it"
                          for o in sorted(pits, key=lambda o: names[o])]


def check_hazards(level, lines):
    """Damaging floors sit below every neighbour that isn't damaging, so the
    hazard reads as a pit (and Romero's rule 1 holds)."""
    bad = set()
    for l in lines:
        if l.back and (l.front.special in DAMAGING) != (l.back.special in DAMAGING):
            h, n = (l.front, l.back) if l.front.special in DAMAGING else (l.back, l.front)
            if n.floor <= h.floor:
                bad.add((h.name, h.floor, n.name, n.floor))
    return [f"damaging floor {h} ({hf}) isn't below its neighbour {n} ({nf})" for h, hf, n, nf in sorted(bad)]


# Light flats whose lights are spots on a dark field: (grid the pattern repeats on, each spot's pixel box
# u1, v1, u2, v2 in the 64x64 flat, measured in doom2.wad). Flats are pinned to the world, pixel
# (x mod 64, -y mod 64) (R_MapPlane), so a floor edge off that grid can run through a light, and a
# floor whose middle is off the pattern's middle shows its lights off-centre.
SPOT_LIGHTS = {
    "TLITE6_1": (64, [(18, 18, 45, 45)]),   # one diamond in the middle of the tile
    "TLITE6_4": (64, [(18, 18, 45, 45)]),
    "TLITE6_5": (32, [(u, v, u + 10, v + 10) for u in (11, 43) for v in (11, 43)]),   # four lamps
    "TLITE6_6": (32, [(u, v, u + 10, v + 10) for u in (11, 43) for v in (11, 43)]),
}


def cuts_spot(p, q, spots):
    """Whether segment p-q runs through the inside of a spot. Pixel box u1..u2
    covers u1 <= u < u2 + 1, so an edge along a spot's border leaves it whole."""
    (x1, y1), (x2, y2) = p, q
    n = max(1, round(4 * max(abs(x2 - x1), abs(y2 - y1))))
    for i in range(n + 1):
        u, v = (x1 + (x2 - x1) * i / n) % 64, -(y1 + (y2 - y1) * i / n) % 64
        if any(u1 < u < u2 + 1 and v1 < v < v2 + 1 for u1, v1, u2, v2 in spots):
            return True
    return False


def check_light_floors(lines):
    """A floor in a spot-light flat (TLITE6_1's diamond, TLITE6_5's four
    lamps) shows its lights whole and centred: no edge where the floor ends
    (a wall, a step, another flat, a floor that moves) runs through one, and
    the box of those edges is centred on the pattern (a multiple of half its
    grid), so a pedestal's diamond sits in its middle."""
    movers = floor_movers(lines)
    edges_of, cut = defaultdict(list), defaultdict(list)
    for l in lines:
        for s in (l.front, l.back):
            if s is None or s.ftex not in SPOT_LIGHTS:
                continue
            o = l.other(s)
            if o is s or (o is not None and o.ftex == s.ftex
                          and floor_range(o, lines, movers) == floor_range(s, lines, movers) == (s.floor, s.floor)):
                continue
            edges_of[s].append(l)
            if cuts_spot(l.v1, l.v2, SPOT_LIGHTS[s.ftex][1]):
                cut[s].append(l)
    out = []
    for s, ls in edges_of.items():
        grid = SPOT_LIGHTS[s.ftex][0]
        xs, ys = [p[0] for l in ls for p in (l.v1, l.v2)], [p[1] for l in ls for p in (l.v1, l.v2)]
        box = (min(xs), min(ys), max(xs), max(ys))
        fix = f"flats are pinned to the 64 grid, so put its edges on multiples of {grid}"
        if cut[s]:
            more = f" (+{len(cut[s]) - 1} more)" if len(cut[s]) > 1 else ""
            out.append(f"{s.name}: its {s.ftex} floor's lights are cut by its edge {cut[s][0].v1}-{cut[s][0].v2}"
                       f"{more}; {fix}")
        elif (box[0] + box[2]) % grid or (box[1] + box[3]) % grid:
            out.append(f"{s.name}: its {s.ftex} floor's lights are off-centre in its box {box}; {fix}")
    return out


def check_textures(level, lines, sides, iwad, found):
    """Every texture and flat exists (playability), pictures fit their walls
    and two-sided middle textures have no medusa (style), and textures tile
    cleanly (warnings). One message per place for a missing texture, else
    one per texture and problem."""
    textures, flats, medusa = iwad
    found.playability += [f"{s.name}: unknown flat {f}" for s in level.sectors.values()
                          for f in (s.ftex, s.ctex) if f not in flats]
    movers = floor_movers(lines)
    problems = defaultdict(list)   # (texture, message, Findings field) -> places
    for l, line_sides in zip(lines, sides):
        for sd in line_sides:
            me, other = sd.sector, (l.other(sd.sector) if l.back else None)
            if other is None:
                parts = [(sd.mid, me.ceil - me.floor, False)]
            else:
                is_door = other.kind == DOOR
                top = other.floor if is_door else other.ceil   # closed door: whole face shows
                span = (floor_range(other, lines, movers)[1] - floor_range(me, lines, movers)[0])
                parts = [(sd.upper, me.ceil - top, is_door), (sd.lower, span, False)]
                if sd.mid != NO_TEX and (problem := mid_fit(sd.mid, textures, medusa)):
                    problems[(sd.mid, *problem)].append(f"{me.name} {l.v1}-{l.v2}")
            for tex, h, door_face in parts:
                if tex == NO_TEX or h <= 0:
                    continue
                if problem := texture_fit(tex, h, l.length, textures):
                    msg, kind = problem
                    if door_face and kind == "style" and tex in textures and h > textures[tex][1]:
                        msg += (f"; give the door a recess {textures[tex][1]} tall on this side "
                                "(doorway()'s alcove or far_alcove, with alcove_height)")
                    problems[(tex, msg, kind)].append(f"{me.name} {l.v1}-{l.v2}")
    for (tex, msg, kind), places in problems.items():
        if kind == "playability":   # one per place, so KNOWN_ISSUES stays valid when other lines change
            found.playability += [f"{tex}: {msg}, at {p}" for p in places]
        else:
            more = f" (+{len(places) - 1} more)" if len(places) > 1 else ""
            getattr(found, kind).append(f"{tex}: {msg}, at {places[0]}{more}")


def mid_fit(tex, textures, medusa):
    """(message, Findings field) if `tex` can't hang in a two-sided line, else
    None. Vanilla draws it once, never tiled vertically, so its height is
    free: a short one leaves a gap above, a tall one is cut off at the
    ceiling."""
    if tex not in textures:
        return "unknown texture", "playability"
    if tex in medusa:
        return ("has columns made of several patches, which vanilla draws as garbage "
                "(the medusa effect) on a two-sided line"), "style"
    w = textures[tex][0]
    if w & (w - 1):
        return f"width {w} isn't a power of two; vanilla repeats only part of it", "warnings"
    return None


def texture_fit(tex, h, length, textures):
    """(message, Findings field) if `tex` doesn't fit a wall part `h` tall on
    a line `length` long, else None."""
    if tex not in textures:
        return "unknown texture", "playability"
    w, th = textures[tex]
    if is_decal(tex):
        if round(length) != w:
            return f"{w} wide but the line is {length:.0f}; a picture must be shown whole", "style"
        if not th - 8 <= h <= th:
            return f"{th} tall but the wall is {h}; a picture must be shown whole", "style"
        return None
    if w & (w - 1):
        return f"width {w} isn't a power of two; vanilla repeats only part of it", "warnings"
    if h > th and th != 128:
        return f"{th} tall on a {h}-tall wall; vanilla only tiles 128-tall textures cleanly", "warnings"
    return None


def balance_report(level):
    """Per-skill monster health against ammo damage, health and armor. Ammo
    counts the pistol start, pickups and monster drops; damage per unit is a
    rough average for hits (see DAMAGE_PER_AMMO). ITYTD doubles ammo.
    Multiplayer-only things don't count."""
    rows = ["skill  monsters  monster HP  ammo damage  ratio  health  armor"]
    for sk, label in zip(ALL, ("easy", "medium", "hard")):
        things = [t for t in level.things if sk in t.skills and "n" not in t.skills]
        monsters = [t for t in things if t.type in MONSTERS]
        hp = sum(ACTORS[t.type].health for t in monsters)
        ammo = defaultdict(int, START_AMMO)
        for t in things:
            for kind, n in AMMO_PICKUPS.get(t.type, {}).items():
                ammo[kind] += n
            for kind, n in DROPS.get(t.type, {}).items():
                ammo[kind] += n
        damage = sum(DAMAGE_PER_AMMO[k] * n for k, n in ammo.items())
        health = sum(HEALTH_PICKUPS.get(t.type, 0) for t in things)
        armor = sum(ARMOR_PICKUPS.get(t.type, 0) for t in things)
        rows.append(f"{label:<6} {len(monsters):>8}  {hp:>10}  {damage:>11}  {damage / max(hp, 1):>5.2f}"
                    f"  {health:>6}  {armor:>5}")
    return rows
