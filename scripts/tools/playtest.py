#!/usr/bin/env python3
"""Scripted, headless playtests of DOOM II maps, run in ViZDoom.

    uv run --with vizdoom scripts/tools/playtest.py LEVEL [--skill 4] [--shots DIR] [--from NAME]
    uv run --with vizdoom scripts/tools/playtest.py LEVEL --fight [--seed N] [--watch]
    uv run --with vizdoom scripts/tools/playtest.py LEVEL --explore [--seed N] [--watch]
    uv run --with vizdoom scripts/tools/playtest.py LEVEL --replay [--explore] [--video FILE.mp4 [--hd]]
    uv run --with vizdoom scripts/tools/playtest.py LEVEL --play [--monsters | --buddha]   # you play; then a report
    uv run --with vizdoom scripts/tools/playtest.py --play --recording DIR       # a play's report again
    python3 scripts/tools/playtest.py LEVEL --describe     # start, keys, special lines (no ViZDoom needed)

LEVEL is a level module (e.g. nukage_drain): the WAD and slot its set gives it
(levels/sets; a module in no set is in wads/scratch/LEVEL.WAD as MAP01) and the
script levels/playtests/LEVEL.playtest. `WAD... MAP [SCRIPT]` names them instead.

ViZDoom (pip install vizdoom) runs a ZDoom-based engine as a Python library.
The script drives the player with real inputs, as fast as the machine runs
the game: a minute of play takes a few seconds, with no window. ZDoom's strict
Doom compatibility is on, so it plays by vanilla rules where ZDoom can: pressing
use stops at the first line with an action, even a walk-over one, and monsters
are infinitely tall.

SCRIPT is a text file, one step per line, `#` starts a comment. Coordinates
are map units; a line is named by any point within 8 units of it (use its
midpoint). Steps run in order:

    walk X Y [X Y ...]        run to each point in turn. The runner finds its own way there
                              round walls, pillars, steps too high to climb and closed doors,
                              and avoids damaging floors when it can; extra points only
                              matter to force a route. Picks up items, crosses walk-over
                              lines, enters secrets. Fails if there's no way there, or the
                              player makes no progress for 2 s.
    open X Y                  walk up to that line, open the door behind it from the player's
                              side and wait until it's passable. A door already open is left
                              alone (using an open DR door would close it again).
    use X Y                   walk up to that line and press use on it (switches)
    exit X Y                  `use` an exit line, then expect the level to end within 3 s
    shoot X Y                 face the line and fire (gun-activated lines)
    teleport X Y [ANGLE]      put the player at X Y (ANGLE: 0 east, 90 north)
    give ITEM                 console `give`, e.g. bluecard, rocketlauncher
    killall                   kill every monster (so they don't block `walk`)
    look ANGLE [PITCH]        turn the view (PITCH: positive looks down)
    wait TICS                 35 tics = 1 second of game time
    shot NAME                 screenshot to SHOTS/NAME.png, then hold still for 1 s
    checkpoint NAME           save the game here; `--from NAME` starts from this point
    expect floor X Y OP N     floor height at X Y        OP: == != < <= > >=
    expect ceil X Y OP N      ceiling height at X Y (doors: open when ceil > floor)
    expect has ITEM           the player has picked up an ITEM (or been given one): a pickup
                              of that class is gone from the map. BasicArmor means any armor;
                              PowerIronFeet the radiation suit. Keys and weapons by class name.
    expect pos X Y [TOL]      player within TOL (default 16) of X Y
    expect secrets OP N       secrets found;  also: kills, items

`--from NAME` loads the save made at `checkpoint NAME` by an earlier run and
carries on after it. A save only counts if the WAD, map, skill and every
script line up to the checkpoint are unchanged; otherwise the run says so and
starts from the beginning, saving checkpoints as it goes. Saves live in
~/.cache/playtest/.

The player has god mode and notarget, so tests check wiring, not balance.

--fight plays the route for real, to test balance: no god mode, and the
monsters stay alive (`killall` and `checkpoint` are skipped). It aims to play
like a person, so its trouble is the map's: between steps it fights the
nearest monster on screen with the best weapon it has ammo for at that range
(no shells beyond 512 units, no bullets beyond 768, and beyond that only heavy
monsters, with cells or rockets), strafes onto safe floor only, backs away
from melee monsters, turns to look when a monster hits it from out of sight,
and doesn't stop to fight on damaging floor. It picks up whatever it can use
within 512 units' walk (the build's detour curve), and goes up to 1536 for
health, armor or ammo it's low on. A walk that stops getting closer for 2 s
(sliding along a wall or a raised lift counts) is stuck. It plays in buddha
mode: when it would die, the death is counted with its place, time and a
label, and it's healed, so one run covers the whole map. Labels: hazard (on a
damaging floor), starved (no ammo for any weapon but the pistol), unseen (no
monster on screen in the last second), stuck (moved under 32 units in 2 s),
else combat. A fight measures the map, not the bot, so it doesn't stop for the
bot: a step it gets stuck on, or 3 deaths within 128 units and 30 s (a loop),
is listed as skipped and the player is warped to where the step was going.
--max-time MIN (default 15) stops the run when the game clock passes it. At
the end it reports each section of the script (each comment block starts
one): time, kills, damage taken, deaths, health and armor, and ammo fired;
then the deaths with their labels and the skipped steps. Check starved deaths
against the build's resource curve (levels/balance.py): with ammo to spare
there, the bot wasted it. Results vary with --seed (default 1; the same seed
plays the same way). Every --fight run is recorded to
~/.cache/playtest/recordings/, one recording per WAD, map, skill and seed
(the latest run replaces it).

--explore plays with no script: a bot that knows only what it has seen finds
its own way to the exit, to show where players get lost (scripts/tools/explore.py
says how). Its runs are recorded too, apart from --fight's.

--play opens the map for you to play, in a window at normal speed, and
records it, so the explorer's runs can be held up against a person's
(scripts/tools/play.py says how). L marks "I'm lost", K ends the play.

--watch shows the game in a window at normal speed. --replay plays back the
last --fight recording (with --explore, the last --explore one) of MAP at
--skill and --seed (or --recording FILE) in a window;
add --video FILE.mp4 to render it, with sound, using ffmpeg instead (--hd: at 1920x1080,
widescreen, instead of 640x480). A recording only plays
back right with the WAD it was made with.

Exit status: 0 all checks passed (--explore, --play: it exited), 1 a check failed,
the wiring run got stuck, a fight hit --max-time or an explore run found no
exit, 2 the engine or script broke. Deaths and skipped steps in a --fight run
are in its report, not its exit status.
"""
import argparse
import hashlib
import heapq
import json
import math
import os
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import time
import zlib
from importlib.util import find_spec

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LEVELS = os.path.join(ROOT, "levels")
sys.path.insert(0, ROOT)
from levels.sets import place  # noqa: E402
from levels.wad import IWAD as DEFAULT_IWAD  # noqa: E402  DOOM2_WAD from .env or the environment
from levels.doom2 import BOOM_SPECIALS  # noqa: E402
CACHE = os.path.expanduser("~/.cache/playtest")
WIDTH, HEIGHT = 640, 480
# ZDoom's "Doom (strict)" compatibility (compatmode 2), flag by flag: `+compatmode 2`
# on the command line sets that cvar but not the flags it stands for.
VANILLA = ("badangles corpsegibs crossdropoff dehhealth floormove hitscan invisibility light limitpain "
           "maskedmidtex missileclip nodoorlight nopassover notossdrops pointonline shorttex soundtarget "
           "spritesort stairs trace useblocking wallrun").split()
VANILLA_ARGS = " ".join(f"+compat_{f} 1" for f in VANILLA)
OPS = {"==": lambda a, b: a == b, "!=": lambda a, b: a != b, "<": lambda a, b: a < b,
       "<=": lambda a, b: a <= b, ">": lambda a, b: a > b, ">=": lambda a, b: a >= b}
COUNTERS = {"secrets": "SECRETCOUNT", "kills": "KILLCOUNT", "items": "ITEMCOUNT"}
# `expect has` names whose pickups have other class names.
PICKUPS = {"PowerIronFeet": ("RadSuit",), "BasicArmor": ("GreenArmor", "BlueArmor")}

RADIUS, HEIGHT_P, STEP, USE_RANGE = 16, 56, 24, 64
GRID = 16
SHIFT = 7.5   # how far off a cell's centre the planner may stand the player's box, to fit a gap
DAMAGING = {4, 5, 7, 11, 16}
USE_DOORS = {1, 26, 27, 28, 31, 32, 33, 34, 117, 118}   # doors the player opens by using them
STUCK_TICS, ARRIVE, PASS_BY = 70, 3, 24
LOOP_DEATHS, LOOP_RADIUS, LOOP_TICS = 3, 128, 30 * 35   # this many deaths this close together is a loop
BULLET_RANGE = 768     # the bot doesn't spend bullets on monsters farther away than this
SHELL_RANGE = 512      # nor shells: the shotgun's spread misses most pellets beyond it
MONSTERS = {"Zombieman", "ShotgunGuy", "ChaingunGuy", "WolfensteinSS", "DoomImp", "Demon", "Spectre", "LostSoul",
            "Cacodemon", "HellKnight", "BaronOfHell", "Revenant", "Fatso", "Arachnotron", "PainElemental", "Archvile",
            "Cyberdemon", "SpiderMastermind"}
MELEE = {"Demon", "Spectre", "LostSoul", "Revenant"}
HEAVY = {"Cacodemon", "HellKnight", "BaronOfHell", "Revenant", "Fatso", "Arachnotron", "PainElemental", "Archvile",
         "Cyberdemon", "SpiderMastermind"}
SIGHT = 2048           # the bot ignores monsters farther away than this
AMMO = {"bullets": "AMMO2", "shells": "AMMO3", "rockets": "AMMO5", "cells": "AMMO6"}
RECORDINGS = os.path.join(CACHE, "recordings")
HEALTH_ITEMS = {"Stimpack", "Medikit", "Soulsphere", "Megasphere", "Berserk"}
AMMO_ITEMS = {"Clip", "ClipBox", "Shell", "ShellBox", "RocketAmmo", "RocketBox", "Cell", "CellPack", "Backpack",
              "Shotgun", "SuperShotgun", "Chaingun", "RocketLauncher", "PlasmaRifle"}
ARMOR_ITEMS = {"GreenArmor", "BlueArmor", "Megasphere"}
AMMO_PICKUPS = {"bullets": {"Clip", "ClipBox", "Chaingun"}, "shells": {"Shell", "ShellBox", "Shotgun", "SuperShotgun"},
                "rockets": {"RocketAmmo", "RocketBox", "RocketLauncher"}, "cells": {"Cell", "CellPack", "PlasmaRifle"}}
AMMO_MAX = {"bullets": 200, "shells": 50, "rockets": 50, "cells": 300}   # without a backpack
WEAPON_SLOTS = {"Shotgun": 3, "SuperShotgun": 3, "Chaingun": 4, "RocketLauncher": 5, "PlasmaRifle": 6}
FORAGE = 1024          # path length the bot goes out of its way for what it's low on (half that for the rest)
# Solid decorations the player has to go round, by radius. Monsters aren't here:
# scripts kill them first, and their corpses keep their names.
SOLID = {"ExplosiveBarrel": 10, "TechLamp": 16, "TechLamp2": 16, "Column": 16, "TallGreenColumn": 16,
         "ShortGreenColumn": 16, "TallRedColumn": 16, "ShortRedColumn": 16, "BlueTorch": 16, "GreenTorch": 16,
         "RedTorch": 16, "ShortBlueTorch": 16, "ShortGreenTorch": 16, "ShortRedTorch": 16, "Candelabra": 16,
         "TechPillar": 16, "EvilEye": 16, "FloatingSkull": 16, "HeartColumn": 16, "SkullColumn": 16,
         "Stalagtite": 16, "TorchTree": 16, "BigTree": 32, "HangNoGuts": 16}


class ScriptError(Exception):
    pass


class Abort(Exception):
    """The run can't go on (stuck, no route, the level ended early)."""


class Died(Exception):
    """The player was killed (only with --fight)."""


class Loop(Exception):
    """--fight: the bot keeps dying in one place; skip to the next step."""


class TimeUp(Exception):
    """--fight: the game clock passed --max-time."""


# ------------------------------------------------------------------ map ---

def read_map(path, name):
    with open(path, "rb") as f:
        data = f.read()
    n, off = struct.unpack("<ii", data[4:12])
    lumps = [struct.unpack("<ii8s", data[off + 16 * i: off + 16 * i + 16]) for i in range(n)]
    names = [nm.split(b"\0")[0].decode() for _, _, nm in lumps]
    if name not in names:
        return None
    i = names.index(name)
    return {names[j]: data[lumps[j][0]:lumps[j][0] + lumps[j][1]] for j in range(i + 1, min(i + 12, n))}


def find_map(wads, name):
    for wad in reversed(wads):
        m = read_map(wad, name)
        if m and "LINEDEFS" in m:
            return m
    return None


def seg_dist(p, a, b):
    (px, py), (ax, ay), (bx, by) = p, a, b
    dx, dy = bx - ax, by - ay
    l2 = dx * dx + dy * dy
    t = max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / l2)) if l2 else 0.0
    return math.hypot(px - ax - t * dx, py - ay - t * dy)


class Geometry:
    """The map's static layout from its lumps. Heights come from the live game."""

    def __init__(self, m):
        self.verts = list(struct.iter_unpack("<hh", m["VERTEXES"]))
        sides = list(struct.iter_unpack("<hh8s8s8sh", m["SIDEDEFS"]))
        self.sectors = list(struct.iter_unpack("<hh8s8shhh", m["SECTORS"]))
        self.lines = []   # (a, b, flags, special, tag, front sector, back sector or None)
        for v1, v2, flags, special, tag, front, back in struct.iter_unpack("<hhhhhhh", m["LINEDEFS"]):
            fs = sides[front][5]
            bs = sides[back][5] if back >= 0 else None
            self.lines.append((self.verts[v1], self.verts[v2], flags, special, tag, fs, bs))
        self.things = list(struct.iter_unpack("<hhhhh", m["THINGS"]))
        self.sector_lines = [[] for _ in self.sectors]
        for i, (a, b, _, _, _, fs, bs) in enumerate(self.lines):
            self.sector_lines[fs].append(i)
            if bs is not None and bs != fs:
                self.sector_lines[bs].append(i)
        # Lifts: sectors a lift special (vanilla, Boom or Boom generalized) is tagged to.
        lift_tags = {tag for _, _, _, sp, tag, _, _ in self.lines
                     if tag and (spec := BOOM_SPECIALS.get(sp)) and spec.kind == "lift"}
        self.doors = {bs for _, _, _, sp, _, _, bs in self.lines if sp in USE_DOORS and bs is not None}
        self.lifts = {i for i, s in enumerate(self.sectors) if s[6] in lift_tags}
        self.damaging = {i for i, s in enumerate(self.sectors) if s[5] in DAMAGING}
        xs = [x for x, _ in self.verts]
        ys = [y for _, y in self.verts]
        self.x0, self.y0 = min(xs) // GRID * GRID, min(ys) // GRID * GRID
        self.nx, self.ny = (max(xs) - self.x0) // GRID + 1, (max(ys) - self.y0) // GRID + 1
        self.cell_sector = self.raster(GRID)

    def sector_at(self, p):
        """Sector index containing p (even-odd over each sector's lines), or None."""
        x, y = p
        for s, idx in enumerate(self.sector_lines):
            inside = False
            for i in idx:
                (x1, y1), (x2, y2) = self.lines[i][:2]
                if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1):
                    inside = not inside
            if inside:
                return s
        return None

    def raster(self, step):
        """Sector index at the centre of each step-sized cell from the map's
        corner (None outside the map), by scanlines."""
        nx, ny = self.nx * GRID // step, self.ny * GRID // step
        grid = [[None] * nx for _ in range(ny)]
        for j in range(ny):
            y = self.y0 + j * step + step / 2 + 1 / 1024
            hits = []
            for (x1, y1), (x2, y2), _, _, _, fs, bs in self.lines:
                if (y1 > y) != (y2 > y):
                    x = x1 + (y - y1) * (x2 - x1) / (y2 - y1)
                    # The sector on the +x side: the front (right) side if the line runs upward.
                    hits.append((x, fs if y2 > y1 else bs))
            # Lines can cross the scanline at the same x (a duplicated line, or two
            # meeting at a vertex); the last hit decides the cells after it, so a
            # sector sorts after the void it ties with.
            hits.sort(key=lambda h: (h[0], h[1] is not None))
            row = grid[j]
            k = 0
            for i in range(nx):
                x = self.x0 + i * step + step / 2
                while k < len(hits) and hits[k][0] <= x:
                    k += 1
                row[i] = hits[k - 1][1] if k else None
        return grid

    def neighbours(self, s):
        return {o for i in self.sector_lines[s] for o in self.lines[i][5:7] if o is not None and o != s}

    def line_near(self, p, within=8):
        best, bd = None, within
        for i, (a, b, *_rest) in enumerate(self.lines):
            d = seg_dist(p, a, b)
            if d <= bd:
                best, bd = i, d
        return best


# -------------------------------------------------------------- routing ---

def box_hits(a, b, cx, cy, r):
    """The segment a-b passes through the square of half-size r centred on cx, cy."""
    (x1, y1), (x2, y2) = a, b
    t0, t1 = 0.0, 1.0
    dx, dy = x2 - x1, y2 - y1
    for p, q in ((-dx, x1 - (cx - r)), (dx, (cx + r) - x1), (-dy, y1 - (cy - r)), (dy, (cy + r) - y1)):
        if p == 0:
            if q < 0:
                return False
        else:
            t = q / p
            if p < 0:
                t0 = max(t0, t)
            else:
                t1 = min(t1, t)
            if t0 > t1:
                return False
    return True


def segs_cross(p, q, a, b):
    """Segment p-q crosses (or touches) segment a-b."""
    rx, ry, sx, sy = q[0] - p[0], q[1] - p[1], b[0] - a[0], b[1] - a[1]
    d = rx * sy - ry * sx
    if d == 0:
        return False
    t = ((a[0] - p[0]) * sy - (a[1] - p[1]) * sx) / d
    u = ((a[0] - p[0]) * ry - (a[1] - p[1]) * rx) / d
    return 0 <= t <= 1 and 0 <= u <= 1


class Planner:
    """Grid A* for the player's 32-unit box over the live map. Like Doom, a
    cell's floor is the highest floor anywhere under the box there and its
    ceiling the lowest ceiling; the player can step up 24, drop any height
    (but not through an opening lower than 56 over the floor it's on), and
    needs 56 of headroom; the box may touch a wall. A cell the box only fits
    in off its centre (a gap just 32 wide) is stood in there, but there's no
    step between two such cells with a wall between them (walkways either
    side of a railing); so is a cell whose centre a solid thing blocks but
    whose box fits beside it off the centre (between barrels 64 apart), and
    there's no step to or from such a cell that runs the box into a solid
    thing on the way. A rise of more than 24 between two cells is still a
    step when the floors between are stairs narrower than a cell, each step
    low enough (climbs()). Lifts count as passable whatever their height."""

    def __init__(self, geo):
        self.g = g = geo
        self._levels = (None, None, {})
        self._fine = g.raster(GRID // 2)
        self.under = []   # per cell: the sectors under the player's box there
        self.wall = []    # per cell: a wall (one-sided or blocking line) cuts the box
        self.shift = {}   # cell -> (dx, dy): where in it the box fits, if not at its centre
        self.tshift = {}  # the same for cells a solid thing blocks the centre of, as of the last levels()
        walls = [(a, b) for a, b, flags, _sp, _t, _fs, bs in g.lines if bs is None or flags & 1]
        self._bucket = {}  # 128-unit square -> walls near it, for the box-off-centre checks
        for a, b in walls:
            for bj in range(int((min(a[1], b[1]) - 32 - g.y0) // 128), int((max(a[1], b[1]) + 32 - g.y0) // 128) + 1):
                for bi in range(int((min(a[0], b[0]) - 32 - g.x0) // 128),
                                int((max(a[0], b[0]) + 32 - g.x0) // 128) + 1):
                    self._bucket.setdefault((bi, bj), []).append((a, b))
        self._edges = {}   # 128-unit square -> two-sided lines near it, for climbs()
        for a, b, _f, _sp, _t, fs, bs in g.lines:
            if bs is None or bs == fs:
                continue
            for bj in range(int((min(a[1], b[1]) - 32 - g.y0) // 128), int((max(a[1], b[1]) + 32 - g.y0) // 128) + 1):
                for bi in range(int((min(a[0], b[0]) - 32 - g.x0) // 128),
                                int((max(a[0], b[0]) + 32 - g.x0) // 128) + 1):
                    self._edges.setdefault((bi, bj), []).append((a, b, fs, bs))
        self._climbs = {}  # (cell, neighbour, floor, floor) -> climbs()
        self._h = ()
        self._clear = {}   # (cell, offset) -> no wall cuts the box there
        self._steps = {}   # (spot, spot) -> the step between them is blocked (blocked()), for the things now
        self._things = ()
        r = RADIUS - 1   # a box edge touching a wall is fine, as in Doom

        def hits(offsets, cells):
            """{(cell, offset)} where a wall cuts the box at cell centre + offset."""
            out = set()
            for a, b in walls:
                i0 = max(0, int((min(a[0], b[0]) - RADIUS - SHIFT - g.x0) // GRID))
                i1 = min(g.nx - 1, int((max(a[0], b[0]) + RADIUS + SHIFT - g.x0) // GRID))
                j0 = max(0, int((min(a[1], b[1]) - RADIUS - SHIFT - g.y0) // GRID))
                j1 = min(g.ny - 1, int((max(a[1], b[1]) + RADIUS + SHIFT - g.y0) // GRID))
                for jj in range(j0, j1 + 1):
                    for ii in range(i0, i1 + 1):
                        if cells is not None and (ii, jj) not in cells:
                            continue
                        cx, cy = g.x0 + ii * GRID + GRID / 2, g.y0 + jj * GRID + GRID / 2
                        for o in offsets:
                            if box_hits(a, b, cx + o[0], cy + o[1], r):
                                out.add(((ii, jj), o))
            return out
        walled = {c for c, _o in hits([(0, 0)], None)}
        # A gap just the box's width (bars 32 apart) never has a cell centred
        # in it: a walled cell whose box fits a little off its centre, toward
        # a neighbour that is walled too (so not just the edge of a room), is
        # a cell the player can stand in, there.
        offsets = [(dx, dy) for dx in (-SHIFT, 0, SHIFT) for dy in (-SHIFT, 0, SHIFT) if dx or dy]
        cut = hits(offsets, walled)
        for c in walled:
            o = next((o for o in offsets if (c, o) not in cut
                      and (c[0] + (o[0] > 0) - (o[0] < 0), c[1] + (o[1] > 0) - (o[1] < 0)) in walled), None)
            if o:
                self.shift[c] = o
        # Two cells stood in off their centres can face each other across a
        # wall (a railing between two walkways 32 apart): no step between them.
        self.cut = set()   # (cell, neighbour) pairs a wall lies between
        for c in self.shift:
            pc = self.centre(c)
            near = self._bucket.get((int((pc[0] - g.x0) // 128), int((pc[1] - g.y0) // 128)), ())
            for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)):
                n = (c[0] + di, c[1] + dj)
                if any(segs_cross(pc, self.centre(n), a, b) for a, b in near):
                    self.cut |= {(c, n), (n, c)}
        # The box stands on the highest floor and under the lowest ceiling of
        # every sector it overlaps, as in Doom, not only those its 8-unit
        # samples fall in: a lip under its edge holds it up all the same (a
        # 48-wide doorway between two 32-high lips). Lifts keep to the samples
        # (where it rides one).
        touch = {}
        for a, b, _f, _sp, _t, fs, bs in g.lines:
            if bs is None or bs == fs:
                continue
            i0 = max(0, int((min(a[0], b[0]) - RADIUS - SHIFT - g.x0) // GRID))
            i1 = min(g.nx - 1, int((max(a[0], b[0]) + RADIUS + SHIFT - g.x0) // GRID))
            j0 = max(0, int((min(a[1], b[1]) - RADIUS - SHIFT - g.y0) // GRID))
            j1 = min(g.ny - 1, int((max(a[1], b[1]) + RADIUS + SHIFT - g.y0) // GRID))
            secs = {fs, bs} - g.lifts
            for jj in range(j0, j1 + 1):
                for ii in range(i0, i1 + 1):
                    cx, cy = self.centre((ii, jj))
                    if box_hits(a, b, cx, cy, RADIUS - 1):
                        touch.setdefault((ii, jj), set()).update(secs)
        for j in range(g.ny):
            urow, wrow = [], []
            for i in range(g.nx):
                dx, dy = self.shift.get((i, j), (0, 0))
                ss = self._under(i, j, (dx > 0) - (dx < 0), (dy > 0) - (dy < 0))
                urow.append(ss | touch[(i, j)] if ss is not None and (i, j) in touch else ss)
                wrow.append((i, j) in walled and (i, j) not in self.shift)
            self.under.append(urow)
            self.wall.append(wrow)

    def _box_sectors(self, cx, cy):
        """The sectors (not lifts) of the two-sided lines the box at cx, cy overlaps."""
        g = self.g
        return {s for a, b, fs, bs in self._edges.get((int((cx - g.x0) // 128), int((cy - g.y0) // 128)), ())
                if box_hits(a, b, cx, cy, RADIUS - 1) for s in (fs, bs)} - g.lifts

    def _under(self, i, j, si, sj):
        """The sectors under the box in cell (i, j), shifted half a cell by si, sj
        (None if any of it is off the map): the 8-unit cells whose centres are
        inside the 32-unit box."""
        fine = self._fine
        ss = {fine[jj][ii] for jj in range(2 * j - 1 + sj, 2 * j + 3 + sj)
              for ii in range(2 * i - 1 + si, 2 * i + 3 + si)
              if 0 <= jj < len(fine) and 0 <= ii < len(fine[0])}
        return frozenset(s for s in ss if s is not None) if None not in ss else None

    def _box_clear(self, c, o):
        """No wall cuts the box in cell c moved by offset o."""
        k = (c, o)
        if k not in self._clear:
            g = self.g
            cx, cy = g.x0 + c[0] * GRID + GRID / 2 + o[0], g.y0 + c[1] * GRID + GRID / 2 + o[1]
            walls = self._bucket.get((int((cx - g.x0) // 128), int((cy - g.y0) // 128)), ())
            self._clear[k] = not any(box_hits(a, b, cx, cy, RADIUS - 1) for a, b in walls)
        return self._clear[k]

    def cell(self, p):
        return (int((p[0] - self.g.x0) // GRID), int((p[1] - self.g.y0) // GRID))

    def centre(self, c):
        """Where the player stands in cell c: its centre, or where its box fits."""
        dx, dy = self.shift.get(c) or self.tshift.get(c, (0, 0))
        return (self.g.x0 + c[0] * GRID + GRID / 2 + dx, self.g.y0 + c[1] * GRID + GRID / 2 + dy)

    def levels(self, h, things, static=frozenset()):
        """Per cell: (floor, ceiling, on a lift) for the box there, or None if the
        player can't stand there at all. Reused until a height or a thing moves.
        Lifts in `static` count as the floors they are now (lifts it can't ride).
        Sets tshift: where in a cell next to a solid thing the box fits."""
        if tuple(things) != tuple(self._things):
            self._steps = {}
        self._things, self._h = things, h
        key = (tuple(h), tuple(things), static)
        if self._levels[0] == key:
            self.tshift = self._levels[2]
            return self._levels[1]
        out, self.tshift = self._levels_for(h, things, static)
        self._levels = (key, out, self.tshift)
        return out

    def _level(self, ss, h, static):
        f = max(h[s][0] for s in ss)
        c = min(h[s][1] for s in ss)
        lift = any(s in self.g.lifts and s not in static for s in ss)
        return None if c - f < HEIGHT_P and not lift else (f, c, lift)

    def _levels_for(self, h, things, static=frozenset()):
        g = self.g
        out = []
        for j in range(g.ny):
            row = []
            for i in range(g.nx):
                ss = self.under[j][i]
                row.append(None if ss is None or self.wall[j][i] else self._level(ss, h, static))
            out.append(row)
        near = {}   # cell -> the things that could block its box, off its centre too
        for x, y, tr in things:   # Doom blocks things as squares
            reach = tr + RADIUS + SHIFT
            for j in range(max(0, int((y - reach - g.y0) // GRID)), min(g.ny, int((y + reach - g.y0) // GRID) + 1)):
                for i in range(max(0, int((x - reach - g.x0) // GRID)), min(g.nx, int((x + reach - g.x0) // GRID) + 1)):
                    near.setdefault((i, j), []).append((x, y, tr + RADIUS))
        tshift = {}
        offsets = [(SHIFT, 0), (-SHIFT, 0), (0, SHIFT), (0, -SHIFT)] + [
            (dx, dy) for dx in (-SHIFT, SHIFT) for dy in (-SHIFT, SHIFT)]
        for (i, j), ts in near.items():
            cx, cy = self.g.x0 + i * GRID + GRID / 2, self.g.y0 + j * GRID + GRID / 2
            dx, dy = self.shift.get((i, j), (0, 0))
            if not any(abs(cx + dx - x) < r and abs(cy + dy - y) < r for x, y, r in ts):
                continue
            was, out[j][i] = out[j][i], None
            if was is None or (i, j) in self.shift:
                continue
            for o in offsets:
                if any(abs(cx + o[0] - x) < r and abs(cy + o[1] - y) < r for x, y, r in ts) \
                        or not self._box_clear((i, j), o):
                    continue
                ss = self._under(i, j, (o[0] > 0) - (o[0] < 0), (o[1] > 0) - (o[1] < 0))
                if ss is not None:
                    ss = ss | self._box_sectors(cx + o[0], cy + o[1])
                lvl = ss and self._level(ss, h, static)
                if lvl:
                    out[j][i], tshift[(i, j)] = lvl, o
                    break
        return out, tshift

    def blocked(self, c, n):
        """A step from cell c to its neighbour n can't be walked, though both
        can be stood in: one of them is stood in off its centre, and between
        the two spots the box runs into a solid thing (spots either side of a
        barrel, or past one squeezed against a wall). Walls a box grazes on
        the way the player slides along, as in Doom."""
        if not self._things or (c not in self.shift and c not in self.tshift
                                and n not in self.shift and n not in self.tshift):
            return False
        p, q = self.centre(c), self.centre(n)
        k = (p, q)
        if k not in self._steps:
            mids = [(p[0] + (q[0] - p[0]) * t / 4, p[1] + (q[1] - p[1]) * t / 4) for t in range(1, 4)]
            self._steps[k] = any(abs(x - tx) < tr + RADIUS and abs(y - ty) < tr + RADIUS
                                 for x, y in mids for tx, ty, tr in self._things)
        return self._steps[k]

    def can_step(self, c, n, lv):
        """The player can move from cell c to its neighbour n (levels lv)."""
        a, b = lv[c[1]][c[0]], lv[n[1]][n[0]]
        return self.step_ok(a, b) or (a is not None and b is not None and self.climbs(c, n, a, b))

    def climbs(self, c, n, a, b):
        """Up from cell c at level a to its neighbour n at level b, more than a
        step higher, can still be walked when the floors between are stairs
        narrower than a cell (a steep run of 4-unit steps): Doom checks each
        small move, not the cell. Moves the box across a unit at a time and
        looks for a rise of more than a step, the box's floor being the highest
        either side of any line it overlaps; a railing between them stops it."""
        if b[0] - a[0] <= STEP or min(a[1], b[1]) - b[0] < HEIGHT_P:
            return False
        k = (c, n, a[0], b[0])
        if k not in self._climbs:
            g, h = self.g, self._h
            p, q = self.centre(c), self.centre(n)
            steps = max(1, int(math.dist(p, q)))
            prev, ok = a[0], not any(segs_cross(p, q, la, lb) for la, lb in self._bucket.get(
                (int((p[0] - g.x0) // 128), int((p[1] - g.y0) // 128)), ()))
            for t in range(steps + 1 if ok else 0):
                x, y = p[0] + (q[0] - p[0]) * t / steps, p[1] + (q[1] - p[1]) * t / steps
                near = self._edges.get((int((x - g.x0) // 128), int((y - g.y0) // 128)), ())
                fl = [max(h[fs][0], h[bs][0]) for la, lb, fs, bs in near if box_hits(la, lb, x, y, RADIUS - 1)]
                if not fl:
                    s = self._fine[int((y - g.y0) // (GRID // 2))][int((x - g.x0) // (GRID // 2))]
                    fl = [h[s][0]] if s is not None else []
                f = max(fl, default=prev)
                if f - prev > STEP:
                    ok = False
                    break
                prev = f
            self._climbs[k] = ok
        return self._climbs[k]

    @staticmethod
    def step_ok(a, b):
        """The player can move from a cell at level a to one at level b: up a
        step at most, and (as in Doom) b's ceiling high enough over the floor
        it's standing on, so it can't drop through a low opening."""
        if a is None or b is None:
            return False
        if a[2] or b[2]:
            return True
        return b[0] - a[0] <= STEP and min(a[1], b[1]) - max(a[0], b[0]) >= HEIGHT_P

    def free_near(self, c, lv, reach=3):
        best = None
        for dj in range(-reach, reach + 1):
            for di in range(-reach, reach + 1):
                i, j = c[0] + di, c[1] + dj
                if 0 <= i < self.g.nx and 0 <= j < self.g.ny and lv[j][i] is not None:
                    d = di * di + dj * dj
                    if best is None or d < best[0]:
                        best = (d, (i, j))
        return best and best[1]

    def route(self, start, goal, h, things=()):
        """Waypoints from start to goal, or None if there's no way. things:
        [(x, y, radius)] of solid things in the way."""
        g = self.g
        lv = self.levels(h, things)
        s, t = self.free_near(self.cell(start), lv), self.free_near(self.cell(goal), lv)
        if s is None or t is None:
            return None
        dmg = lambda c: g.cell_sector[c[1]][c[0]] in g.damaging  # noqa: E731
        dist, prev, todo = {s: 0.0}, {}, [(0.0, 0.0, s)]
        while todo:
            _, d, c = heapq.heappop(todo)
            if c == t:
                break
            if d > dist[c]:
                continue
            for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)):
                n = (c[0] + di, c[1] + dj)
                if not (0 <= n[0] < g.nx and 0 <= n[1] < g.ny) or not self.can_step(c, n, lv) \
                        or (c, n) in self.cut or self.blocked(c, n):
                    continue
                if di and dj and not (self.can_step(c, (n[0], c[1]), lv) and self.can_step(c, (c[0], n[1]), lv)):
                    continue   # no cutting corners
                nd = d + math.hypot(di, dj) * (20 if dmg(n) else 1)
                if nd < dist.get(n, 1e18):
                    dist[n], prev[n] = nd, c
                    heapq.heappush(todo, (nd + math.hypot(t[0] - n[0], t[1] - n[1]), nd, n))
        if t not in dist:
            return None
        path = [t]
        while path[-1] != s:
            path.append(prev[path[-1]])
        path.reverse()
        pts = self.smooth(path, lv)
        if t == self.cell(goal):
            pts[-1] = goal
        return pts

    def smooth(self, path, lv):
        """Waypoints: the grid path with every corner a straight run can skip
        dropped, never shortcutting onto a damaging floor the path avoided."""
        out, i = [], 0
        while i < len(path) - 1:
            j = len(path) - 1
            while j > i + 1 and not self.straight(path[i], path[j], lv, path[i:j + 1]):
                j -= 1
            out.append(self.centre(path[j]))
            i = j
        return out or [self.centre(path[-1])]

    def straight(self, a, b, lv, along):
        """A straight run from cell a to b keeps to floor it can walk on, off
        damaging floor the path didn't take, and doesn't cut past a solid
        thing: a cell it fits beside one in only off its centre is a waypoint."""
        g = self.g
        dmg_ok = {g.cell_sector[c[1]][c[0]] for c in along} & g.damaging
        pa, pb = self.centre(a), self.centre(b)
        n = max(1, int(math.dist(pa, pb) / 4))
        prev, pc = lv[a[1]][a[0]], a
        for k in range(1, n + 1):
            c = self.cell((pa[0] + (pb[0] - pa[0]) * k / n, pa[1] + (pb[1] - pa[1]) * k / n))
            if c in self.tshift and c != a and c != b:
                return False
            if (pc, c) in self.cut:
                return False
            here = lv[c[1]][c[0]]
            if here is not prev and not self.can_step(pc, c, lv):
                return False
            s = g.cell_sector[c[1]][c[0]]
            if s in g.damaging and s not in dmg_ok:
                return False
            prev, pc = here, c
        return True


# ------------------------------------------------------------------ run ---

def parse(text):
    """Script text -> [(line number, command, args, source line)]."""
    steps = []
    for ln, raw in enumerate(text.splitlines(), 1):
        line = raw.split("#", 1)[0].strip()
        if not line:
            continue
        cmd, *args = line.split()
        steps.append((ln, cmd, args, line))
        check_step(ln, cmd, args, raw)
    return steps


def section_titles(text):
    """{step line: title}: each step's section is the first line of the comment
    block that last came before it."""
    titles, title, prev_comment = {}, "start", False
    for ln, raw in enumerate(text.splitlines(), 1):
        line = raw.strip()
        if line.startswith("#"):
            if not prev_comment and titles:   # the comment block at the top describes the whole script
                title = line.lstrip("# ").rstrip(":.") or title
            prev_comment = True
        else:
            prev_comment = False
            if line:
                titles[ln] = title
    return titles


def clock(tics):
    """Game time as m:ss, which is also the time into a --video of the run."""
    secs = int(tics // 35)
    return f"{secs // 60}:{secs % 60:02d}"


def new_game(vzd):
    """A DoomGame whose engine dies with the Python process that started it.
    ViZDoom's engine is a process of its own, stopped only by close(): if
    Python dies first (a timeout, a kill), the engine is left waiting forever,
    and it ignores SIGTERM while it waits. On Linux it's started through
    `setpriv --pdeathsig KILL`, so the kernel kills it when its parent dies."""
    g = vzd.DoomGame()
    if shutil.which("setpriv"):
        engine = os.path.join(os.path.dirname(vzd.__file__), "vizdoom")
        wrapper = os.path.join(CACHE, f"vizdoom-{hashlib.sha1(engine.encode()).hexdigest()[:10]}.sh")
        if not os.path.exists(wrapper):
            os.makedirs(CACHE, exist_ok=True)
            fd, tmp = tempfile.mkstemp(dir=CACHE)
            with os.fdopen(fd, "w") as f:
                f.write(f'#!/bin/sh\nexec setpriv --pdeathsig KILL -- "{engine}" "$@"\n')
            os.chmod(tmp, 0o755)
            os.replace(tmp, wrapper)   # atomic: many runs start at once
        g.set_vizdoom_path(wrapper)
    return g


def short_demo_path():
    """A demo path short enough to record to. ViZDoom hangs, with no error,
    when asked to record to a path much over 100 characters (long WAD file
    names make long recording names), so a run records here and the demo is
    moved into place after (move_demo)."""
    return os.path.join(tempfile.mkdtemp(prefix="pt-"), "demo.lmp")


def move_demo(part, final):
    """Move a demo recorded at short_demo_path() to `final`."""
    shutil.move(part, final)
    os.rmdir(os.path.dirname(part))


def short_copy(demo):
    """A copy of a demo at a short path, to play back (see short_demo_path)."""
    part = short_demo_path()
    shutil.copyfile(demo, part)
    return part


def recording_path(args):
    """Where the last --fight run of these WADs, map, skill and seed is kept.
    The WADs' full paths are hashed in, so two WADs that share a file name
    don't overwrite each other's recordings."""
    where = hashlib.sha256("\0".join(os.path.abspath(w) for w in args.wad).encode()).hexdigest()[:8]
    return os.path.join(RECORDINGS, f"{os.path.basename(args.wad[-1])}-{where}-{args.map.upper()}"
                                    f"-skill{args.skill}-seed{args.seed}{'-explore' if args.explore else ''}.lmp")


def check_step(ln, cmd, args, raw):
    def need(lo, hi=None):
        hi = lo if hi is None else hi
        if not lo <= len(args) <= hi:
            raise ScriptError(f"line {ln}: `{cmd}` takes {lo}" + (f"-{hi}" if hi != lo else "") + f" arguments: {raw.strip()}")

    def nums(*idx):
        for i in idx:
            try:
                float(args[i])
            except ValueError:
                raise ScriptError(f"line {ln}: expected a number, got {args[i]!r}")

    if cmd == "walk":
        if len(args) < 2 or len(args) % 2:
            raise ScriptError(f"line {ln}: `walk` takes X Y pairs: {raw.strip()}")
        nums(*range(len(args)))
    elif cmd in ("open", "use", "exit", "shoot"):
        need(2), nums(0, 1)
    elif cmd == "teleport":
        need(2, 3), nums(*range(len(args)))
    elif cmd in ("give", "checkpoint"):
        need(1)
        if cmd == "checkpoint" and not re.fullmatch(r"[\w.-]+", args[0]):
            raise ScriptError(f"line {ln}: checkpoint name must be letters, digits, _ . -")
    elif cmd == "killall":
        need(0)
    elif cmd == "look":
        need(1, 2), nums(*range(len(args)))
    elif cmd == "wait":
        need(1), nums(0)
    elif cmd == "shot":
        need(1)
        if not re.fullmatch(r"[\w.-]+", args[0]):
            raise ScriptError(f"line {ln}: shot name must be letters, digits, _ . -")
    elif cmd == "expect":
        what, rest = (args[0], args[1:]) if args else (None, [])
        if what in ("floor", "ceil"):
            if len(rest) != 4 or rest[2] not in OPS:
                raise ScriptError(f"line {ln}: expect {what} X Y OP N")
        elif what == "has":
            if len(rest) != 1:
                raise ScriptError(f"line {ln}: expect has ITEM")
        elif what == "pos":
            if len(rest) not in (2, 3):
                raise ScriptError(f"line {ln}: expect pos X Y [TOL]")
        elif what in COUNTERS:
            if len(rest) != 2 or rest[0] not in OPS:
                raise ScriptError(f"line {ln}: expect {what} OP N")
        else:
            raise ScriptError(f"line {ln}: unknown expect subject {what!r}")
    else:
        raise ScriptError(f"line {ln}: unknown step {cmd!r}")


def write_png(path, rgb):
    h, w = rgb.shape[:2]
    raw = b"".join(b"\0" + rgb[y].tobytes() for y in range(h))

    def chunk(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
    with open(path, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
                + chunk(b"IDAT", zlib.compress(raw, 3)) + chunk(b"IEND", b""))


class Run:
    def __init__(self, args, vzd, geo):
        self.args, self.vzd, self.geo = args, vzd, geo
        self.plan = Planner(geo)
        self.checks = self.fails = 0
        self.had = set()      # item classes picked up or given
        self.seen = {}        # object id -> class name, for pickups that vanish
        self._state = None
        self.shots = args.shots or os.path.join("/tmp", "playtest-shots", args.map.upper())
        os.makedirs(self.shots, exist_ok=True)
        g = self.game = new_game(vzd)
        g.set_doom_game_path(args.iwad)
        os.makedirs(CACHE, exist_ok=True)
        live = getattr(args, "play", False) and not args.recording   # a person plays (--play)
        # Not the working directory. A person's controls (play.py: always run,
        # WASD) get a config of their own: cl_run flips the bots' run button.
        g.set_doom_config_path(os.path.join(CACHE, "vizdoom-play.ini" if live else "vizdoom.ini"))
        g.set_doom_scenario_path(args.wad[0])
        if args.wad[1:]:
            g.add_game_args("-file " + " ".join(args.wad[1:]))
        g.set_doom_map(args.map.upper())
        g.set_doom_skill(args.skill)
        g.set_seed(args.seed)   # the same seed plays out the same way
        replaying = getattr(args, "replaying", None)   # a --play recording, played back for its report
        g.set_window_visible(args.watch or live)
        g.set_mode(vzd.Mode.ASYNC_SPECTATOR if live else vzd.Mode.PLAYER)
        g.set_screen_resolution(vzd.ScreenResolution.RES_1280X960 if live else vzd.ScreenResolution.RES_640X480)
        g.set_screen_format(vzd.ScreenFormat.RGB24)
        g.set_render_hud(True)
        g.set_sectors_info_enabled(True)
        g.set_objects_info_enabled(True)
        g.set_labels_buffer_enabled(bool(args.fight or args.explore or replaying))   # monsters and keys on screen
        g.set_sound_enabled(args.watch or live)
        B = vzd.Button
        self.buttons = ["MOVE_FORWARD_BACKWARD_DELTA", "MOVE_LEFT_RIGHT_DELTA", "TURN_LEFT_RIGHT_DELTA",
                        "LOOK_UP_DOWN_DELTA", "USE", "ATTACK", "SPEED", *(f"SELECT_WEAPON{n}" for n in range(1, 8))]
        if live:   # a person's input only gets through on the buttons made available
            self.buttons = ["MOVE_FORWARD", "MOVE_BACKWARD", "MOVE_LEFT", "MOVE_RIGHT", "TURN_LEFT", "TURN_RIGHT",
                            "STRAFE", "SPEED", "USE", "ATTACK", "SELECT_NEXT_WEAPON", "SELECT_PREV_WEAPON",
                            *(f"SELECT_WEAPON{n}" for n in range(1, 8)),
                            "TURN_LEFT_RIGHT_DELTA", "LOOK_UP_DOWN_DELTA", "MOVE_FORWARD_BACKWARD_DELTA"]
        if live or replaying:
            self.buttons += ["RELOAD", "ZOOM"]   # --play's "I'm lost" (L) and "stop" (K) keys
        g.set_available_buttons([getattr(B, b) for b in self.buttons])
        V = vzd.GameVariable
        self.vars = ["POSITION_X", "POSITION_Y", "POSITION_Z", "ANGLE", "PITCH", "VELOCITY_X", "VELOCITY_Y",
                     "ARMOR", "HEALTH", "DAMAGE_TAKEN", "SELECTED_WEAPON", *COUNTERS.values(), *AMMO.values(),
                     *(f"WEAPON{n}" for n in range(1, 8))]
        g.set_available_game_variables([getattr(V, v) for v in self.vars])
        g.add_game_args("+sv_cheats 1 " + VANILLA_ARGS)
        if (live or replaying) and not args.monsters:
            g.add_game_args("-nomonsters")
        g.init()
        if replaying:
            g.replay_episode(short_copy(replaying))   # long paths hang ViZDoom
        self.recording = None
        if args.fight or args.explore:
            os.makedirs(RECORDINGS, exist_ok=True)
            self.recording = recording_path(args)
            # Record to a short path of this run's own, moved into place at the
            # end, so runs at the same time never write the same file.
            self.recording_part = short_demo_path()
            g.new_episode(self.recording_part)   # record the run, for --replay
        self.ignore = {}      # monster id -> tic until which the bot stops trying to hit it
        self.skip = set()     # pickups the bot couldn't get to
        self.deaths = []      # (section, x, y, tic, label) where the player would have died
        self.skipped = []     # (section, step line, x, y, tic, why): stuck or looping steps --fight skipped
        self.loop_from = 0    # deaths before this index are already part of a reported loop
        self.trail = []       # (tic, x, y) of the last 2 s, for the stuck label
        self.saw_monster = -1   # tic a monster was last on screen
        self.spent = {k: 0.0 for k in AMMO}   # ammo fired so far
        self._vars = []
        self.hurt_at = -1     # tic the player last took damage
        self.tics = 0
        self.stats = []       # per script section: [title, tics, kills, damage, health, ammo used, died]
        self.section = None

    # -- the game ------------------------------------------------------------
    def tic(self, fwd=0.0, side=0.0, turn=0.0, look=0.0, use=0, attack=0, n=1, weapon=0):
        g = self.game
        if g.is_episode_finished():
            raise Abort("the level ended before the script finished")
        action = [fwd, side, turn, look, use, attack, 1] + [int(weapon == k) for k in range(1, 8)]
        for _ in range(n if self.args.watch else 1):
            t0 = time.time()
            g.make_action(action, 1 if self.args.watch else n)
            if self.args.watch:
                time.sleep(max(0.0, 1 / 35 - (time.time() - t0)))   # real time, to watch
            if g.is_episode_finished():
                break
        self.tics += n
        self._state = None
        if g.is_player_dead():
            raise Died()
        if not g.is_episode_finished():
            prev = self._vars
            self._vars = list(self.state().game_variables)
            if prev:   # ammo fired: every drop counts, pickups don't cancel it out
                for kind, v in AMMO.items():
                    i = self.vars.index(v)
                    self.spent[kind] += max(0.0, prev[i] - self._vars[i])
            if self.args.fight:
                self.fight_bookkeeping()
        if not g.is_episode_finished():
            self.watch()

    def fight_bookkeeping(self):
        """--fight, after each tic: count and label a death (buddha mode stopped
        it; the bot is healed so one run covers the whole map), and stop at a
        death loop or the time cap."""
        x, y = self.pos()
        self.trail = [p for p in self.trail if p[0] > self.tics - STUCK_TICS] + [(self.tics, x, y)]
        if any(lb.object_name in MONSTERS for lb in self.state().labels):
            self.saw_monster = self.tics
        if self.var("HEALTH") <= 1:
            label = self.death_label(x, y)
            self.deaths.append((self.section[0] if self.section else "start", x, y, self.tics, label))
            self.say(f"  DEATH {len(self.deaths)} ({label}) at {x:.0f},{y:.0f} ({clock(self.tics)}); "
                     "healed to carry on")
            self.game.send_game_command("give health")
            self._state = None
            recent = self.deaths[max(self.loop_from, len(self.deaths) - LOOP_DEATHS):]
            if len(recent) == LOOP_DEATHS and recent[-1][3] - recent[0][3] <= LOOP_TICS and all(
                    math.hypot(d[1] - x, d[2] - y) <= LOOP_RADIUS for d in recent):
                self.loop_from = len(self.deaths)
                span = (recent[-1][3] - recent[0][3]) / 35
                raise Loop(f"{LOOP_DEATHS} deaths within {LOOP_RADIUS} units in {span:.0f} s")
        if self.tics > self.args.max_time * 60 * 35:
            raise TimeUp(f"the game clock passed --max-time {self.args.max_time:g} min")

    def death_label(self, x, y):
        """Why the bot probably died: hazard (on a damaging floor), starved (no
        ammo for any weapon but the pistol), unseen (no monster on screen in the
        last second), stuck (moved under 32 units in 2 s), else combat."""
        s = self.geo.sector_at((x, y))
        if s is not None and s in self.geo.damaging:
            return "hazard"
        v = self.var
        if not any(v(f"WEAPON{w}") > 0 and v(AMMO[a]) > 0
                   for w, a in ((3, "shells"), (4, "bullets"), (5, "rockets"), (6, "cells"), (7, "cells"))):
            return "starved"
        if self.tics - self.saw_monster > 35:
            return "unseen"
        if len(self.trail) > STUCK_TICS - 5 and max(math.hypot(px - x, py - y) for _, px, py in self.trail) < 32:
            return "stuck"
        return "combat"

    def state(self):
        """The game state after the last tic (fetched once: it copies the screen)."""
        if self._state is None:
            self._state = self.game.get_state()
            if self._state is None:
                raise Abort("the level ended before the script finished")
        return self._state

    def var(self, name):
        try:
            v = self.state().game_variables
        except Abort:
            v = self._vars   # the episode ended (the player died): the last values seen
        return float(v[self.vars.index(name)])

    def pos(self):
        v = self.state().game_variables
        return float(v[0]), float(v[1])

    def heights(self):
        h = [(float(s.floor_height), float(s.ceiling_height)) for s in self.state().sectors]
        # ViZDoom reports a map's first 2048 sectors only (deathinc has 3115):
        # the rest are taken as they were when the map started.
        return h + [(float(f), float(c)) for f, c, *_ in self.geo.sectors[len(h):]]

    def watch(self):
        objs = {o.id: o.name for o in self.state().objects}
        for oid, name in self.seen.items():
            if oid not in objs:
                self.had.add(name)
        self.seen.update(objs)
        self.seen = {k: v for k, v in self.seen.items() if k in objs}

    def say(self, s):
        print(s, flush=True)

    def check(self, ok, ln, what):
        self.checks += 1
        if not ok:
            self.fails += 1
        self.say(f"{'PASS' if ok else 'FAIL'} {ln}: {what}")

    # -- fighting (--fight) -----------------------------------------------------
    def targets(self):
        """Living monsters on screen that are worth shooting, nearest first."""
        x, y = self.pos()
        seen = {}
        for lb in self.state().labels:
            if lb.object_name in MONSTERS and self.ignore.get(lb.object_id, -1) < self.tics:
                d = math.hypot(lb.object_position_x - x, lb.object_position_y - y)
                if d < SIGHT:
                    seen[lb.object_id] = (d, lb)
        return [lb for _, lb in sorted(seen.values(), key=lambda v: v[0])]

    def weapon_for(self, name, d):
        """Weapon slot to fight `name` at distance d with, from what the player has."""
        have = lambda slot, ammo: self.var(f"WEAPON{slot}") > 0 and self.var(AMMO[ammo]) > 0  # noqa: E731
        order = []
        if name in HEAVY and d > 192:
            order += [(6, "cells"), (5, "rockets")]
        if d < 384:
            order += [(3, "shells")]
        order += [(4, "bullets"), (3, "shells"), (6, "cells"), (2, "bullets")]
        if d > 192:
            order += [(5, "rockets")]
        if d > BULLET_RANGE:   # bullets miss at range: don't spend them there
            if name not in HEAVY:
                return None    # nor cells or rockets on a far zombie or imp: close in first
            order = [o for o in order if o[1] != "bullets"]
        if d > SHELL_RANGE:
            order = [o for o in order if o[1] != "shells"]
        return next((slot for slot, ammo in order if have(slot, ammo)), None if d > BULLET_RANGE else 1)

    def fight(self):
        """Fight while a monster is on screen; if hit with none in sight, look for
        whoever did it. Returns True if it fought (the route needs replanning)."""
        if not self.args.fight:
            return False
        dmg = self.var("DAMAGE_TAKEN")
        on_hazard = self.geo.sector_at(self.pos()) in self.geo.damaging
        if dmg > getattr(self, "_dmg", 0) and not on_hazard:
            self.hurt_at = self.tics   # floor damage isn't a monster to look for
        self._dmg = dmg
        if on_hazard:
            return False   # as a player would: get off the nukage first, then fight
        fought, engaged, turned = False, None, 0
        while True:
            tg = self.targets()
            if not tg:
                if self.tics - self.hurt_at < 35 and turned < 24:
                    # Hit by something out of sight: turn to look for it.
                    self.tic(turn=15)
                    turned += 1
                    continue
                return fought
            fought = True
            t = tg[0]
            if engaged != t.object_id:
                engaged, since = t.object_id, 0
            since += 1
            if since > 175:   # 5 s without killing it: probably out of reach
                self.ignore[t.object_id] = self.tics + 350
                continue
            x, y = self.pos()
            d = math.hypot(t.object_position_x - x, t.object_position_y - y)
            want = math.degrees(math.atan2(t.object_position_y - y, t.object_position_x - x))
            err = (self.var("ANGLE") - want + 180) % 360 - 180
            slot = self.weapon_for(t.object_name, d)
            if slot is None:   # nothing worth firing from here: get on with the route
                self.ignore[t.object_id] = self.tics + 105
                continue
            switch = slot if int(self.var("SELECTED_WEAPON")) != slot else 0
            side, back = self.dodge(), 0
            if t.object_name in MELEE and d < 192 and self.safe(180):
                back = -100   # keep out of reach of biters
            self.tic(turn=max(-30, min(30, err)), attack=int(abs(err) < max(2.0, 40 / max(d, 1) * 10)),
                     side=side, fwd=back, weapon=switch)

    def safe(self, rel):
        """Moving 48 units toward `rel` degrees from the facing direction keeps the
        player on floor it can walk on, off damaging floor and off ledges."""
        ang = math.radians(self.var("ANGLE") + rel)
        x, y = self.pos()
        lv = self.plan.levels(self.heights(), ())
        a = self.plan.cell((x, y))
        g = self.geo
        for dist in (24, 48):
            b = self.plan.cell((x + math.cos(ang) * dist, y + math.sin(ang) * dist))
            if not (0 <= b[0] < g.nx and 0 <= b[1] < g.ny) or g.cell_sector[b[1]][b[0]] in g.damaging:
                return False
            here, there = lv[a[1]][a[0]], lv[b[1]][b[0]]
            if not self.plan.step_ok(here, there) or (here and there and here[0] - there[0] > 24):
                return False
        return True

    def dodge(self):
        """Strafe from side to side to dodge, onto safe floor only."""
        if self.tics % 30 == 0 or not hasattr(self, "_strafe"):
            self._strafe = 1 if (self.tics // 30) % 2 else -1
        if not self.safe(-90 * self._strafe):
            self._strafe = -self._strafe
            if not self.safe(-90 * self._strafe):
                return 0
        return 100 * self._strafe

    def idle(self, n):
        """Wait n tics, fighting anything that shows up."""
        for _ in range(n):
            if not self.fight():
                self.tic()

    def needs(self):
        """Pickups worth a detour now, with how far (path length) to go for each.
        Anything the player can still use is taken within FORAGE / 2, the
        normal player of the build's detour curve (D = 1024 there, a round
        trip); things it's low on, within FORAGE * 1.5."""
        v = self.var
        health, armor = v("HEALTH"), v("ARMOR")
        ammo = {k: v(AMMO[k]) for k in AMMO}
        useful = {"Backpack", "Megasphere"}
        useful |= {n for n, cap in (("Stimpack", 100), ("Medikit", 100), ("Berserk", 100), ("Soulsphere", 200))
                   if health < cap}
        useful |= {n for n, cap in (("GreenArmor", 100), ("BlueArmor", 200)) if armor < cap}
        for kind, items in AMMO_PICKUPS.items():
            if ammo[kind] < AMMO_MAX[kind]:
                useful |= items
        useful |= {n for n, slot in WEAPON_SLOTS.items() if v(f"WEAPON{slot}") == 0}
        low = set()
        if health < 60:
            low |= HEALTH_ITEMS
        if armor < 20:
            low |= ARMOR_ITEMS
        dmg = (ammo["bullets"] * 10 + ammo["shells"] * 70 * (v("WEAPON3") > 0)
               + ammo["rockets"] * 150 * (v("WEAPON5") > 0) + ammo["cells"] * 22 * (v("WEAPON6") > 0))
        if dmg < 1500:
            low |= AMMO_ITEMS
        want = {n: FORAGE / 2 for n in useful}
        want.update({n: FORAGE * 1.5 for n in low & useful})
        return want

    def forage(self, ln):
        """As a player would: go and get nearby health, armor or ammo the player
        can use (farther for what it's low on), if it's reachable without
        crossing doors or damaging floor."""
        for _ in range(6):
            want = self.needs()
            if not want:
                return
            x, y = self.pos()
            g = self.geo
            items = sorted(((math.hypot(o.position_x - x, o.position_y - y), o) for o in self.state().objects
                            if o.name in want and o.id not in self.skip
                            and math.hypot(o.position_x - x, o.position_y - y) < min(want[o.name], FORAGE)),
                           key=lambda t: t[0])   # equal distances mustn't compare the objects
            for d, o in items:
                at = (o.position_x, o.position_y)
                c = self.plan.cell(at)
                if not (0 <= c[0] < g.nx and 0 <= c[1] < g.ny) or g.cell_sector[c[1]][c[0]] in g.damaging:
                    self.skip.add(o.id)
                    continue
                pts = self.plan.route(self.pos(), at, self.heights(),
                                      [(round(s.position_x), round(s.position_y), SOLID[s.name])
                                       for s in self.state().objects if s.name in SOLID])
                if pts is None or sum(math.dist(a, b) for a, b in zip([self.pos()] + pts, pts)) > want[o.name]:
                    continue   # too far by path for now; it may be worth it later, when the player is low
                self.say(f"  detour for {o.name} at {at[0]:.0f},{at[1]:.0f}")
                for k, p in enumerate(pts):
                    if not self.drive(p, ln, k == len(pts) - 1):
                        break
                if any(s.id == o.id for s in self.state().objects):
                    self.skip.add(o.id)   # still there: couldn't get it
                break
            else:
                return

    # -- report (--fight) -----------------------------------------------------
    def enter(self, title):
        if self.section and self.section[0] == title:
            return
        self.close_section()
        self.section = [title, self.tics, self.var("KILLCOUNT"), self.var("DAMAGE_TAKEN"), dict(self.spent)]

    def close_section(self, died=None):
        if not self.section:
            return
        title, t0, k0, d0, a0 = self.section
        kills, dmg, health, armor = (self.var(v) for v in ("KILLCOUNT", "DAMAGE_TAKEN", "HEALTH", "ARMOR"))
        if died:
            health = 0
        used = {k: int(self.spent[k] - a0[k]) for k in AMMO if self.spent[k] > a0[k]}
        self.stats.append([title, (self.tics - t0) / 35, int(kills - k0), int(dmg - d0), int(health), int(armor),
                           used, died])
        self.section = None

    def report(self):
        self.say("")
        per = {}
        for title, *_ in self.deaths:
            per[title] = per.get(title, 0) + 1
        self.say(f"{'section':<46} {'time':>5} {'kills':>5} {'hurt':>5} {'deaths':>6} {'health':>6} {'armor':>5}"
                 "  ammo fired")
        for title, secs, kills, dmg, health, armor, used, died in self.stats:
            ammo = ", ".join(f"{n} {k}" for k, n in used.items()) or "-"
            self.say(f"{title[:46]:<46} {secs:>4.0f}s {kills:>5} {dmg:>5} {per.get(title, 0) or '':>6} {health:>6}"
                     f" {armor:>5}  {ammo}"
                     + (f"   DIED at {died[0]:.0f},{died[1]:.0f} ({clock(self.tics)})" if died else ""))
        labels = {}
        for d in self.deaths:
            labels[d[4]] = labels.get(d[4], 0) + 1
        self.say(f"deaths: {len(self.deaths)}" + (" (" + ", ".join(f"{n} {k}" for k, n in labels.items()) + ")"
                                                   if labels else "")
                 + "".join(f"\n  {clock(tic)} {label:<7} {t} at {x:.0f},{y:.0f}" for t, x, y, tic, label in self.deaths))
        if labels.get("starved"):
            self.say("  starved: check the build's resource curve for that part of the route; if it has ammo to"
                     " spare, the bot wasted it")
        if self.skipped:
            self.say(f"skipped (bot problems): {len(self.skipped)}" + "".join(
                f"\n  {clock(tic)} line {ln} {why} at {x:.0f},{y:.0f} ({t})" for t, ln, x, y, tic, why in self.skipped))
        if self._vars:
            self.say("ammo left: " + ", ".join(f"{int(self.var(v))} {k}" for k, v in AMMO.items())
                     + f"; kills {int(self.var('KILLCOUNT'))}")

    # -- moving --------------------------------------------------------------
    def face(self, target, pitch=None):
        """Turn to face a point or an angle (degrees, 0 east)."""
        for _ in range(3):
            if isinstance(target, tuple):
                x, y = self.pos()
                want = math.degrees(math.atan2(target[1] - y, target[0] - x))
            else:
                want = target
            turn = (self.var("ANGLE") - want + 180) % 360 - 180   # positive turns right
            look = 0.0 if pitch is None else pitch - self.var("PITCH")   # PITCH is positive looking down
            if abs(turn) < 0.5 and abs(look) < 0.5:
                return
            self.tic(turn=turn, look=-look if pitch is not None else 0.0)   # a positive delta looks up

    def drive(self, target, ln, final):
        """Run at target; on the last leg brake to stop within ARRIVE units.
        Returns False if it stopped to fight (the route needs replanning)."""
        best, since, presses = math.dist(self.pos(), target), 0, 0
        while True:
            if self.fight():
                return False
            x, y = self.pos()
            dx, dy = target[0] - x, target[1] - y
            dist = math.hypot(dx, dy)
            vx, vy = self.var("VELOCITY_X"), self.var("VELOCITY_Y")
            speed = math.hypot(vx, vy)
            if dist <= (ARRIVE if final else PASS_BY) and (not final or speed < 1):
                if final:
                    self.tic()
                return True
            # Speed to aim for: full run, slowing on the final approach.
            want = min(16.0, dist * 0.2 + 0.3) if final else 16.0
            ux, uy = dx / dist, dy / dist
            ex, ey = ux * want - vx, uy * want - vy     # velocity error, in world space
            ang = math.radians(self.var("ANGLE"))
            fwd = ex * math.cos(ang) + ey * math.sin(ang)
            side = ex * math.sin(ang) - ey * math.cos(ang)
            turn = (self.var("ANGLE") - math.degrees(math.atan2(dy, dx)) + 180) % 360 - 180
            k = 25
            self.tic(fwd=max(-100, min(100, fwd * k)), side=max(-100, min(100, side * k)),
                     turn=max(-30, min(30, turn)))
            # Stuck means not getting closer: sliding against a wall or a raised
            # lift moves the player but gets it nowhere. `best` only ever falls,
            # so jitter can't keep resetting the count.
            now = self.pos()
            if math.dist(now, target) < best - 2:
                best, since = math.dist(now, target), 0
            else:
                since += 1
                if since == STUCK_TICS // 3 and presses < 3:
                    # As a player would: use whatever is in the way (a door that closed
                    # again, a lift that went back up) and give it time to move. A
                    # moving lift ignores use, so try a few times.
                    self.face(target)
                    self.press()
                    presses, since = presses + 1, 0
                if since > STUCK_TICS:
                    raise Abort(f"line {ln}: walk stuck at {now[0]:.0f},{now[1]:.0f} (z {self.var('POSITION_Z'):.0f}) "
                                f"heading for {target[0]:.0f},{target[1]:.0f}")

    def walk_to(self, target, ln, final=True):
        for _ in range(40):   # replanned after each fight
            if self.args.fight:
                self.forage(ln)
            if self.walk_route(target, ln, final):
                return
        raise Abort(f"line {ln}: interrupted by fighting too often on the way to {target[0]:.0f},{target[1]:.0f}")

    def walk_route(self, target, ln, final):
        solid = [(round(o.position_x), round(o.position_y), SOLID[o.name]) for o in self.state().objects
                 if o.name in SOLID]
        h = self.heights()
        pts = self.plan.route(self.pos(), target, h, solid)
        if pts is None:
            # Through doors the player can open: they get used on the way, when bumped into.
            g = self.geo
            opened = list(h)
            for d in g.doors:
                top = min(h[n][1] for n in g.neighbours(d)) - 4
                opened[d] = (h[d][0], max(h[d][1], top))
            pts = self.plan.route(self.pos(), target, opened, solid)
        if pts is None:
            raise Abort(f"line {ln}: no way from {self.pos()[0]:.0f},{self.pos()[1]:.0f} "
                        f"to {target[0]:.0f},{target[1]:.0f}")
        for k, p in enumerate(pts):
            if not self.drive(p, ln, final and k == len(pts) - 1):
                return False
        return True

    def line(self, x, y, ln):
        i = self.geo.line_near((x, y))
        if i is None:
            raise Abort(f"line {ln}: no line within 8 units of {x:g},{y:g}")
        return i

    def side_of(self, i, p):
        """0 if p is on line i's front (right) side, else 1."""
        (x1, y1), (x2, y2) = self.geo.lines[i][:2]
        return 0 if (x2 - x1) * (p[1] - y1) - (y2 - y1) * (p[0] - x1) <= 0 else 1

    def approach(self, i, ln):
        """Walk to a point in front of line i's midpoint, on the player's side,
        and face the midpoint."""
        (x1, y1), (x2, y2) = self.geo.lines[i][:2]
        mid = ((x1 + x2) / 2, (y1 + y2) / 2)
        if seg_dist(self.pos(), (x1, y1), (x2, y2)) > USE_RANGE - 20:
            nx, ny = (y2 - y1), -(x2 - x1)   # the front (right) side's normal
            n = math.hypot(nx, ny)
            sign = 1 if self.side_of(i, self.pos()) == 0 else -1
            spot = (mid[0] + sign * nx / n * 32, mid[1] + sign * ny / n * 32)
            self.walk_to(spot, ln)
        self.face(mid)
        d = seg_dist(self.pos(), (x1, y1), (x2, y2))
        if d > USE_RANGE:
            raise Abort(f"line {ln}: couldn't get within {USE_RANGE} of the line (got to {d:.0f})")

    def press(self, button="use"):
        self.tic(use=int(button == "use"), attack=int(button == "attack"))
        self.tic(n=2)

    def door_gap(self, i):
        """Opening height of the sector across line i from the player, or None."""
        a, b, _f, _s, _t, fs, bs = self.geo.lines[i]
        if bs is None:
            return None
        far = bs if self.side_of(i, self.pos()) == 0 else fs
        h = self.heights()[far]
        return h[1] - h[0]

    # -- steps ---------------------------------------------------------------
    def step(self, ln, cmd, a, line):
        num = [float(v) for v in a] if cmd not in ("give", "checkpoint", "shot", "expect") else None
        if cmd == "walk":
            for k in range(0, len(num), 2):
                self.walk_to((num[k], num[k + 1]), ln)
        elif cmd == "open":
            i = self.line(num[0], num[1], ln)
            gap = self.door_gap(i)
            if gap is None:
                raise Abort(f"line {ln}: open: one-sided line; use `use` for switches")
            if gap >= HEIGHT_P:
                return
            self.approach(i, ln)
            self.press()
            last = None
            for _ in range(140):   # until the door is passable and has stopped rising
                gap = self.door_gap(i)
                if gap >= HEIGHT_P and gap == last:
                    return
                last = gap
                self.idle(1)
            if self.door_gap(i) < HEIGHT_P:
                self.check(False, ln, f"open: door still only {self.door_gap(i):.0f} high after 4 s")
        elif cmd in ("use", "exit"):
            i = self.line(num[0], num[1], ln)
            self.approach(i, ln)
            self.press()
            if cmd == "exit":
                for _ in range(105):
                    if self.game.is_episode_finished():
                        break
                    self.tic()
                self.check(self.game.is_episode_finished(), ln,
                           "level exited" if self.game.is_episode_finished() else "the level did not end within 3 s")
        elif cmd == "shoot":
            i = self.line(num[0], num[1], ln)
            (x1, y1), (x2, y2) = self.geo.lines[i][:2]
            self.face(((x1 + x2) / 2, (y1 + y2) / 2))
            self.press("attack")
        elif cmd == "teleport":
            self.game.send_game_command(f"warp {num[0]:g} {num[1]:g}")
            self.tic()
            if len(num) == 3:
                self.face(num[2])
        elif cmd == "give":
            self.game.send_game_command(f"give {a[0]}")
            self.had.add(a[0].lower())
            self.tic()
        elif cmd == "killall":
            if not self.args.fight:
                self.game.send_game_command("kill monsters")
                self.tic()
        elif cmd == "look":
            self.face(num[0], num[1] if len(num) == 2 else None)
        elif cmd == "wait":
            self.idle(int(num[0]))
        elif cmd == "shot":
            path = os.path.join(self.shots, a[0] + ".png")
            write_png(path, self.state().screen_buffer)
            self.say(f"shot {path}")
            self.idle(35)
        elif cmd == "checkpoint" and self.args.fight:
            pass   # a fight run's state isn't a wiring run's
        elif cmd == "checkpoint":
            path = self.save_path(a[0])
            os.makedirs(os.path.dirname(path), exist_ok=True)
            self.game.save(path)
            with open(path + ".json", "w") as f:
                json.dump({"had": sorted(self.had), "checks": self.checks, "fails": self.fails}, f)
            self.say(f"checkpoint {a[0]} saved")
        elif cmd == "expect":
            self.expect(ln, a, line)

    def expect(self, ln, a, line):
        what, rest = a[0], a[1:]
        if what in ("floor", "ceil"):
            x, y, op, n = float(rest[0]), float(rest[1]), rest[2], float(rest[3])
            s = self.geo.sector_at((x, y))
            if s is None:
                self.check(False, ln, f"{line} (no sector there)")
                return
            v = self.heights()[s][0 if what == "floor" else 1]
            self.check(OPS[op](v, n), ln, f"{line} (it is {v:.0f})")
        elif what == "has":
            item = rest[0]
            if item == "BasicArmor":
                ok = self.var("ARMOR") > 0
            else:
                names = {n.lower() for n in PICKUPS.get(item, (item,))}
                ok = bool({h.lower() for h in self.had} & (names | {item.lower()}))
            self.check(ok, ln, line)
        elif what == "pos":
            x, y = float(rest[0]), float(rest[1])
            tol = float(rest[2]) if len(rest) == 3 else 16
            px, py = self.pos()
            self.check(math.hypot(px - x, py - y) <= tol, ln, f"{line} (player at {px:.0f},{py:.0f})")
        else:
            v = int(self.var(COUNTERS[what]))
            self.check(OPS[rest[0]](v, int(rest[1])), ln, f"{line} (it is {v})")

    # -- checkpoints ---------------------------------------------------------
    def key(self, upto):
        h = hashlib.sha256()
        for w in self.args.wad:
            h.update(open(w, "rb").read())
        h.update(f"{self.args.map.upper()}|{self.args.skill}|".encode())
        h.update("\n".join(s[3] for s in self.steps[:upto + 1]).encode())
        return h.hexdigest()[:16]

    def save_path(self, name):
        k = next(i for i, s in enumerate(self.steps) if s[1] == "checkpoint" and s[2][0] == name)
        return os.path.join(CACHE, self.key(k), name + ".zds")

    def go(self, steps, start_from=None):
        self.steps = steps
        begin = 0
        if start_from:
            names = [s[2][0] for s in steps if s[1] == "checkpoint"]
            if start_from not in names:
                raise ScriptError(f"no `checkpoint {start_from}` in the script")
            path = self.save_path(start_from)
            if os.path.exists(path):
                self.game.load(path)
                self.tic()
                saved = json.load(open(path + ".json"))
                self.had = set(saved["had"])
                self.checks, self.fails = saved["checks"], saved["fails"]
                begin = next(i for i, s in enumerate(steps) if s[1] == "checkpoint" and s[2][0] == start_from) + 1
                self.say(f"resumed at checkpoint {start_from} ({self.checks} checks before it, {self.fails} failed)")
            else:
                self.say(f"no current save for checkpoint {start_from} (the WAD, skill or an earlier step changed, "
                         f"or it was never reached); running from the start")
        if begin == 0:
            for c in (("buddha",) if self.args.fight else ("god", "notarget")):
                self.game.send_game_command(c)
            self.tic(n=35)    # the engine ignores turning for the first tics of a level
            self.say(f"START {self.args.map.upper()} skill {self.args.skill}"
                     + (" (fighting: monsters and damage are real)" if self.args.fight else ""))
        for ln, cmd, a, line in steps[begin:]:
            if self.args.fight:
                self.enter(self.titles.get(ln, "start"))
            self.say(f"STEP {ln}: {line}")
            if not self.args.fight:
                self.step(ln, cmd, a, line)
                continue
            try:
                self.step(ln, cmd, a, line)
            except (Abort, Loop) as e:
                # A fight measures the map, not the bot: note where the bot couldn't
                # go on, put it where the step was going, and carry on.
                if isinstance(e, Abort) and self.game.is_episode_finished():
                    raise
                x, y = self.pos()
                why = f"{'LOOP' if isinstance(e, Loop) else 'STUCK'}: {e}"
                self.skipped.append((self.section[0] if self.section else "start", ln, x, y, self.tics, why))
                self.say(f"  {why}; skipping to the step's target")
                self.skip_to(cmd, a)

    def skip_to(self, cmd, a):
        """Warp the player to where a step was going (a walk's last point, the
        near side of an open/use line), so a stuck --fight run can carry on."""
        if cmd not in ("walk", "open", "use", "exit", "shoot"):
            return
        x, y = float(a[-2]), float(a[-1])
        if cmd != "walk":
            i = self.geo.line_near((x, y))
            if i is not None:
                (x1, y1), (x2, y2) = self.geo.lines[i][:2]
                nx, ny = (y2 - y1), -(x2 - x1)
                n = math.hypot(nx, ny) or 1
                sign = 1 if self.side_of(i, self.pos()) == 0 else -1
                x, y = x + sign * nx / n * 40, y + sign * ny / n * 40
        self.game.send_game_command(f"warp {x:g} {y:g}")
        self.tic()


def run(args):
    try:
        import vizdoom as vzd
    except ImportError:
        print("playtests need ViZDoom: run with `uv run --with vizdoom scripts/tools/playtest.py ...`, "
              "or `pip install vizdoom` in a virtualenv")
        return 2
    if args.replay:
        return replay(args, vzd)
    if args.explore:
        from explore import run as explore
        return explore(args, vzd)
    if args.play:
        from play import run as play
        return play(args, vzd)
    if args.fight and args.start_from:
        print("--from can't be used with --fight: a fight starts from the beginning")
        return 2
    try:
        text = open(args.script).read()
        steps = parse(text)
    except ScriptError as e:
        print("script error:", e)
        return 2
    m = find_map(args.wad, args.map.upper())
    if not m:
        print(f"{args.map} not found as a Doom-format map in {args.wad}")
        return 2
    t0 = time.time()
    r = Run(args, vzd, Geometry(m))
    r.titles = section_titles(text)
    status = None
    try:
        r.go(steps, args.start_from)
        r.close_section()
    except Died:
        r.close_section(died=(r.var("POSITION_X"), r.var("POSITION_Y")))
        r.say("DIED")
        status = 1
    except TimeUp as e:
        r.say(f"STOPPED: {e}")
        r.close_section()
        status = 1
    except Abort as e:
        r.fails += 1
        r.say(f"FAIL {e}")
        r.close_section()
        status = 1
    except ScriptError as e:
        print("script error:", e)
        status = 2
    finally:
        if args.fight:
            r.report()
        r.game.close()
    if r.recording:
        move_demo(r.recording_part, r.recording)
        with open(r.recording + ".json", "w") as f:
            json.dump({"wad": wad_hash(args.wad)}, f)
        print(f"recorded to {r.recording}; watch it with --replay")
    print(f"DONE checks={r.checks} fails={r.fails} ({time.time() - t0:.1f} s)")
    return status if status is not None else (1 if r.fails else 0)


def wad_hash(wads):
    h = hashlib.sha256()
    for w in wads:
        h.update(open(w, "rb").read())
    return h.hexdigest()[:16]


def replay(args, vzd):
    """Play back the last --fight recording of this map and skill, in a window,
    or (--video FILE) render it, picture and sound, to an MP4 with ffmpeg."""
    path = args.recording or recording_path(args)
    if not os.path.exists(path):
        print(f"no recording at {path}: run with --fight first")
        return 2
    meta = json.load(open(path + ".json")) if os.path.exists(path + ".json") else {}
    if meta and meta.get("wad") != wad_hash(args.wad):
        print("note: the WAD has changed since this was recorded, so the replay will drift from what happened")
    g = new_game(vzd)
    os.makedirs(CACHE, exist_ok=True)
    g.set_doom_game_path(args.iwad)
    g.set_doom_config_path(os.path.join(CACHE, "vizdoom.ini"))
    g.set_doom_scenario_path(args.wad[0])
    g.set_doom_map(args.map.upper())
    g.set_doom_skill(args.skill)
    g.set_window_visible(not args.video)
    g.set_sound_enabled(True)
    if args.video:   # the game's own mix, one tic of 44.1 kHz stereo per frame
        g.set_audio_buffer_enabled(True)
        g.set_audio_sampling_rate(vzd.SamplingRate.SR_44100)
        g.set_audio_buffer_size(1)
    w, h = (1920, 1080) if args.hd else (WIDTH, HEIGHT)
    g.set_screen_resolution(getattr(vzd.ScreenResolution, f"RES_{w}X{h}"))
    g.set_screen_format(vzd.ScreenFormat.RGB24)
    g.set_render_hud(True)
    g.set_mode(vzd.Mode.PLAYER)
    g.add_game_args(VANILLA_ARGS)
    g.init()
    g.replay_episode(short_copy(path))   # long paths hang ViZDoom
    enc = tmp = None
    if args.video:
        if not shutil.which("ffmpeg"):
            print("--video needs ffmpeg")
            return 2
        # Picture and sound go to separate files as they're made, then are muxed:
        # one ffmpeg reading two live pipes can deadlock.
        tmp = tempfile.TemporaryDirectory(dir=os.path.dirname(os.path.abspath(args.video)))
        silent = os.path.join(tmp.name, "video.mp4")
        sound = open(os.path.join(tmp.name, "audio.raw"), "wb")
        enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                                "-s", f"{w}x{h}", "-r", "35", "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                                "-crf", "22", "-preset", "slow", "-tune", "animation", silent], stdin=subprocess.PIPE)
    frames = 0
    while not g.is_episode_finished():
        t0 = time.time()
        if enc:
            s = g.get_state()
            if s is not None:
                enc.stdin.write(s.screen_buffer.tobytes())
                sound.write(s.audio_buffer.tobytes())
                frames += 1
        g.advance_action()
        if not enc:
            time.sleep(max(0.0, 1 / 35 - (time.time() - t0)))
    g.close()
    if enc:
        enc.stdin.close()
        sound.close()
        if enc.wait() != 0 or subprocess.run(
                ["ffmpeg", "-loglevel", "error", "-y", "-i", silent, "-f", "s16le", "-ar", "44100", "-ac", "2",
                 "-i", sound.name, "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", args.video]).returncode:
            print("ffmpeg failed")
            return 2
        tmp.cleanup()
        print(f"wrote {args.video} ({clock(frames)})")
    return 0


# ------------------------------------------------------------- describe ---

SPECIAL_NAMES = {
    1: "DR door", 26: "DR blue door", 27: "DR yellow door", 28: "DR red door", 31: "D1 door", 32: "D1 blue door",
    33: "D1 red door", 34: "D1 yellow door", 11: "S1 exit", 51: "S1 secret exit", 52: "W1 exit",
    124: "W1 secret exit", 39: "W1 teleport", 97: "WR teleport", 62: "SR lift", 88: "WR lift", 21: "S1 lift",
    10: "W1 lift", 103: "S1 door open", 2: "W1 door open", 61: "SR door open", 86: "WR door open",
    23: "S1 floor lowest", 38: "W1 floor lowest", 60: "SR floor lowest", 82: "WR floor lowest",
    20: "S1 raise & change", 22: "W1 raise & change", 68: "SR raise & change", 95: "WR raise & change",
    131: "S1 raise fast", 130: "W1 raise fast", 132: "SR raise fast", 129: "WR raise fast",
    13: "W1 light 255", 35: "W1 light 35", 46: "GR door open", 24: "G1 floor raise", 47: "G1 floor raise",
}
THING_NAMES = {1: "player 1 start", 5: "blue keycard", 6: "yellow keycard", 13: "red keycard",
               40: "blue skull", 39: "yellow skull", 38: "red skull", 14: "teleport destination"}


def describe(args):
    m = find_map(args.wad, args.map.upper())
    if not m:
        print(f"{args.map} not found as a Doom-format map in {args.wad}")
        return 2
    geo = Geometry(m)
    print("things:")
    for x, y, angle, kind, flags in geo.things:
        if kind in THING_NAMES:
            print(f"  {THING_NAMES[kind]:22} {x:6} {y:6}  angle {angle}")
    print("special lines (midpoint; front sector floor/ceil; tag -> tagged sector floors):")
    for (x1, y1), (x2, y2), flags, special, tag, fs, bs in geo.lines:
        if not special:
            continue
        f = geo.sectors[fs]
        tagged = [s[0] for s in geo.sectors if tag and s[6] == tag]
        label = SPECIAL_NAMES.get(special, f"special {special}")
        print(f"  {label:18} mid {(x1 + x2) / 2:7.0f} {(y1 + y2) / 2:7.0f}   {x1},{y1} -> {x2},{y2}"
              f"   front {f[0]}/{f[1]}" + (f"   tag {tag} -> floors {tagged}" if tag else "")
              + ("" if bs is not None else "   one-sided"))
    print(f"secret sectors: {sum(1 for s in geo.sectors if s[5] == 9)}")
    return 0


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("wad", nargs="*", help="PWAD(s) to load, then the map, e.g. wads/X.WAD MAP02")
    p.add_argument("--script", help="step script (or give it as the last positional argument)")
    p.add_argument("--describe", action="store_true", help="list the map's start, keys and special lines")
    p.add_argument("--iwad", default=DEFAULT_IWAD, help="DOOM II IWAD (default: DOOM2_WAD from .env)")
    p.add_argument("--skill", type=int, default=4, help="1 ITYTD .. 4 UV, 5 NM (default 4)")
    p.add_argument("--shots", help="screenshot directory (default /tmp/playtest-shots/MAP)")
    p.add_argument("--from", dest="start_from", metavar="NAME", help="start at `checkpoint NAME` (see above)")
    p.add_argument("--fight", action="store_true", help="play for real: no god mode, the bot fights (see above)")
    p.add_argument("--explore", action="store_true", help="find the way with no route, knowing only what it has seen "
                   "(scripts/tools/explore.py)")
    p.add_argument("--play", action="store_true", help="you play the map (L: I'm lost, K: stop); then the explorer's "
                   "report on your play (scripts/tools/play.py)")
    p.add_argument("--monsters", action="store_true", help="with --play: keep the monsters (default: none, god mode)")
    p.add_argument("--buddha", action="store_true", help="with --play: keep the monsters, in buddha mode (you can't "
                   "die: health stops at 1; the report marks each time)")
    p.add_argument("--no-report", action="store_true", help="with --play: just record the play; make its report later "
                   "with --play --recording DIR")
    p.add_argument("--watch", action="store_true", help="show the game in a window, at normal speed")
    p.add_argument("--replay", action="store_true", help="watch the last --fight recording of MAP at --skill and --seed")
    p.add_argument("--recording", metavar="FILE", help="with --replay: the recording to play (default: the last); "
                   "with --play: a play's folder, to report on again")
    p.add_argument("--video", metavar="FILE", help="with --replay: render it to an MP4 instead (needs ffmpeg)")
    p.add_argument("--hd", action="store_true", help="with --replay: render at 1920x1080 (widescreen) instead of 640x480")
    p.add_argument("--seed", type=int, default=1, help="random seed (default 1): the same seed plays the same way")
    p.add_argument("--max-time", type=float, default=15, metavar="MIN",
                   help="with --fight or --explore: stop when the game clock passes this many minutes (default 15)")
    args = p.parse_args()
    if not args.iwad and not args.describe:
        p.error("no IWAD: set DOOM2_WAD in .env (see .env.example) or pass --iwad")
    pos = args.wad
    args.module = None
    if args.buddha:
        args.monsters = True
    if args.play and args.recording:
        sys.exit(run(args))   # everything else is in the play's folder
    if not pos:
        p.error("give WAD... MAP, or a level module")
    if re.fullmatch(r"[\w.]+", pos[0]) and not pos[0].lower().endswith(".wad") and find_spec(f"levels.{pos[0]}"):
        at = place(pos[0])
        args.module = pos[0]
        script = os.path.join(LEVELS, "playtests", pos[0].rsplit(".", 1)[-1] + ".playtest")
        pos = [os.path.join(ROOT, "wads", at.wad), at.slot, *pos[1:]]
        if len(pos) == 2 and not (args.script or args.replay or args.describe or args.explore or args.play) \
                and os.path.exists(script):
            pos.append(script)
    if args.replay:
        args.watch = True
        if len(pos) < 2:
            p.error("give WAD... MAP")
        args.map, args.wad = pos[-1], pos[:-1]
        sys.exit(run(args))
    if not args.describe and not args.script and not args.explore and not args.play:
        if len(pos) < 3:
            p.error("give WAD... MAP SCRIPT")
        args.script = pos.pop()
    if len(pos) < 2:
        p.error("give WAD... MAP")
    args.map = pos.pop()
    args.wad = pos
    sys.exit(describe(args) if args.describe else run(args))


if __name__ == "__main__":
    main()
