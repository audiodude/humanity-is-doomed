"""playtest.py --explore: play a map with no route, knowing only what the
player has seen, to find where players get lost.

    uv run --with vizdoom scripts/tools/playtest.py LEVEL --explore [--seed N] [--watch]

The explorer starts each map knowing nothing. It sees the way a player does:
rays across its 90-degree view, stopped by walls and shut doors, mark the
floor and lines it has seen, and keys count once they've been on screen.
Each time it has nothing to do it picks the cheapest thing it knows about,
by walking distance over floor it has seen:

  - an exit it has seen (a quarter of the distance: it's what the player is after)
  - a key it has seen, from a floor level with it or from beside the low
    ledge it's on (no more than the player's height up, as Doom picks
    things up) (a third)
  - a switch it hasn't pressed (two thirds), including a switch on a lift's
    edge when the lift is up against its ceiling, shut like a door; one that
    works when shot (a gun-activated line with a switch texture) it shoots
    ("shot" in the report). A switch that is a face (a gargoyle, a lion, a
    satyr: FACES) reads as decoration from afar: it's a switch to it only
    once it has seen it from within NOTICE, or used it searching the walls
    ("found searching")
  - a door it hasn't opened, if it has the key (a locked one a third: having
    the key, that door is what it's after); one that didn't open when it used
    it (bars in front of it) it tries again a minute later
  - a shut door with no use action (it has a door's texture, and a
    walk-over line in front of it opens it): it walks up to it and uses it,
    once for each door and room it's in (the door's or a post's other faces
    are the same door), as a wall search does ("found" in the report if it
    opened)
  - a teleporter it has seen and not been through (a player knows a pad),
    if the pad has room to stand on: it steps on from the side that works,
    from a floor level with it
  - the edge of what it has seen, where it goes and looks round

A switch or door it goes to from a floor level with it or from close enough
to reach it (a switch on a ledge can be used from below), and only from where
it can get within reach of it (a switch on a ledge it can't climb to isn't
one to walk under); a walk-over exit only from a floor level with it. A key
or switch it couldn't get to is given up after three goes and tried again a
minute later, two minutes after the second time it gives up on it, and so on.
A switch is every line with its action and tag that touches it (a round
pillar's faces, a strip of small switch lines, the faces of a door): using one
uses them all. A switch whose use opened what was shut right behind it (a door
with switches on its faces) is a door from then on, all its faces: it walks
through it, using it, as through any door.

It knows floors and ceilings only as it last saw them, or heard them move
within HEAR: a door a switch opened out of its sight is shut to it until it
sees it open, as for a player (lifts excepted: it rides those as they are).
When a switch it used moved nothing it saw or heard, it goes back to look
again at the shut places it has seen that look like they open (a door's
texture, or bars: no wider than BARS one way, too low to pass under or too
high to step onto), nearest first, as a player does: what the switch opened
may be one of them. A way a repeatable switch opened that it sees or hears
shut again (a block raised behind it, a door that closed by itself) makes it
use that switch again straight away ("switch ... again").

With no edge left, it goes and looks round beside walls it has seen the floor
up to but never the face of (seen from afar at a slant: a switch in a niche),
once each. When none is left it goes and stands in places it has only seen
from afar, then uses again, once each, the repeatable switches it has used (a
door it opened may have shut behind it: logged as "switch ... again", not
progress). Before giving up it waits for anything it can see moving to stop.
Stuck on the way through a door it knows of that has shut (a pillar door
narrower than the way, which using straight ahead misses), it turns to the
door and uses it.

Drops: a place past a drop it couldn't climb back up (no way back to where it
stands on foot, by a lift or through a teleporter it has used, as far as it
knows) with nothing there but floor it has seen all of, no edge to look past
(a pit), it leaves for last, after searching the walls it can come back from,
as a player doesn't jump down where they see no way back up. A key, switch,
door, teleporter or exit down there it goes for as before.

Lifts: it walks over a lift it can step or drop onto and off as it stands;
otherwise it calls it with a switch that moves it: one it has seen tagged to
it (on the lift's edge, on the wall of a lift booth, across the room), or one
that sent it down before (twice between progress, "switch ... to call ...").
Going down from beside a lift booth, it steps in by the booth's switch, uses
it and rides down. A lift's own switch that looks like one (a switch
texture) is also a target of its own while the lift leads somewhere it hasn't
been: a sector beside it, or the lift, it has never come near, or a teleport
pad on it it hasn't been through (a plain lift face it leaves to its wall
search, as a player would). Using such
a switch isn't progress. When a switch it uses sends lifts down (the one it
stands on too), it goes at once, before they come back, for the cheapest
unexplored target they opened: an edge it hasn't seen past, a pad it hasn't
been through, a switch, door or key it couldn't get to with the lifts where
they were ("lift ... goes for" in the report). If they opened none, it rides
one up that leads somewhere it hasn't been, or leaves them. A teleport pad up
on a lift (a pedestal) is a target only if it has seen a switch that lowers
it, which it uses first. After a switch that
sets off a lift it hasn't seen, within earshot, it doesn't stand and look
round but goes on at once: a lift waits only a few seconds. A lift it got
stuck riding counts as a plain floor at its height until the next progress.
A lift it used from right beside it that didn't come counts as a plain floor
until it hears it move (within 1024 units): something else calls it (or
until, out of other things to try, it tries everything it got stuck on once
more). A floor or ceiling it has seen moving (a walk-over line it crossed, a
switch far off) makes the places it looked round from and couldn't reach
worth another try, once for each one that moves (a crusher goes on moving)
and a few times at most between progress. Getting stuck on the same spot
twice blocks the cells just past it toward where it was going. If what it
has blocked off walls it in where it stands, it forgets it before giving up.

Teleporters: a jump in position is a teleport, logged as an event (not
progress). It looks round where it landed and carries on from there; it
knows only what it has seen, so the new place starts as unknown ground.
A teleporter it has been through (and the rest of that pad) then counts as
a way from the pad to where it landed, a few cells long, so it goes back
and forth through it like through a door (a one-shot line once). It keeps
off the pads it has seen unless it means to use one: no step that would set
one off (box touching, centre crossing from the front, as Doom does), and
cells just in front cost extra. A target it keeps being teleported away
from on the way to is given up after three goes.

Costs are jittered by --seed, so seeds explore in different orders. Secret
doors look like walls to it. Monsters are killed at the start and it plays
in god mode: this measures finding the way, not fighting (--fight does that).

Before using a switch it waits (up to 3 s) for anything moving near it to
stop: a switch used on a door still on the move does nothing.

When it has nothing left it knows to try, it does what a stuck player does:
it searches the walls it has seen ("search" in the report), and the faces
of ledges too high to climb, walking up to each, using it, and shooting it
if that did nothing. Walls that stand out (a switch or door texture, or a
texture the faces either side of it in the room don't have) cost a quarter
of their walking distance, so it tries those first. If a floor or ceiling
near that wall (within 512 units, not one already moving or a door it
knows, nor one that moved in the 6 s before or was found before: a lift on
its way back, a platform that goes up and down by itself) moves, that's
"found": a secret door found that way is a door it can open again. Along
with the walls it walks across each edge between two floors it has seen and
never walked between, once: a walk-over line can't be seen. Neither the
search nor a find counts as progress, so a map whose way on is hidden shows
the whole search as a stretch with no progress.

It stops at the exit, when it has nothing left to try, or at --max-time. The
report lists what it did and when, how far it walked against the map's
critical path (the reach model's shortest route through every required key
and switch, for level modules), how much of the map it saw, and the longest
stretches with no progress (no key, switch, door or exit) and where it spent
them: the places a player wanders. Run several seeds; one seed's wandering
is a coin flip, the same place in every seed is the map.
"""
import csv
import heapq
import importlib
import json
import math
import os
import random
import struct
import sys
import time
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import playtest as pt  # noqa: E402
from levels.doom2 import BOOM_SPECIALS as SPECIALS  # noqa: E402

KEYS = {"blue": {"BlueCard", "BlueSkull"}, "yellow": {"YellowCard", "YellowSkull"},
        "red": {"RedCard", "RedSkull"}}
KEY_ITEMS = set().union(*KEYS.values())
ML_SECRET = 32         # a line the automap shows as a wall: a secret door looks like one
EXITS = {"exit", "secret_exit"}
FOV, RAYS, RAY_STEP = 90, 46, 12
LOOK_EVERY = 6         # tics between looks
SIGHT = 2048
LOOKED = 4             # cells round a spot it looked round from that aren't the edge any more
VISITED = 6            # cells round where it has been that count as visited
STALL = 30 * 35        # a stretch this long with no progress is reported
RETRY = 60 * 35        # tics before a key or switch it gave up on is tried again
MOVES = 10             # times between progress that something it saw moving makes it look again
WEIGHT = {"exit": 0.25, "key": 1 / 3, "switch": 2 / 3, "door": 1.0, "doorway": 1.0, "teleport": 1.0,
          "frontier": 1.0, "unvisited": 1.0, "again": 1.0, "doubt": 1.0}
DOORISH = ("DOOR", "BIGDOOR", "SPCDOOR", "EXITDOOR")   # textures that read as a door (but door tracks don't)
NOT_DOOR = ("DOORTRAK", "DOORSTOP")
NEARBY = 512          # a floor or ceiling that moves this close to a wall it searched is what it found
CUE = 0.25            # a wall that stands out costs this much of its walking distance to search
JUMP = 64             # moved further than this in a tic: it was teleported
LINK = 4              # cells a teleporter it has used costs to go through
HEAR = 1024           # a lift, door or floor moving this close is heard
RECENT = 6 * 35       # a sector that moved this recently before it used a wall moves by itself
PICK = 48             # a key on a ledge is in reach from a cell this close: it walks on to touch it
SWITCH_GAP = 16       # switch lines with the same action and tag this close are one switch
BARS = 32             # a shut place no wider than this one way looks like bars
FACES = ("SW1GARG", "SW2GARG", "SW1LION", "SW2LION", "SW1SATYR", "SW2SATYR")   # switches that look like decoration
NOTICE = 128          # a face switch is seen as a switch from this close


class Teleported(Exception):
    """The player was teleported: whatever it was doing is over."""


class OutOfTime(Exception):
    """The game clock passed --max-time, whatever it was in the middle of."""


class Replan(Exception):
    """What it was doing changed the map under it (it rode a lift up): think again."""


def cross(p, q, a, b):
    """Where along p-q (0..1) it crosses segment a-b, or None."""
    rx, ry = q[0] - p[0], q[1] - p[1]
    sx, sy = b[0] - a[0], b[1] - a[1]
    d = rx * sy - ry * sx
    if d == 0:
        return None
    t = ((a[0] - p[0]) * sy - (a[1] - p[1]) * sx) / d
    u = ((a[0] - p[0]) * ry - (a[1] - p[1]) * rx) / d
    return t if 0 <= t <= 1 and 0 <= u <= 1 else None


def line_textures(m):
    """Per line, the textures on each side a player sees: ((upper, lower,
    mid), back side's or None), '-' for none."""
    sides = [tuple(t.rstrip(b"\0").decode("ascii", "replace").upper() for t in s[2:5])
             for s in struct.iter_unpack("<hh8s8s8sh", m["SIDEDEFS"])]
    return [(sides[f], sides[b] if b >= 0 else None)
            for _v1, _v2, _fl, _sp, _tag, f, b in struct.iter_unpack("<hhhhhhh", m["LINEDEFS"])]


def is_switch(tex):
    return any(t.startswith(("SW1", "SW2")) for t in tex)


class Explorer(pt.Run):
    def __init__(self, args, vzd, geo, textures):
        super().__init__(args, vzd, geo)
        self.textures = textures  # per line: ((upper, lower, mid), back side's or None)
        self.rng = random.Random(args.seed)
        self.names = None         # sector names, for a level module
        self.retried = False      # cleared what it got stuck on since the last progress
        self.known = set()        # cells the player has seen
        self.seen_lines = set()
        self.spotted = {}         # key object id -> (name, x, y), once on screen
        self.done = set()         # ("line", i) pressed or opened, ("key", id) taken
        self.again = set()        # repeatable switches used again since the last progress
        self.failed = set()       # targets it couldn't get to
        self.tries = Counter()    # failed attempts per target since the last progress
        self.gave_up = {}         # key or line target -> tic it was given up on
        self.looked = set()       # cells near spots it looked round from
        self.events = []          # (tic, kind, text, x, y)
        self.samples = []         # (tic, sector) at each look
        self.walked, self._last = 0.0, None
        self._look_at = -LOOK_EVERY
        self.blocked = set()      # cells it got stuck walking into
        self.stuck = Counter()    # times stuck on each 8-unit spot since the last progress
        self.static = set()       # lifts it got stuck riding: plain floors till the next progress
        self.dead = {}            # lifts that didn't come when used: sector -> heights then (plain floors
                                  # till it hears them move)
        self.given = Counter()    # times each key or switch target was given up on
        self.moved_at = {}        # sector -> tic of the last look it had moved since the one before
        self._h_look = None
        self.found_secs = set()   # sectors a wall search found: moving again isn't a find
        self.revived = False      # cleared the lifts that didn't come, as a last resort, since the last event
        self._sector_at, self._middle = {}, {}
        self.moves = 0            # times since the last progress something it saw moved
        self.movers = set()       # the sectors it has seen move since the last progress
        self._h_last, self._seen_n, self._seen_secs = None, -1, set()
        self._known = None        # sector -> (floor, ceiling) as it last saw or heard it
        self.doubt = set()        # shut sectors it saw before a switch that moved nothing it saw or heard
        self.no_open = {}         # door sector -> (tic, times) it last didn't open when used
        self.opened_by = {}       # sector -> (line, side) of the repeatable switch it saw open it
        self._narrow = {}         # sector -> no wider than bars (BARS) one way
        self.visited = set()      # cells within VISITED of where it has been
        # Doors a player can open by hand: line -> (door sector, key). Once
        # it has seen one, it can walk through it, opening it on the way.
        self.door_lines = {}
        for i, (_a, _b, flags, sp, _t, _fs, bs) in enumerate(geo.lines):
            spec = SPECIALS.get(sp)
            if spec and spec.trigger == "D" and bs is not None and not flags & ML_SECRET:
                self.door_lines[i] = (bs, spec.key)
        self.cell_lines = {}
        for i, (a, b, *_rest) in enumerate(geo.lines):
            n = max(1, int(math.dist(a, b) / 4))
            for k in range(n + 1):
                c = self.plan.cell((a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n))
                self.cell_lines.setdefault(c, []).append(i)
        self.line_ends = {}       # vertex -> lines that end there
        for i, (a, b, *_rest) in enumerate(geo.lines):
            self.line_ends.setdefault(a, []).append(i)
            self.line_ends.setdefault(b, []).append(i)
        # One switch, many lines: lines with the same switch action and tag
        # within SWITCH_GAP of each other, in chains (line -> all of them).
        self.switch_of = {}
        same = {}
        for i, (_a, _b, _f, sp, tag, _fs, _bs) in enumerate(geo.lines):
            if sp in SPECIALS and SPECIALS[sp].trigger in ("S1", "SR", "G1", "GR"):
                same.setdefault((sp, tag), []).append(i)
        for lines in same.values():
            left = set(lines)
            while left:
                group, todo = set(), [left.pop()]
                while todo:
                    k = todo.pop()
                    group.add(k)
                    near = {j for j in left if min(pt.seg_dist(p, *geo.lines[q][:2]) for p, q in
                                                   ((geo.lines[k][0], j), (geo.lines[k][1], j),
                                                    (geo.lines[j][0], k), (geo.lines[j][1], k))) <= SWITCH_GAP}
                    left -= near
                    todo += near
                for k in group:
                    self.switch_of[k] = tuple(sorted(group))
        self.searched = set()     # (line, side) of walls it used and shot at
        # Face switches (FACES on either side), and those it has seen from within NOTICE.
        self.faces = {i for i, tex in enumerate(textures)
                      if any(t.startswith(FACES) for side in tex if side for t in side)}
        self.noticed = set()
        self.searching = False    # searching the walls since the last progress
        self.crossed = set()      # {sector, sector} pairs of floors it has walked between
        self.tried = set()        # the same it went out of its way to walk between, searching
        self.peeked = set()       # walls it looked round from near and still didn't see
        # Teleporters: a player knows one by its pad. Once it has used a
        # repeatable one it knows where that goes: line -> (from cell, to cell).
        self.teleports = {i for i, (*_r, sp, _t, _fs, _bs) in enumerate(geo.lines)
                          if sp in SPECIALS and SPECIALS[sp].kind == "teleport"
                          and SPECIALS[sp].trigger[0] == "W"}   # a switch teleport (Boom) is a switch
        self.links = {}
        self._via = {}            # (from cell, to cell) -> teleport line, for go_to
        self._pads = {}           # cell -> seen teleporter lines the box touches there, for reach
        self._touch, self._guards, self._guard = {}, {}, set()   # cells it keeps out of beside teleporters
        # Lifts a repeatable switch it used sent down: lift -> (line, side)
        self.lift_switch = {}
        self.calls = Counter()    # times it went back to such a switch per lift since the last progress
        self._calling = False
        self.sector_cells = {}    # sector -> its cells (by the cell's centre)
        for j, row in enumerate(geo.cell_sector):
            for i, s in enumerate(row):
                if s is not None:
                    self.sector_cells.setdefault(s, []).append((i, j))

    # -- seeing --------------------------------------------------------------
    def watch(self):
        if self.tics > self.args.max_time * 60 * 35:
            raise OutOfTime()   # checked every tic: no inner loop can run past the cap
        super().watch()
        held = self.had & KEY_ITEMS
        for name in held - getattr(self, "_held", set()):
            self.event("key", name)
        self._held = held
        for lb in self.state().labels:
            if lb.object_name in KEY_ITEMS:
                self.spotted[lb.object_id] = (lb.object_name, lb.object_position_x, lb.object_position_y)
        p = self.pos()
        if self._last:
            jump = math.dist(p, self._last)
            if jump > JUMP:
                self.teleported(self._last, p)
            self.walked += jump
            if jump:   # the floors it walked between: the lines its centre crossed
                q = self._last
                cells = {self.plan.cell(q), self.plan.cell(p), self.plan.cell(((q[0] + p[0]) / 2, (q[1] + p[1]) / 2))}
                for k in {k for c in cells for k in self.cell_lines.get(c, ())}:
                    if self.geo.lines[k][6] is not None and cross(self._last, p, *self.geo.lines[k][:2]) is not None:
                        self.crossed.add(frozenset(self.geo.lines[k][5:7]))
        self._last = p
        if self.tics - self._look_at >= LOOK_EVERY:
            self._look_at = self.tics
            self.look()

    def teleported(self, was, p):
        """It moved further than it can walk in a tic: a teleporter. Note
        where the pad it stepped on (the teleporter line nearest where it was,
        crossed from the front) took it, and stop whatever it was doing: the
        way it was following is gone."""
        self._last = p
        g = self.geo
        near = [(self.side_of(i, was), pt.seg_dist(was, *g.lines[i][:2]), i) for i in self.teleports]
        near = [n for n in near if n[1] <= 48]
        i = min(near)[2] if near else None
        here = g.sector_at(p)
        self._landed = (i, self.plan.cell(p))
        if i is None:
            self.event("teleport", f"to {self.name(here)}", progress=False, clear=False, at=was)
        else:
            self.learn(i, self.plan.cell(p))
            spec = SPECIALS[g.lines[i][3]]
            self.event("teleport", f"{spec.trigger} by {self.name(g.lines[i][5])} -> {self.name(here)}",
                       progress=False, clear=False, at=was)
        raise Teleported()

    def learn(self, i, to):
        """Teleporter line i took it to cell `to`: so does the rest of its pad
        (the lines like it round the same spot). A one-shot line is spent."""
        g = self.geo
        self.seen_lines.add(i)
        _a, _b, _f, sp, tag, _fs, _bs = g.lines[i]
        mid = [(g.lines[i][0][k] + g.lines[i][1][k]) / 2 for k in (0, 1)]
        for j in self.teleports:
            if j == i or (g.lines[j][3] == sp and g.lines[j][4] == tag and ("line", j) not in self.done
                          and pt.seg_dist(mid, *g.lines[j][:2]) <= 128):
                self.links[j] = (self.plan.cell(self.spot(j, 0)), to)
        if SPECIALS[sp].trigger != "WR":
            self.done.add(("line", i))
            del self.links[i]

    def blocks(self, i, closed):
        _a, _b, _f, _sp, _t, fs, bs = self.geo.lines[i]
        return bs is None or fs in closed or bs in closed

    def middle(self, s):
        """The middle of sector s's lines' extent."""
        if s not in self._middle:
            pts = [p for k in self.geo.sector_lines[s] for p in self.geo.lines[k][:2]]
            self._middle[s] = ((min(p[0] for p in pts) + max(p[0] for p in pts)) / 2,
                               (min(p[1] for p in pts) + max(p[1] for p in pts)) / 2)
        return self._middle[s]

    def look(self):
        """Mark what the player can see from here: rays across its view."""
        x, y = self.pos()
        g, plan = self.geo, self.plan
        h = self.heights()
        closed = {s for s, (f, c) in enumerate(h) if c - f <= 0}
        moved = set()
        if self._h_look is not None:
            for s, hs in enumerate(h):
                if hs != self._h_look[s]:
                    self.moved_at[s] = self.tics
                    moved.add(s)
        self._h_look = h
        # A lift that didn't come, heard moving: something called it, it may come now.
        for s in [s for s, was in self.dead.items() if h[s] != was and math.dist((x, y), self.middle(s)) <= HEAR]:
            del self.dead[s]
        here = plan.cell((x, y))
        self.known.add(here)
        self.visited |= {(here[0] + i, here[1] + j) for i in range(-VISITED, VISITED + 1)
                         for j in range(-VISITED, VISITED + 1) if i * i + j * j <= VISITED * VISITED}
        self.samples.append((self.tics, g.cell_sector[plan.cell((x, y))[1]][plan.cell((x, y))[0]], x, y))
        seen = {g.cell_sector[here[1]][here[0]]}
        ang = self.var("ANGLE")
        for k in range(RAYS):
            a = math.radians(ang - FOV / 2 + FOV * k / (RAYS - 1))
            dx, dy = math.cos(a) * RAY_STEP, math.sin(a) * RAY_STEP
            prev, pc = (x, y), plan.cell((x, y))
            for s in range(1, SIGHT // RAY_STEP):
                q = (x + dx * s, y + dy * s)
                qc = plan.cell(q)
                inside = 0 <= qc[0] < g.nx and 0 <= qc[1] < g.ny
                hits = []
                for c in {pc, qc, (pc[0], qc[1]), (qc[0], pc[1])}:
                    for i in self.cell_lines.get(c, ()):
                        t = cross(prev, q, *g.lines[i][:2])
                        if t is not None:
                            hits.append((t, i))
                stop = not inside   # (but a wall on the map's very edge is seen first)
                for t, i in sorted(hits):
                    self.seen_lines.add(i)
                    if i in self.faces and (s - 1 + t) * RAY_STEP <= NOTICE:
                        self.noticed.add(i)
                    seen.update(g.lines[i][5:7])
                    if self.blocks(i, closed):
                        stop = True
                        break
                if stop:
                    break
                self.known.add(qc)
                prev, pc = q, qc
        # What it knows of the heights: what it saw just now, and what it heard move.
        if self._known is None:
            self._known = list(h)
        knew = (seen | {s for s in moved if math.dist((x, y), self.middle(s)) <= HEAR}) - {None}
        for s in knew:
            self._known[s] = h[s]
        for s in knew & self.doubt:
            self.doubt.discard(s)
            if not self.barrier(s, h):
                self.note("open", f"{self.name(s)}, shut when it last saw it")

    def look_round(self):
        for _ in range(24):
            self.tic(turn=15)
        c = self.plan.cell(self.pos())
        square = {(c[0] + i, c[1] + j) for i in range(-LOOKED, LOOKED + 1) for j in range(-LOOKED, LOOKED + 1)}
        self.looked |= square
        # Walls round here it still hasn't seen can't be seen from here: not
        # worth coming back to look for.
        self.peeked |= {i for n in square for i in self.cell_lines.get(n, ()) if i not in self.seen_lines}

    # -- deciding ------------------------------------------------------------
    def name(self, s):
        return self.names[s] if self.names and s is not None and s < len(self.names) else f"sector {s}"

    def around(self, s, stretch):
        """ (x,y): where in sector s it was, on average, for a map without names."""
        pts = [(x, y) for t, x, y in stretch if t == s]
        return f" ({sum(p[0] for p in pts) / len(pts):.0f},{sum(p[1] for p in pts) / len(pts):.0f})"

    def event(self, kind, text, progress=None, clear=True, at=None):
        """Note what it did. After it the map may have changed, so the edges
        it has looked round from, and the places it couldn't reach, are worth
        another try (a teleport changes nothing: clear=False)."""
        if clear:
            self.looked.clear()
            self.failed.clear()
            self.tries.clear()
            self.blocked.clear()
            self.static.clear()
            self.retried = self.revived = False
            self.searching = False
        progress = kind in ("key", "switch", "shot", "exit") if progress is None else progress
        if progress:
            self.again.clear()
            self.moves = 0
            self.movers.clear()
            self.stuck.clear()
            self.calls.clear()
        self.note(kind, text, progress, at)

    def note(self, kind, text, progress=False, at=None):
        """Log what it did, without counting it as progress."""
        x, y = at or (self._last if self.game.is_episode_finished() else self.pos())
        self.events.append((self.tics, kind, text, x, y, progress))
        self.say(f"  {pt.clock(self.tics)} {kind:<8} {text} at {x:.0f},{y:.0f}")

    def keys(self):
        return {k for k, names in KEYS.items() if names & self.had}

    def doors(self):
        """Sectors of the doors it has seen and can open."""
        have = self.keys()
        return {bs for i, (bs, key) in self.door_lines.items() if i in self.seen_lines and (not key or key in have)}

    def barrier(self, s, h):
        """Sector s is in the way, as heights h have it: no room to stand in
        it, or its floor more than a step above every floor beside it there is."""
        f, c = h[s]
        if c - f < pt.HEIGHT_P:
            return True
        rooms = [h[n][0] for n in self.geo.neighbours(s) if h[n][1] - h[n][0] >= pt.HEIGHT_P]
        return bool(rooms) and f - max(rooms) > pt.STEP

    def looks_shut(self, s):
        """Sector s looks like something that opens: a door's texture on a
        face it has seen, or bars (no wider than BARS one way); not a pillar
        or a block of wall."""
        if s not in self._narrow:
            pts = [p for i in self.geo.sector_lines[s] for p in self.geo.lines[i][:2]]
            self._narrow[s] = min(max(p[0] for p in pts) - min(p[0] for p in pts),
                                  max(p[1] for p in pts) - min(p[1] for p in pts)) <= BARS
        return self._narrow[s] or any(
            self.doorish(i, 0 if self.geo.lines[i][6] == s else 1) for i in self.geo.sector_lines[s]
            if i in self.seen_lines and self.geo.lines[i][6] is not None)

    def shut_seen(self, h):
        """Shut places it has seen beside a floor there's room to stand on:
        doors with no use action, bars (not the doors it opens by hand)."""
        use = {bs for bs, _key in self.door_lines.values()}
        return {s for s in self.seen_sectors() - use if self.barrier(s, h) and self.looks_shut(s)
                and any(h[n][1] - h[n][0] >= pt.HEIGHT_P for n in self.geo.neighbours(s))}

    def heights_known(self):
        """The heights as it knows them: each sector as it last saw or heard
        it, lifts as they are."""
        h = self.heights()
        if self._known is None:
            self._known = list(h)
        lifts = self.geo.lifts
        return [h[s] if s in lifts else k for s, k in enumerate(self._known)]

    def route_heights(self, doors):
        """The heights as it knows them, with the doors it can open taken as open."""
        h = self.heights_known()
        for s in doors:
            top = min(h[n][1] for n in self.geo.neighbours(s)) - 4
            h[s] = (h[s][0], max(h[s][1], top))
        return h

    def reach(self, lv, doors):
        """Walking distance (cells) from the player to every seen cell it can
        get to over seen floor, through doors it can open and teleporters it
        has used, and the way back. It doesn't step onto teleporters it has
        seen (they'd take it away), except to go through one on purpose."""
        plan, g = self.plan, self.geo
        s = plan.free_near(plan.cell(self.pos()), lv)
        if s is None:
            return {}, {}
        # A margin outside each pad as well: running past at full tilt can clip one.
        self._pads = pads = {}
        guard = set()
        for i in self.teleports & self.seen_lines:
            if ("line", i) not in self.done:
                for c in self.touch(i):
                    pads.setdefault(c, []).append(i)
                guard |= self.guard(i)
        self._guard = guard
        jumps = {}
        self._via = {}
        for i, (a, b) in self.links.items():
            t = plan.free_near(b, lv)
            if t is not None:   # from anywhere just in front of the pad
                for di in range(-2, 3):
                    for dj in range(-2, 3):
                        jumps.setdefault((a[0] + di, a[1] + dj), []).append((t, i))
        self._jumps = jumps
        # A cell whose box stands on a step its centre is beside (the side of
        # a stair, a ledge's lip) holds the player up only while it doesn't
        # drift off: a way up the middle costs less than one along the edge.
        h = self.heights_known()

        def edge(n):
            f, s = lv[n[1]][n[0]], g.cell_sector[n[1]][n[0]]
            return f is not None and not f[2] and s is not None and f[0] - h[s][0] > pt.STEP
        dist, prev, todo = {s: 0.0}, {}, [(0.0, s)]
        while todo:
            d, c = heapq.heappop(todo)
            if d > dist[c]:
                continue
            for t, i in jumps.get(c, ()):
                if d + LINK < dist.get(t, 1e18):
                    dist[t], prev[t] = d + LINK, c
                    self._via[(c, t)] = i
                    heapq.heappush(todo, (d + LINK, t))
            for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)):
                n = (c[0] + di, c[1] + dj)
                if not (0 <= n[0] < g.nx and 0 <= n[1] < g.ny) or n in self.blocked or (
                        n not in self.known and g.cell_sector[n[1]][n[0]] not in doors):
                    continue
                if (c in pads or n in pads) and self.onto_pad(plan.centre(c), plan.centre(n)):
                    continue
                if not plan.can_step(c, n, lv) or (c, n) in plan.cut or plan.blocked(c, n):
                    continue
                if di and dj and not (plan.can_step(c, (n[0], c[1]), lv) and plan.can_step(c, (c[0], n[1]), lv)):
                    continue
                nd = d + math.hypot(di, dj) * (20 if g.cell_sector[n[1]][n[0]] in g.damaging else
                                               10 if n in guard else 4 if edge(n) else 1)
                if nd < dist.get(n, 1e18):
                    dist[n], prev[n] = nd, c
                    heapq.heappush(todo, (nd, n))
        return dist, prev

    def touch(self, i):
        """The cells where the player's box touches teleporter line i."""
        if i not in self._touch:
            self._touch[i] = self.cells_near(i, pt.RADIUS + 4, None)
        return self._touch[i]

    def guard(self, i):
        """The cells on teleporter line i's working side close enough that
        the player's box, running past, could cross it."""
        if i not in self._guards:
            self._guards[i] = self.cells_near(i, pt.RADIUS + 8, 0)
        return self._guards[i]

    def cells_near(self, i, r, side):
        g, plan = self.geo, self.plan
        a, b = g.lines[i][:2]
        c0 = plan.cell((min(a[0], b[0]) - r, min(a[1], b[1]) - r))
        c1 = plan.cell((max(a[0], b[0]) + r, max(a[1], b[1]) + r))
        return {(x, y) for x in range(c0[0], c1[0] + 1) for y in range(c0[1], c1[1] + 1)
                if pt.seg_dist(plan.centre((x, y)), a, b) <= r
                and (side is None or self.side_of(i, plan.centre((x, y))) == side)}

    def onto_pad(self, p, q):
        """Walking p to q would set off a teleporter it has seen (as of the
        last reach). As in Doom: the box touches the line on the way and the
        centre goes from its front to its back (of the line extended, so a
        pad's corner counts too)."""
        pads = self._pads
        n = max(1, int(math.dist(p, q) / 8))
        cells = {self.plan.cell((p[0] + (q[0] - p[0]) * k / n, p[1] + (q[1] - p[1]) * k / n))
                 for k in range(n + 1)}
        for i in {i for c in cells for i in pads.get(c, ())}:
            a, b = self.geo.lines[i][:2]
            if self.side_of(i, p) == 0 and self.side_of(i, q) == 1 and (
                    cross(p, q, a, b) is not None
                    or min(pt.seg_dist(p, a, b), pt.seg_dist(q, a, b), pt.seg_dist(a, p, q),
                           pt.seg_dist(b, p, q)) < pt.RADIUS):
                return True
        return False

    def solid(self):
        """Solid things in the way: (x, y, radius)."""
        return [(round(o.position_x), round(o.position_y), pt.SOLID[o.name]) for o in self.state().objects
                if o.name in pt.SOLID]

    def near(self, p, dist, lv=None, r=3, line=None, pick=False, use=None):
        """The reachable cell nearest p, within r cells. Given lv, only cells with
        their floor within a step of the floor of the sector p is in (a pad isn't
        stepped on from below); given a line, also cells near enough to it to
        use it (using a line doesn't look at heights: a switch on a ledge can be
        used from below); to `pick` up a thing at p, also cells close by with
        their floor no more than the player's height below it (as Doom's
        P_TouchSpecialThing: a key on a low ledge is picked up from beside it).
        Given a line to `use`, only cells it's within reach of from there."""
        c = self.plan.cell(p)
        s = self.sector_at(p) if lv else None
        f = None if s is None else self.heights_known()[s][0]
        ends = self.geo.lines[line][:2] if line is not None else None
        reach = self.geo.lines[use][:2] if use is not None else None

        def ok(n):
            fn = lv[n[1]][n[0]][0] if f is not None else None
            return (f is None or abs(fn - f) <= pt.STEP or (
                ends is not None and pt.seg_dist(self.plan.centre(n), *ends) <= pt.USE_RANGE - 8) or (
                pick and -8 <= f - fn <= pt.HEIGHT_P and math.dist(self.plan.centre(n), p) <= PICK)) and (
                reach is None or pt.seg_dist(self.plan.centre(n), *reach) < pt.USE_RANGE)
        cells = [(c[0] + i, c[1] + j) for i in range(-r, r + 1) for j in range(-r, r + 1)]
        return min((n for n in cells if n in dist and ok(n)),
                   key=lambda n: math.dist(self.plan.centre(n), p), default=None)

    def sector_at(self, p):
        """The sector p is in (the grid's sector for a cell is only its centre's)."""
        if p not in self._sector_at:
            self._sector_at[p] = self.geo.sector_at(p)
        return self._sector_at[p]

    def frontier(self, c, closed):
        """A seen cell next to an unseen one with no wall or shut door between
        them (a door is a thing to open, not an edge to look past)."""
        g = self.geo
        for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = (c[0] + di, c[1] + dj)
            if n in self.known or not (0 <= n[0] < g.nx and 0 <= n[1] < g.ny):
                continue
            a, b = self.plan.centre(c), self.plan.centre(n)
            if not any(self.blocks(i, closed) and cross(a, b, *g.lines[i][:2]) is not None
                       for i in set(self.cell_lines.get(c, ())) | set(self.cell_lines.get(n, ()))):
                return True
        return False

    def unlooked(self, c, closed):
        """A seen cell right up against a wall it hasn't seen: floor seen from
        afar at a slant, up to a wall whose face it never looked at (a switch
        in a niche), and hasn't looked round from beside."""
        g = self.geo
        p = self.plan.centre(c)
        return any(i not in self.seen_lines and i not in self.peeked and self.blocks(i, closed)
                   and pt.seg_dist(p, *g.lines[i][:2]) <= 32
                   for di, dj in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1))
                   for i in self.cell_lines.get((c[0] + di, c[1] + dj), ()))

    def spot(self, i, side, d=40):
        """A point d units off line i's middle, on `side` (0 front, 1 back)."""
        (x1, y1), (x2, y2) = self.geo.lines[i][:2]
        L = math.hypot(x2 - x1, y2 - y1) or 1
        s = d if side == 0 else -d
        return (x1 + x2) / 2 + (y2 - y1) / L * s, (y1 + y2) / 2 - (x2 - x1) / L * s

    def options(self, lv, dist):
        """(cost, kind, cell, what): everything it knows of that it could do next."""
        out = []
        have = self.keys()
        here = {o.id for o in self.state().objects}
        for oid, (name, x, y) in self.spotted.items():
            if oid in here and ("key", oid) not in self.failed:
                c = self.near((x, y), dist, lv, pick=True)
                if c:
                    out.append((dist[c], "key", c, ("key", oid, name, (x, y))))
        h = self.heights_known()
        for i in self.seen_lines:
            a, b, flags, sp, _tag, fs, bs = self.geo.lines[i]
            spec = SPECIALS.get(sp)
            if not spec or ("line", i) in self.done or ("line", i) in self.failed or (
                    i in self.faces and i not in self.noticed):
                continue
            if spec.key and spec.key not in have:
                continue
            if spec.trigger == "D":
                if (flags & ML_SECRET and i not in self.door_lines) or bs is None or \
                        h[bs][1] - h[bs][0] >= pt.HEIGHT_P or ("door", bs) in self.done or (
                        bs in self.no_open and self.tics - self.no_open[bs][0] < RETRY * 2 ** (self.no_open[bs][1] - 1)):
                    continue
                kind, sides = "door", (0, 1)
            elif spec.trigger in ("S1", "SR") and not (spec.kind == "lift" and bs is not None and h[bs][1] > h[bs][0]
                                                       and {fs, bs} & self.tagged(_tag)
                                                       and not (self.lift_worth(_tag, h)
                                                                and is_switch(self.textures[i][0] or ()))):
                # (a switch on the lift's own side calls it, which ride() does
                # when a way it plans goes over the lift; it's a target of its
                # own only if it looks like a switch and the lift leads
                # somewhere it hasn't been)
                kind, sides = ("exit" if spec.kind in EXITS else "switch"), (0,)
            elif spec.trigger == "W1" and spec.kind in EXITS:
                kind, sides = "exit", (0, 1)
            elif spec.trigger in ("G1", "GR"):
                # A switch that using doesn't work on: a player shoots it.
                sides = tuple(s for s, tex in enumerate(self.textures[i]) if tex and is_switch(tex))
                if not sides:
                    continue
                kind = "switch"
            elif i in self.teleports and i not in self.links:
                # a pad it hasn't been through, if there's room to stand on it:
                # step on from the side that works
                if bs is None or h[bs][1] - h[bs][0] < pt.HEIGHT_P:
                    continue
                kind, sides = "teleport", (0,)
            else:
                continue
            for side in sides:
                # A line it has to cross from a floor level with the spot by it; one
                # it uses from there or near enough to reach it, and only from where
                # it's within reach; one it shoots from anywhere.
                p = self.spot(i, side)
                use = i if spec.trigger in ("D", "S1", "SR") else None
                c = self.near(p, dist) if spec.trigger in ("G1", "GR") else \
                    self.near(p, dist, lv) if spec.trigger.startswith("W") else \
                    self.near(p, dist, lv, line=i, use=use)
                if c and kind == "teleport" and not self.pad_ok(i, c, lv):
                    continue
                if c:
                    # A locked door it has the key for now is what it's after, as a key is.
                    d = dist[c] * (WEIGHT["key"] / WEIGHT["door"] if kind == "door" and spec.key else 1)
                    out.append((d, kind, c, ("line", i, spec, side)))
        closed = {s for s, (f, c) in enumerate(h) if c - f <= 0}
        # A shut door with no use action (one a walk-over line in front of it
        # opens): it looks like a door, so it walks up to it and tries it, once
        # for each door and room it's in (its other faces are the same door).
        g = self.geo
        tried = {(g.lines[j][6 - s], g.lines[j][5 + s]) for j, s in self.searched}
        for i in self.seen_lines:
            if i in self.door_lines or SPECIALS.get(g.lines[i][3]):
                continue
            for side in self.wall_sides(i, h):
                far = g.lines[i][6 - side]
                if far in closed and (far, g.lines[i][5 + side]) not in tried and self.doorish(i, side):
                    c = self.near(self.spot(i, side, 32), dist, use=i)
                    if c:
                        out.append((dist[c], "doorway", c, ("wall", i, side)))
        # A shut place it saw before a switch that moved nothing it saw or
        # heard: it goes where it can see it again (the switch may have opened it).
        for s in self.doubt:
            if ("doubt", s) in self.failed:
                continue
            best = None
            for i in g.sector_lines[s]:
                fs, bs = g.lines[i][5:7]
                if i not in self.seen_lines or bs is None:
                    continue
                side = 0 if bs == s else 1   # the side away from s
                if h[(fs, bs)[side]][1] - h[(fs, bs)[side]][0] < pt.HEIGHT_P:
                    continue
                c = self.near(self.spot(i, side, 64), dist)
                if c and (best is None or dist[c] < dist[best[0]]):
                    best = (c, i)
            if best:
                out.append((dist[best[0]], "doubt", best[0], ("doubt", s, best[1])))
        # A way a repeatable switch opened that has shut again (a block raised
        # behind it, a door that closed by itself): use the switch again now.
        for s, (i, side) in self.opened_by.items():
            spec = SPECIALS[g.lines[i][3]]
            if i in self.again or ("line", i) in self.failed or not self.barrier(s, h):
                continue
            c = self.near(self.spot(i, side), dist, lv, line=i, use=i)
            if c:
                out.append((dist[c], "again", c, ("line", i, spec, side)))
        for c in dist:
            if c not in self.looked and ("cell", c) not in self.failed and self.lift_of(c) is None \
                    and self.frontier(c, closed):
                out.append((dist[c], "frontier", c, ("cell", c)))
        if not out:
            # No edge left: go and look at the walls it has only seen the floor
            # up to, from a slant (a switch set in a niche).
            out = [(dist[c], "frontier", c, ("cell", c)) for c in dist
                   if c not in self.looked and ("cell", c) not in self.failed and self.lift_of(c) is None
                   and self.unlooked(c, closed)]
        if not out:
            # Nothing new in sight: go and stand in places it has only seen from
            # afar, as a player does when stuck (a newly opened way, a far ledge).
            out = [(dist[c], "unvisited", c, ("cell", c)) for c in dist
                   if c not in self.visited and ("cell", c) not in self.failed and self.lift_of(c) is None]
        if not out:
            # Still nothing: use again a repeatable switch it has used (a door
            # it opened may have shut behind it), once each till the next progress.
            for i in self.seen_lines:
                spec = SPECIALS.get(self.geo.lines[i][3])
                if spec and spec.trigger == "SR" and spec.kind not in EXITS and ("line", i) in self.done \
                        and i not in self.again and i not in self.door_lines and ("line", i) not in self.failed:
                    c = self.near(self.spot(i, 0), dist, lv, line=i, use=i)
                    if c:
                        out.append((dist[c], "again", c, ("line", i, spec, 0)))
        return [(d * WEIGHT[k] * self.rng.uniform(0.85, 1.15), k, c, w) for d, k, c, w in out]

    def tagged(self, tag):
        return {s for s, sec in enumerate(self.geo.sectors) if tag and sec[6] == tag}

    def lift_of(self, c):
        return next((s for s in self.plan.under[c[1]][c[0]] or () if s in self.geo.lifts and s not in self.static
                     and s not in self.dead), None)

    def go_to(self, c, prev, lv, final=None):
        """Follow the way to c: walk the stretches off lifts, ride the lifts,
        go through the teleporters it has used."""
        self._lv = lv
        path = [c]
        while path[-1] in prev:
            path.append(prev[path[-1]])
        path.reverse()
        start = 0
        for k in range(len(path) - 1):
            i = self._via.get((path[k], path[k + 1]))
            if i is not None:
                self.follow(path[start:k + 1], lv)
                self.through(i)
                start = k + 1
        self.follow(path[start:], lv, final)

    def through(self, i):
        """Cross teleporter line i from its front, and wait out the freeze.
        If it can't get across, or crossing takes it nowhere (the pad has
        moved or shut since), it forgets where that pad goes."""
        try:
            try:
                self.drive(self.spot(i, 1), 0, True)
            except Teleported:
                self.tic(n=18)
                return
            raise pt.Abort("the teleporter didn't take it anywhere")
        except pt.Abort:
            if i in self.links:
                to = self.links[i][1]
                for j in [j for j, (_a, b) in self.links.items() if b == to]:
                    del self.links[j]
            raise

    def follow(self, path, lv, final=None):
        k = 0
        while k < len(path):
            j = k
            while j < len(path) and self.lift_of(path[j]) is None:
                j += 1
            if j > k:
                pts = self.smooth(path[k:j], lv)
                if final and j == len(path):
                    pts[-1] = final
                for n, p in enumerate(pts):
                    self.walk(p, n == len(pts) - 1)
            if j == len(path):
                return
            m = j
            while m < len(path) and self.lift_of(path[m]) is not None:
                m += 1
            self.ride(path[j:m], path[m] if m < len(path) else None)
            k = m

    def smooth(self, path, lv, span=8):
        """Waypoints along the path, cutting corners where it's straight, but
        no more than `span` cells apart: a long straight run steered at full
        speed can slide off a ramp or a ledge's edge."""
        out, i = [], 0
        while i < len(path) - 1:
            j = min(len(path) - 1, i + span)
            while j > i + 1 and not (self.plan.straight(path[i], path[j], lv, path[i:j + 1])
                                     and not self.through_blocked(path[i], path[j])
                                     and not self.past_pad(path[i], path[j], path[i:j + 1])):
                j -= 1
            out.append(self.plan.centre(path[j]))
            i = j
        return out or [self.plan.centre(path[-1])]

    def past_pad(self, a, b, along):
        """Cutting straight from cell a to b would cross a teleporter it has
        seen, or pass closer to one than the path does."""
        pa, pb = self.plan.centre(a), self.plan.centre(b)
        if self.onto_pad(pa, pb):
            return True
        if not self._guard:
            return False
        n = max(1, int(math.dist(pa, pb) / 4))
        return any(c in self._guard and c not in along for c in
                   {self.plan.cell((pa[0] + (pb[0] - pa[0]) * k / n, pa[1] + (pb[1] - pa[1]) * k / n))
                    for k in range(n + 1)})

    def through_blocked(self, a, b):
        pa, pb = self.plan.centre(a), self.plan.centre(b)
        n = max(1, int(math.dist(pa, pb) / 4))
        return any(self.plan.cell((pa[0] + (pb[0] - pa[0]) * k / n, pa[1] + (pb[1] - pa[1]) * k / n)) in self.blocked
                   for k in range(n + 1))

    def walk(self, p, final):
        try:
            self.drive(p, 0, final)
            return
        except pt.Abort:
            if not self.bump_door(p):
                self.stuck_at(p)
                raise
        try:
            self.drive(p, 0, final)
        except pt.Abort:
            self.stuck_at(p)
            raise

    def bump_door(self, p):
        """Stuck on the way to p: a door it knows of in reach ahead is shut,
        and using straight ahead missed it (a door narrower than the way, a
        pillar that is a door). As a player does, face it and use it. True
        if it did."""
        x, y = self.pos()
        h = self.heights()
        have = self.keys()
        ang = math.atan2(p[1] - y, p[0] - x)
        best = None
        for i, (bs, key) in self.door_lines.items():
            if i not in self.seen_lines or (key and key not in have) or h[bs][1] - h[bs][0] >= pt.HEIGHT_P:
                continue
            a, b = self.geo.lines[i][:2]
            d = pt.seg_dist((x, y), a, b)
            if d > pt.USE_RANGE - 8 or self.geo.lines[i][6 - self.side_of(i, (x, y))] != bs:
                continue
            mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
            if math.cos(math.atan2(mid[1] - y, mid[0] - x) - ang) < 0:
                continue
            if best is None or d < best[0]:
                best = (d, mid)
        if best is None:
            return False
        self.face(best[1])
        self.press()
        self.tic(n=35)
        return True

    def stuck_at(self, p):
        """Whatever is in the way to p (a lip, a railing) isn't on its map:
        mark the way ahead impassable, so it thinks again."""
        x, y = self.pos()
        d = math.dist((x, y), p) or 1
        ahead = {self.plan.cell((x + (p[0] - x) / d * r, y + (p[1] - y) / d * r)) for r in (16, 32, 48)}
        self.blocked |= {(c[0] + i, c[1] + j) for c in ahead for i in (-1, 0, 1) for j in (-1, 0, 1)}
        # The planner stands the player's box on the highest floor it
        # touches, so the cells along a stair's side read as steps: block
        # any nearby cell it thinks is above a step from here.
        here, z, lv = self.plan.cell((x, y)), self.var("POSITION_Z"), self._lv
        self.blocked |= {(here[0] + i, here[1] + j) for i in range(-4, 5) for j in range(-4, 5)
                         if 0 <= here[0] + i < self.geo.nx and 0 <= here[1] + j < self.geo.ny
                         and lv[here[1] + j][here[0] + i] and lv[here[1] + j][here[0] + i][0] > z + pt.STEP}
        # A waypoint closer than the cells ahead (a corner it can't round)
        # is in the way itself.
        self.blocked.add(self.plan.cell(p))
        # Stuck on the same spot again since the last progress: the cells
        # just beyond it toward the waypoint are in the way too.
        spot = (round(x / 8), round(y / 8))
        self.stuck[spot] += 1
        if self.stuck[spot] >= 2:
            ang = math.atan2(p[1] - y, p[0] - x)
            self.blocked |= {(here[0] + i, here[1] + j) for i in range(-2, 3) for j in range(-2, 3)
                             if (i or j) and math.cos(math.atan2(j, i) - ang) > 0.5}
        self.blocked.discard(here)

    def ride(self, cells, after):
        """Ride a lift as a player does, from beside it: if it's up, use it to
        call it down and step on while it waits; if it's level and the way on
        is down, use it and step on as it sinks; then wait for it to reach the
        floor beyond. A lift that has walk-over lines goes by itself. Getting
        stuck anywhere on the way makes it a plain floor at the height it's at
        till the next progress: another ride would only get stuck the same way,
        but it may still walk over it or drop off it."""
        s = self.lift_of(cells[0])
        try:
            self._ride(s, cells, after)
        except pt.Abort:
            self.static.add(s)
            raise

    def inside(self, c, lifts, margin):
        """The player's box in cell c, and in the cells within `margin` of
        it, is wholly on `lifts`."""
        g, under, wall = self.geo, self.plan.under, self.plan.wall
        return all(0 <= n[0] < g.nx and 0 <= n[1] < g.ny and not wall[n[1]][n[0]]
                   and (under[n[1]][n[0]] or {None}) <= lifts
                   for n in ((c[0] + i, c[1] + j) for i in range(-margin, margin + 1)
                             for j in range(-margin, margin + 1)))

    def _ride(self, s, cells, after):
        # Where to stand on it: the cell nearest the middle of the way across
        # where the box is well onto the lift (on its edge, the ledge beside
        # it would hold the player up while it's down).
        mid = cells[len(cells) // 2]
        near = [(mid[0] + i, mid[1] + j) for i in range(-4, 5) for j in range(-4, 5)]
        inner = [c for c in near if self.inside(c, {s}, 1)] or [c for c in near if self.inside(c, {s}, 0)]
        on = self.plan.centre(min(inner, key=lambda c: math.dist(c, mid)) if inner else mid)
        g = self.geo
        z = lambda: self.var("POSITION_Z")  # noqa: E731
        lift = lambda: self.heights()[s][0]  # noqa: E731
        want = self.heights()[g.cell_sector[after[1]][after[0]]][0] if after else lift()
        lf, lc = self.heights()[s]
        a = self._lv[after[1]][after[0]] if after else None
        if a and lift() - z() <= 24 and lc - max(lf, z()) >= pt.HEIGHT_P and a[0] - lf <= 24 \
                and a[1] - max(lf, a[0]) >= pt.HEIGHT_P:
            # It can step or drop onto the lift as it is, and step or drop off
            # it where it's going: just walk over it.
            self.walk(on, False)
            self.walk(self.plan.centre(after), False)
            return
        if abs(lift() - z()) > 24:            # up (or down) out of reach: call it
            if not self._calling and self.calls[s] < 2 and (s in self.lift_switch or self.lift_switches(s)):
                # with a switch that moves it: one that sent it down before, or
                # one it has seen tagged to it (twice between progress)
                self.calls[s] += 1
                self.call_lift(s)
                raise Replan()
            self.face(on)
            self.press()
            for _ in range(175):
                self.tic()
                if abs(lift() - z()) <= 24:
                    break
            else:
                # Used from right by its edge and it didn't come: it isn't called
                # that way. Till it's heard moving, it's a plain floor.
                p = self.pos()
                if any(pt.seg_dist(p, *g.lines[k][:2]) <= pt.USE_RANGE - 8 for k in g.sector_lines[s]):
                    self.dead[s] = self.heights()[s]
                raise pt.Abort("the lift didn't come")
        elif want < z() - 24:                 # level with the player, going down: set it off
            # A lift switch it has seen in the lift itself (on its own edge, or
            # on the wall of a lift booth): stand on the lift by it, use it,
            # and ride down.
            group = self.tagged(g.sectors[s][6]) | {s}
            switch = min((i for i in self.lift_switches(s) if g.lines[i][5] in group),
                         key=lambda i: pt.seg_dist(self.pos(), *g.lines[i][:2]), default=None)
            if switch is not None:
                (x1, y1), (x2, y2) = g.lines[switch][:2]
                try:
                    self.drive(self.spot(switch, 0, 24), 0, True)
                except pt.Abort:
                    pass
                self.face(((x1 + x2) / 2, (y1 + y2) / 2))
                self.press()
            else:
                if self.geo.sector_at(self.pos()) == s:   # from beside it: step off first
                    here = self.plan.cell(self.pos())
                    lv = self._lv
                    # A cell the player's box fits in, off the lift and level with it.
                    off = min((c for c in ((here[0] + i, here[1] + j) for i in range(-5, 6) for j in range(-5, 6))
                               if 0 <= c[0] < g.nx and 0 <= c[1] < g.ny and c in self.known and c not in self.blocked
                               and self.lift_of(c) is None and lv[c[1]][c[0]] is not None
                               and abs(lv[c[1]][c[0]][0] - z()) <= 24),
                              key=lambda c: math.dist(c, here), default=None)
                    if off is None:
                        raise pt.Abort("on a lift with nowhere level to step off to")
                    self.walk(self.plan.centre(off), True)
                self.face(on)
                self.press()
        self.walk(on, True)
        if after is None:
            return
        for _ in range(245):
            if abs(z() - want) <= 24:
                break
            self.tic()
        else:
            raise pt.Abort("the lift didn't take it there")
        self.walk(self.plan.centre(after), False)

    def act(self, kind, c, what, lv, prev):
        if what[0] == "cell":
            self.go_to(c, prev, lv)
            self.look_round()
            return
        if what[0] == "doubt":
            _, s, i = what
            self.go_to(c, prev, lv)
            a, b = self.geo.lines[i][:2]
            self.face(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2))
            self.tic(n=LOOK_EVERY)
            self.doubt.discard(s)   # seen again (look() noted it if open), or not to be seen from here
            return
        if what[0] == "key":
            self.go_to(c, prev, lv, final=what[3])
            if any(o.id == what[1] for o in self.state().objects):
                raise pt.Abort(f"couldn't pick up the {what[2]}")
            return
        _, i, spec, side = what
        (x1, y1), (x2, y2) = self.geo.lines[i][:2]
        mid = ((x1 + x2) / 2, (y1 + y2) / 2)
        if kind == "teleport":
            self.go_to(c, prev, lv)
            pad = self.geo.lines[i][6]
            if pad is not None and self.heights()[pad][0] - self.var("POSITION_Z") > pt.STEP:
                # A pad up on a lift (a pedestal): lower it with its switch;
                # what it does then is what that opened (catch).
                self.call_lift(pad)
                raise Replan()
            self.through(i)
            self.look_round()   # where is this?
            return
        if spec.trigger == "W1":   # a walk-over exit: cross it
            self.go_to(c, prev, lv)
            self.drive(self.spot(i, 1 - side), 0, True)
            return
        self.go_to(c, prev, lv)
        before = self.heights()
        try:
            self.drive(self.spot(i, side, 24), 0, True)
        except pt.Abort:
            pass   # a step or a lip in the way: it may be in reach already
        if kind != "door":
            self.quiet(before)
        pressed = self.heights()
        if spec.trigger in ("G1", "GR"):
            known = self.heights_known()
            self.shoot(i, side)
        else:
            self.face(mid)
            if pt.seg_dist(self.pos(), (x1, y1), (x2, y2)) > pt.USE_RANGE:
                raise pt.Abort("couldn't get within reach of the line")
            if spec.trigger in ("S1", "SR") and self.use_blocked(i):
                raise pt.Abort("a wall is in the way of the switch from here")
            pressed = self.heights()
            known = self.heights_known()
            self.press()
        a, b, _flags, _sp, tag, fs, bs = self.geo.lines[i]
        if kind == "door":
            self.done.add(("door", bs))
            self.event(kind, f"{self.name(bs)}" + (f" ({spec.key} key)" if spec.key else ""), bool(spec.key))
        else:
            self.done.update(("line", j) for j in self.switch_of.get(i, (i,)))
            if kind == "again":
                self.again.update(self.switch_of.get(i, (i,)))
            moved = sorted({self.name(t) for t in self.tagged(tag)})
            self.event("shot" if spec.trigger in ("G1", "GR") else "switch" if kind == "again" else kind,
                       f"{spec.trigger} {spec.kind} by {self.name(fs)}"
                       + (f" -> {'/'.join(moved[:3])}{'...' if len(moved) > 3 else ''}" if moved else "")
                       + (" again" if kind == "again" else ""),
                       False if kind == "again" or spec.kind == "lift" else None)
        lifts = self.seen_lifts() if kind in ("switch", "again") else set()
        lowered, heard = [], False
        for t in range(70 if kind != "exit" else 35):
            self.tic()
            if lifts and t >= 8:
                lowered = [s for s in lifts if self.heights()[s][0] < pressed[s][0] - pt.STEP]
                if lowered:
                    break
            if t == 8 and kind in ("switch", "again"):
                # It heard a lift it hasn't seen set off (not one it's on: that
                # one it rides): a lift waits only a few seconds at the bottom,
                # so it goes now rather than stand and look round.
                p = self.pos()
                c = self.plan.cell(p)
                on = set(self.plan.under[c[1]][c[0]] or ()) | {self.geo.sector_at(p)}
                heard = any(self.heights()[s] != pressed[s] and s not in on and s not in lifts
                            and math.dist(p, self.middle(s)) <= HEAR for s in self.geo.lifts)
                if heard:
                    break
        if lowered:
            if spec.trigger == "SR":
                self.lift_switch.update((s, (i, side)) for s in lowered)
            self.catch(lowered, pressed)
        far = (bs, fs)[side] if kind in ("switch", "again") and spec.trigger == "SR" else None
        if far is not None and pressed[far][1] - pressed[far][0] < pt.HEIGHT_P \
                and self.heights()[far][1] > pressed[far][1]:
            # Using it opened what was shut right behind it: a door it can
            # open again with it, and with the switch's other lines on that
            # door's faces, from their side.
            for j in self.switch_of.get(i, (i,)):
                if (self.geo.lines[j][6], self.geo.lines[j][5])[side] == far:
                    self.door_lines[j] = (far, spec.key)
        if kind in ("switch", "again") and not heard:
            self.look_round()   # as a player does: what did that do?
        if kind == "door" and self.heights()[bs][1] <= pressed[bs][1] \
                and self.heights()[bs][1] - self.heights()[bs][0] < pt.HEIGHT_P:
            # It didn't open (bars in front, a wall in the way, a key it
            # doesn't know it needs): not done, worth another go a minute
            # later, then two, and so on.
            self.done.discard(("door", bs))
            self.note("door", f"{self.name(bs)} didn't open")
            self.no_open[bs] = (self.tics, self.no_open.get(bs, (0, 0))[1] + 1)
        if kind in ("switch", "again"):
            now = self.heights_known()
            moved = [s for s in range(len(now)) if s not in self.geo.lifts and now[s] != known[s]]
            if spec.trigger == "SR":
                # What it saw this switch open, it can open again with it.
                self.opened_by.update((s, (i, side)) for s in moved
                                      if self.barrier(s, known) and not self.barrier(s, now))
            if lowered or heard or moved:
                self.doubt = set()
            else:
                self.doubt = self.shut_seen(now)
                if self.doubt:
                    names = sorted(self.name(s) for s in self.doubt)
                    self.note("doubt", f"nothing it saw moved: {len(names)} shut places to look at again: "
                              f"{', '.join(names[:8])}{'...' if len(names) > 8 else ''}")

    def seen_lifts(self):
        """Lifts it has seen (a side of a line it has seen)."""
        return {s for i in self.seen_lines for s in self.geo.lines[i][5:7] if s in self.geo.lifts}

    def lift_switches(self, s):
        """Switches it has seen that move lift s: S1 or SR lift lines with its
        tag that look like switches (a switch texture: a plain lift face it
        can't tell from a wall), a one-shot one only till it has used it."""
        tag = self.geo.sectors[s][6]
        out = []
        for i in self.seen_lines:
            _a, _b, _f, sp, t, _fs, _bs = self.geo.lines[i]
            spec = SPECIALS.get(sp)
            if tag and t == tag and spec and spec.kind == "lift" and spec.trigger in ("S1", "SR") \
                    and is_switch(self.textures[i][0] or ()) and (i not in self.faces or i in self.noticed) \
                    and ("line", i) not in self.failed and not (spec.trigger == "S1" and ("line", i) in self.done):
                out.append(i)
        return out

    def unvisited(self, s, h):
        """It has never come near sector s, and there's room to stand in it."""
        cells = self.sector_cells.get(s, ())
        return bool(cells) and h[s][1] - h[s][0] >= pt.HEIGHT_P and not any(c in self.visited for c in cells)

    def lift_worth(self, tag, h):
        """The lifts tagged `tag` are worth calling for themselves: one is shut
        like a door, or one leads somewhere it hasn't been (it, or a sector
        beside it, it has never come near), or carries a pad it hasn't been
        through."""
        lifts = self.tagged(tag) & self.geo.lifts
        if any(h[s][1] <= h[s][0] for s in lifts):
            return True
        if any(set(self.geo.lines[i][5:7]) & lifts for i in self.teleports & self.seen_lines if i not in self.links):
            return True
        return any(self.unvisited(n, h) for s in lifts for n in self.geo.neighbours(s) | {s})

    def pad_ok(self, i, c, lv):
        """Teleport line i's pad can be stepped onto from cell c (levels lv):
        it's no more than a step up, or it's a lift (one lv doesn't hold
        still) that it has seen a switch for, to lower it first."""
        pc = self.plan.cell(self.spot(i, 1, 24))
        g = self.geo
        if not (0 <= pc[0] < g.nx and 0 <= pc[1] < g.ny):
            return False
        a, p = lv[c[1]][c[0]], lv[pc[1]][pc[0]]
        if a is None or p is None:
            return False
        bs = g.lines[i][6]
        return p[0] - a[0] <= pt.STEP or (p[2] and bs is not None and bool(self.lift_switches(bs)))

    def use_blocked(self, i):
        """Using line i from here would hit a wall first, as Doom's use does:
        a line between with no action and no opening there (a one-sided wall,
        a ledge or a shut door in the way)."""
        p = self.pos()
        (x1, y1), (x2, y2) = self.geo.lines[i][:2]
        mid = ((x1 + x2) / 2, (y1 + y2) / 2)
        n = max(1, int(math.dist(p, mid) / 4))
        cells = {self.plan.cell((p[0] + (mid[0] - p[0]) * k / n, p[1] + (mid[1] - p[1]) * k / n)) for k in range(n + 1)}
        h = self.heights()
        for k in {k for c in cells for k in self.cell_lines.get(c, ())} - {i}:
            a, b, _f, sp, _t, fs, bs = self.geo.lines[k]
            if sp in SPECIALS or cross(p, mid, a, b) is None:
                continue
            if bs is None or min(h[fs][1], h[bs][1]) - max(h[fs][0], h[bs][0]) <= 0:
                return True
        return False

    def call_lift(self, s):
        """Lift s is out of reach: go and use a switch that moves it (the one
        that sent it down before, or the nearest it has seen tagged to it),
        then go for what that opened (catch)."""
        doors = self.doors()
        lv = self.plan.levels(self.route_heights(doors), self.solid(), frozenset(self.static | self.dead.keys()))
        dist, prev = self.reach(lv, doors)
        cands = [self.lift_switch[s]] if s in self.lift_switch else [(i, 0) for i in self.lift_switches(s)]
        best = None
        for i, side in cands:
            c = self.near(self.spot(i, side), dist, lv, line=i, use=i)
            if c is not None and (best is None or dist[c] < dist[best[0]]):
                best = (c, i, side)
        if best is None:
            raise pt.Abort("can't get to a switch that calls the lift")
        c, i, side = best
        a, b, _flags, sp, _tag, fs, _bs = self.geo.lines[i]
        spec = SPECIALS[sp]
        self._calling = True
        try:
            self.go_to(c, prev, lv)
            try:
                self.drive(self.spot(i, side, 24), 0, True)
            except pt.Abort:
                pass
            self.face(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2))
            if pt.seg_dist(self.pos(), a, b) > pt.USE_RANGE or self.use_blocked(i):
                raise pt.Abort("couldn't get within reach of the switch that calls the lift")
            pressed, lifts = self.heights(), self.seen_lifts()
            self.press()
            if spec.trigger == "S1":
                self.done.update(("line", j) for j in self.switch_of.get(i, (i,)))
            self.event("switch", f"{spec.trigger} {spec.kind} by {self.name(fs)}, to call {self.name(s)}", False)
            for _ in range(40):
                self.tic()
                lowered = [t for t in lifts if self.heights()[t][0] < pressed[t][0] - pt.STEP]
                if lowered:
                    if spec.trigger == "SR":
                        self.lift_switch.update((t, (i, side)) for t in lowered)
                    self.catch(lowered, pressed)
                    break
            else:
                self.note("lift", f"{self.name(s)} didn't go down")
        finally:
            self._calling = False

    def catch(self, moved, was):
        """Lifts it set off went down (heights `was` before): as a player does,
        go at once, before they come back, for something new they opened: the
        cheapest unexplored target (an edge it hasn't seen past, a pad it
        hasn't been through, a switch, door or key) it can get to now and
        couldn't with the lifts where they were. Failing that, ride up one that
        leads somewhere it hasn't been. Otherwise it leaves them."""
        for _ in range(40):
            h = [self.heights()[s] for s in moved]
            self.tic()
            if [self.heights()[s] for s in moved] == h:
                break
        doors = self.doors()
        now = self.route_heights(doors)
        old = list(now)
        for s in moved:
            old[s] = was[s]
        frozen = self.static | self.dead.keys()
        lv_old = self.plan.levels(old, self.solid(), frozenset(frozen | set(moved)))
        dist_old, _ = self.reach(lv_old, doors)
        had = {(k, w[:2]) for _d, k, _c, w in self.options(lv_old, dist_old)}
        lv = self.plan.levels(now, self.solid(), frozenset(frozen))
        dist, prev = self.reach(lv, doors)
        new = [o for o in self.options(lv, dist) if o[1] != "again" and (o[1], o[3][:2]) not in had]
        if new:
            _d, kind, c, what = min(new, key=lambda o: o[0])
            self.note("lift", f"goes for a {kind} that {'/'.join(self.name(s) for s in moved[:3])} opened")
            try:
                self.act(kind, c, what, lv, prev)
            except pt.Abort as e:
                self.note("lift", f"missed it: {e}")
            return
        h = self.heights()
        up = [s for s in moved if self.lift_worth(self.geo.sectors[s][6], h)]
        if up:
            self.ride_up(up, was)

    def ride_up(self, lowered, was):
        """Run onto one of the lowered lifts before it goes back up, and ride it up."""
        # Once it's down, the lift is a floor like any other: plan a way onto
        # it that doesn't clip the ledges round it.
        added = set(lowered) - self.static
        self.static |= added
        try:
            doors = self.doors()
            lv = self.plan.levels(self.route_heights(doors), self.solid(), frozenset(self.static | self.dead.keys()))
            dist, prev = self.reach(lv, doors)
            # Standing well onto it, the nearest such spot (on a lift too
            # narrow for that, the nearest spot on it at all).
            low = set(lowered)
            on = [c for c in dist if self.inside(c, low, 1)] or [c for c in dist if self.inside(c, low, 0)] or \
                [c for c in dist if (self.plan.under[c[1]][c[0]] or set()) & low]
            if not on:
                self.note("lift", f"no way it knows onto {'/'.join(self.name(t) for t in lowered)}")
                return
            c = min(on, key=dist.get)
            s = next(iter(self.plan.under[c[1]][c[0]] & low))
            self.note("lift", f"runs for {self.name(s)}, which went down ({dist[c] * pt.GRID:.0f} away)")
            try:
                self.go_to(c, prev, lv)
            except pt.Abort as e:
                self.note("lift", f"missed {self.name(s)}: {e}")
                return
            still, f = 0, self.heights()[s][0]
            for _ in range(10 * 35):   # ride it back up (if it comes back up); a lift that
                if f >= was[s][0] or still >= 140:   # keeps moving short of that is given up on
                    break
                self.tic()
                still, f = (still + 1 if self.heights()[s][0] == f else 0), self.heights()[s][0]
        finally:
            self.static -= added

    def quiet(self, before):
        """Before a switch, if anything near it moved since `before`, wait
        (up to 3 s) for it to stop, as a player does after a door slams
        behind them: a switch used on a door still on the move does nothing."""
        g = self.geo
        p = self.pos()
        near = [s for s in range(len(g.sectors))
                if any(pt.seg_dist(p, *g.lines[k][:2]) <= NEARBY for k in g.sector_lines[s])]
        h = before
        for _ in range(35):
            now = self.heights()
            if all(now[s] == h[s] for s in near):
                return
            h = now
            self.tic(n=3)

    def aim_z(self, i, side):
        """Height of the middle of what's showing of line i's `side`: the
        switch texture of a shootable switch, else the wall face."""
        _a, _b, _f, _sp, _t, fs, bs = self.geo.lines[i]
        h = self.heights()
        near, far = (fs, bs) if side == 0 else (bs, fs)
        if far is None:
            return sum(h[near]) / 2
        (nf, nc), (ff, fc) = h[near], h[far]
        upper, lower, mid = self.textures[i][side]
        parts = [(upper, (max(fc, nf), nc)), (lower, (nf, min(ff, nc))), (mid, (max(nf, ff), min(nc, fc)))]
        lo, hi = next((span for tex, span in parts if is_switch((tex,)) and span[1] > span[0]),
                      max((span for _tex, span in parts), key=lambda s: s[1] - s[0]))
        return (lo + hi) / 2

    def shoot(self, i, side):
        """Fire at line i's middle, aiming up or down at what's showing."""
        (x1, y1), (x2, y2) = self.geo.lines[i][:2]
        mid = ((x1 + x2) / 2, (y1 + y2) / 2)
        d = max(1.0, math.dist(self.pos(), mid))
        rise = self.aim_z(i, side) - (self.var("POSITION_Z") + 41)
        self.face(mid, pitch=-math.degrees(math.atan2(rise, d)))
        self.press("attack")
        self.tic(n=8)
        self.face(self.var("ANGLE"), pitch=0.0)

    # -- searching -----------------------------------------------------------
    def showing(self, i, side):
        """The textures on line i's `side`."""
        tex = self.textures[i][side]
        return {t for t in tex or () if t != "-"}

    def wall_sides(self, i, h):
        """The sides of line i that are a wall to stand at: a one-sided
        line's front, or the side of a two-sided line that faces a shut
        sector or a ledge too high to step up (heights `h`)."""
        _a, _b, _f, _sp, _t, fs, bs = self.geo.lines[i]
        if bs is None:
            return (0,)
        out = []
        for side, (near, far) in enumerate(((fs, bs), (bs, fs))):
            (nf, nc), (ff, fc) = h[near], h[far]
            if nc - nf >= pt.HEIGHT_P and (fc - ff <= 0 or ff - nf > pt.STEP):
                out.append(side)
        return tuple(out)

    def doorish(self, i, side):
        """Line i's `side` shows a door's texture (not a door track's)."""
        return any(t.startswith(DOORISH) and not t.startswith(NOT_DOOR) for t in self.showing(i, side))

    def cue(self, i, side):
        """Whether the wall stands out as a player would notice: a switch or
        a door's texture, or a texture none of the faces either side of it in
        the same room has."""
        tex = self.showing(i, side)
        if is_switch(tex) or self.doorish(i, side):
            return True
        a, b, _f, _sp, _t, fs, bs = self.geo.lines[i]
        room = fs if side == 0 else bs
        others = []
        for j in set(self.line_ends[a]) | set(self.line_ends[b]):
            if j == i:
                continue
            _a2, _b2, _f2, _sp2, _t2, fs2, bs2 = self.geo.lines[j]
            others += [self.showing(j, s2) for s2, sec in ((0, fs2), (1, bs2)) if sec == room]
        others = [o for o in others if o]
        return bool(tex and others) and all(not tex & o for o in others)

    def search_options(self, dist, lv):
        """(cost, kind, cell, what): walls it has seen and not searched
        ("wall"), and edges between two floors it has seen, can walk across
        and has never walked between ("cross": a walk-over line is invisible,
        so a stuck player crosses where they haven't)."""
        h = self.heights_known()
        g, plan = self.geo, self.plan
        out = []
        for i in self.seen_lines:
            a, b, flags, sp, _tag, fs, bs = g.lines[i]
            if i in self.door_lines or ("line", i) in self.done or math.dist(a, b) < 16:
                continue
            for side in self.wall_sides(i, h):
                if (i, side) in self.searched:
                    continue
                c = self.near(self.spot(i, side, 32), dist, use=i)
                if c is None:
                    continue
                w = CUE if self.cue(i, side) else 1.0
                out.append((dist[c] * w * self.rng.uniform(0.85, 1.15), "wall", c, ("wall", i, side)))
            pair = frozenset((fs, bs))
            if bs is None or len(pair) < 2 or flags & 1 or i in self.teleports or pair in self.crossed \
                    or pair in self.tried or math.dist(a, b) < 32:
                continue
            for side in (0, 1):
                p, q = plan.cell(self.spot(i, side, 24)), plan.cell(self.spot(i, 1 - side, 24))
                if p not in dist or not (0 <= q[0] < g.nx and 0 <= q[1] < g.ny) or (p, q) in plan.cut \
                        or not plan.step_ok(lv[p[1]][p[0]], lv[q[1]][q[0]]):
                    continue
                out.append((dist[p] * self.rng.uniform(0.85, 1.15), "cross", p, ("cross", i, side)))
        return out

    def cross_edge(self, c, what, lv, prev):
        """Walk across line i from `side` to the floor on its other side."""
        _, i, side = what
        self.tried.add(frozenset(self.geo.lines[i][5:7]))
        self.go_to(c, prev, lv)
        try:
            self.drive(self.spot(i, 1 - side, 24), 0, True)
        except pt.Abort:
            pass

    def heard(self, i, before, moving):
        """Sectors near line i that moved since `before` (not ones already on
        the move, nor doors it knows of): what using or shooting it did."""
        a, b = self.geo.lines[i][:2]
        mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        now, known, g = self.heights(), self.doors(), self.geo
        return [s for s, hs in enumerate(now) if hs != before[s] and s not in moving and s not in known and any(
            pt.seg_dist(mid, *g.lines[k][:2]) <= NEARBY for k in g.sector_lines[s])]

    def search(self, c, what, lv, prev):
        """Walk up to a wall, use it, and if nothing moves, shoot it."""
        _, i, side = what
        self.searched.add((i, side))
        self.go_to(c, prev, lv)
        a, b, _flags, sp, _tag, fs, bs = self.geo.lines[i]
        try:
            self.drive(self.spot(i, side, 24), 0, True)
        except pt.Abort:
            pass
        if pt.seg_dist(self.pos(), a, b) > pt.USE_RANGE:
            raise pt.Abort("couldn't get within reach of the wall")
        self.face(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2))
        h0 = self.heights()
        self.tic(n=4)
        before = self.heights()
        # Already on the move, or moving lately (a lift on its way back, a
        # platform that goes up and down by itself), or found before: not a find.
        moving = {s for s, hs in enumerate(before) if hs != h0[s]} | self.found_secs | {
            s for s, t in self.moved_at.items() if self.tics - t <= RECENT}
        how = "using"
        self.press()
        self.tic(n=20)
        spec = SPECIALS.get(sp)
        if spec and spec.trigger in ("S1", "SR"):
            # A switch it took for a wall (a face): using it, it clicks and
            # changes, so now it knows it used a switch.
            self.done.update(("line", j) for j in self.switch_of.get(i, (i,)))
            self.noticed.add(i)
            self.event("switch", f"{spec.trigger} {spec.kind} by {self.name(fs)}, found searching",
                       False if spec.kind == "lift" else None)
            self.look_round()
            return
        moved = self.heard(i, before, moving)
        if not moved:
            how = "shooting"
            self.shoot(i, side)
            self.tic(n=20)
            moved = self.heard(i, before, moving)
        if not moved:
            return
        if spec and spec.trigger == "D" and bs is not None:
            self.door_lines[i] = (bs, spec.key)   # a door: now it knows, it can open it again
        self.found_secs |= set(moved)
        names = sorted({self.name(s) for s in moved})
        self.event("found", f"{how} a wall by {self.name(fs if side == 0 else bs)} moved "
                   f"{'/'.join(names[:3])}{'...' if len(names) > 3 else ''}")
        self.look_round()

    def seen_sectors(self):
        """Sectors either side of a line it has seen, but not doors it opens by
        hand or lifts (they go back by themselves, which tells it nothing new)."""
        if self._seen_n != len(self.seen_lines):
            self._seen_n = len(self.seen_lines)
            self._seen_secs = {s for i in self.seen_lines for s in self.geo.lines[i][5:7] if s is not None} \
                - self.geo.lifts
        return self._seen_secs - self.doors()

    def notice_moves(self):
        """A floor or ceiling it has seen moved since it last looked, as far
        as it knows (seen, or heard: a walk-over line it crossed, a switch it
        used): the edges it has looked round from
        and the places it couldn't reach are worth another try, as for progress,
        a few times between real progress, and once for each thing that moves
        (a crusher or a platform goes on moving)."""
        h = self.heights_known()
        last, self._h_last = self._h_last, h
        if last is None or self.moves >= MOVES:
            return False
        moved = {s for s in self.seen_sectors() if h[s] != last[s]}
        if not moved - self.movers:
            return False
        self.movers |= moved
        self.moves += 1
        self.looked.clear()
        self.failed.clear()
        self.tries.clear()
        self.blocked.clear()
        self.static.clear()
        self.retried = False
        return True

    def settle(self):
        """With nothing left to try: if something it has seen is moving, wait
        (up to 5 s) for it to stop, then look again. True if anything moved."""
        moved = False
        for _ in range(35):
            h = self.heights_known()
            self.tic(n=5)
            if not any(self.heights_known()[s] != h[s] for s in self.seen_sectors()):
                break
            moved = True
        if moved:
            self.look_round()
        return self.notice_moves() or moved

    def explore(self):
        try:
            return self._explore()
        except OutOfTime:
            return f"--max-time {self.args.max_time:g} min"

    def _explore(self):
        for c in ("god", "notarget", "kill monsters"):
            self.game.send_game_command(c)
        self.tic(n=35)
        self.say(f"EXPLORE {self.args.map.upper()} skill {self.args.skill} seed {self.args.seed}: no route, "
                 "monsters removed, god mode")
        self.look_round()
        cap = self.args.max_time * 60 * 35
        while self.tics < cap:
            self.notice_moves()
            doors = self.doors()
            lv = self.plan.levels(self.route_heights(doors), self.solid(), frozenset(self.static | self.dead.keys()))
            dist, prev = self.reach(lv, doors)
            # A key or switch it gave up on is worth another go a minute
            # later (two after it gave up on it twice, and so on): it may have
            # found another way up since.
            for t in [t for t, at in self.gave_up.items() if self.tics - at > RETRY * 2 ** (self.given[t] - 1)]:
                del self.gave_up[t]
                self.failed.discard(t)
                self.tries[t] = 0
            opts, pits = self.split_pits(self.options(lv, dist), dist, lv)
            if not opts and (self.blocked or self.failed or self.static or self.dead) and not self.retried:
                # Before giving up, try again what it got stuck on once: a lift
                # may be down now, a door it bumped into open, a lift that didn't
                # come may come now.
                self.retried = True
                self.blocked.clear()
                self.failed.clear()
                self.static.clear()
                self.dead.clear()
                continue
            if not opts and self.moves < MOVES and self.settle():
                continue
            if not opts:
                # Nothing left it knows of: as a stuck player does, go along
                # the walls it has seen using them and shooting them.
                opts, more = self.split_pits(self.search_options(dist, lv), dist, lv)
                pits += more
                if not opts and self.blocked:
                    # What it marked as in the way may wall it in where it
                    # stands: look again without it before giving up.
                    self.blocked.clear()
                    continue
                if not opts and self.dead and not self.revived:
                    # Trapped behind lifts that didn't come: try them once more.
                    self.revived = True
                    self.dead.clear()
                    continue
                if not opts and pits:
                    # Nothing left up here: down into the pit, then.
                    self.note("drop", "nothing left up here: down where it sees no way back up")
                    self.searching = True   # (its search goes on down there)
                    opts = pits
                if not opts:
                    done = [f"searched {len(self.searched)} walls"] if self.searched else []
                    done += [f"crossed {len(self.tried)} edges"] if self.tried else []
                    return "nothing left it knows to try" + (f" ({', '.join(done)})" if done else "")
                if not self.searching:
                    self.searching = True
                    self.note("search", "nothing left it knows to try: searching the walls")
            _, kind, c, what = min(opts, key=lambda o: o[0])
            blocked = set(self.blocked) if what[0] in ("wall", "cross") else None
            try:
                if what[0] == "wall":
                    self.search(c, what, lv, prev)
                elif what[0] == "cross":
                    self.cross_edge(c, what, lv, prev)
                else:
                    self.act(kind, c, what, lv, prev)
            except Replan:
                pass
            except Teleported:
                if kind == "teleport":
                    if self._landed[0] is None:   # (teleported() learnt the pad it crossed)
                        self.learn(what[1], self._landed[1])
                else:
                    # It stepped on a teleporter on the way. It knows that one now
                    # and keeps off it, but if the only way there is over pads
                    # it can't tell apart, give the target up after a few goes.
                    self.missed(what, c, 3)
                self.tic(n=18)
                try:
                    self.look_round()   # where is this?
                except Teleported:
                    pass
            except pt.Abort:
                if not self.game.is_episode_finished():
                    if what[0] in ("wall", "cross"):
                        # The wall is searched either way; what it bumped
                        # into on the way shouldn't cut it off from the rest.
                        self.blocked = blocked
                        continue
                    # Getting stuck marked the way it tried as blocked, so a
                    # key or a switch is worth another way round, twice.
                    self.missed(what, c, 1 if what[0] == "cell" else 3)
            if self.game.is_episode_finished():
                if not self.events or self.events[-1][1] != "exit":
                    self.event("exit", "walked over the exit")
                return None
        return f"--max-time {self.args.max_time:g} min"

    def way_back(self, dist, lv):
        """The cells it can get to (dist) from which it knows a way back to
        where it stands: on foot, by a lift, through a teleporter it has used."""
        plan = self.plan
        s = plan.free_near(plan.cell(self.pos()), lv)
        rev = {}
        for c, ts in self._jumps.items():
            for t, _i in ts:
                rev.setdefault(t, []).append(c)
        back, todo = {s}, [s]
        while todo:
            c = todo.pop()
            for n in rev.get(c, ()):
                if n in dist and n not in back:
                    back.add(n)
                    todo.append(n)
            for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)):
                n = (c[0] + di, c[1] + dj)
                if n not in dist or n in back or not plan.can_step(n, c, lv) or (n, c) in plan.cut \
                        or plan.blocked(n, c):
                    continue
                if di and dj and not (plan.can_step(n, (c[0], n[1]), lv) and plan.can_step(n, (n[0], c[1]), lv)):
                    continue
                back.add(n)
                todo.append(n)
        return back

    def split_pits(self, opts, dist, lv):
        """Options down in a pit (past a drop with no way back, as far as it
        knows, in ground it has seen all of) it leaves for last, unless there's
        something there to go for (a key, switch, door, teleporter, the exit):
        (the rest, those)."""
        if not opts:
            return opts, []
        back = self.way_back(dist, lv)
        if len(back) == len(dist):
            return opts, []
        g = self.geo
        h = self.heights_known()
        closed = {s for s, (f, c) in enumerate(h) if c - f <= 0}
        pit = {}   # cell past a drop -> it's in a pit

        def in_pit(c):
            if c in back or c not in dist:
                return False
            if c not in pit:
                part, todo, edge = {c}, [c], False
                while todo and not edge:
                    x = todo.pop()
                    edge = self.frontier(x, closed)
                    for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)):
                        n = (x[0] + di, x[1] + dj)
                        if n in dist and n not in back and n not in part and 0 <= n[0] < g.nx and 0 <= n[1] < g.ny:
                            part.add(n)
                            todo.append(n)
                pit.update(dict.fromkeys(part, not edge))
            return pit[c]

        keep, later = [], []
        for o in opts:
            _, kind, c, what = o
            if what[0] == "cross":   # where crossing the edge takes it
                c = self.plan.cell(self.spot(what[1], 1 - what[2], 24))
            (later if kind in ("frontier", "unvisited", "again", "doubt", "wall", "cross") and in_pit(c)
             else keep).append(o)
        return keep, later

    def missed(self, what, c, chances):
        """It didn't get to `what` (at cell c): after `chances` goes give up on it."""
        target = what[:2] if what[0] != "cell" else ("cell", c)
        self.tries[target] += 1
        if self.tries[target] >= chances:
            self.failed.add(target)
            if what[0] != "cell":
                self.gave_up[target] = self.tics
                self.given[target] += 1

    # -- report --------------------------------------------------------------
    def report(self, stopped, crit, boss):
        g = self.geo
        self.say("")
        if stopped is None:
            self.say(f"EXITED at {pt.clock(self.tics)}")
        else:
            self.say(f"NO EXIT: stopped at {pt.clock(self.tics)} ({stopped})")
            if boss:
                self.say("  the exit opens on a monster's death (UMAPINFO bossaction), which ViZDoom doesn't run and "
                         "this run has no monsters for: read the stretches before the boss fight only")
        line = f"walked {self.walked:,.0f}"
        if crit:
            line += f"; the critical path is {crit:,.0f} ({self.walked / crit:.1f}x)"
        standable = sum(1 for row in g.cell_sector for s in row if s is not None)
        self.say(line + f"; saw {len(self.known) / max(standable, 1):.0%} of the map")
        marks = [0] + [e[0] for e in self.events if e[5]] + [self.tics]
        gaps = sorted(((b - a, a, b) for a, b in zip(marks, marks[1:]) if b - a >= STALL), reverse=True)[:5]
        if gaps:
            self.say("longest stretches with no key, switch, locked door or exit (where it spent them):")
        for span, a, b in gaps:
            stretch = [(s, x, y) for t, s, x, y in self.samples if a <= t < b and s is not None]
            where = Counter(s for s, _x, _y in stretch)
            total = sum(where.values()) or 1
            top = ", ".join(f"{self.name(s)} {n / total:.0%}" + ("" if self.names else self.around(s, stretch))
                            for s, n in where.most_common(4))
            self.say(f"  {pt.clock(span)} from {pt.clock(a)} to {pt.clock(b)}: {top}")
        return gaps


def level_info(module, wads, slot):
    """Sector names (SECTORS order), the reach model's critical path length,
    and whether a monster's death opens the exit (UMAPINFO bossaction), of a
    level module. For an id map (an IWAD given as the WAD) the critical path
    comes from data/metrics/metrics_progression.csv. Otherwise (None, None, False)."""
    if not module:
        from levels.wad import IWADS
        iwads = {os.path.realpath(p) for p in IWADS.values() if p}
        crit = None
        if len(wads) == 1 and os.path.realpath(wads[0]) in iwads:
            with open(os.path.join(pt.ROOT, "data", "metrics", "metrics_progression.csv")) as f:
                row = next((r for r in csv.DictReader(f) if r["map"] == slot.upper()), None)
            if row and row.get("crit_path_len"):
                crit = float(row["crit_path_len"])
        return None, crit, False
    from levels import checks
    from levels.mapgen import compile_level
    from levels.model import load
    from levels.reach import umapinfo_boss
    sys.path.insert(0, os.path.join(pt.ROOT, "scripts", "metrics"))
    import progression_metrics as pm
    level = load(importlib.import_module(f"levels.{module}"), pt.place(module))
    _m, md, res = checks.findings(level, compile_level(level)).reach
    crit = pm.analyse(md, res)[0].get("crit_path_len")
    return list(level.sectors), (crit if isinstance(crit, (int, float)) else None), bool(umapinfo_boss(level.umapinfo))


def run(args, vzd):
    m = pt.find_map(args.wad, args.map.upper())
    if not m:
        print(f"{args.map} not found as a Doom-format map in {args.wad}")
        return 2
    t0 = time.time()
    names, crit, boss = level_info(args.module, args.wad, args.map)
    r = Explorer(args, vzd, pt.Geometry(m), line_textures(m))
    r.names = names
    stopped = "error"
    try:
        stopped = r.explore()
    finally:
        r.report(stopped, crit, boss)
        r.game.close()
        if r.recording:
            pt.move_demo(r.recording_part, r.recording)
            with open(r.recording + ".json", "w") as f:
                json.dump({"wad": pt.wad_hash(args.wad)}, f)
            print(f"recorded to {r.recording}; watch it with --replay --explore")
    print(f"DONE ({time.time() - t0:.1f} s)")
    return 0 if stopped is None else 1
