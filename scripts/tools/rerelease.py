#!/usr/bin/env python3
"""Launch DOOM + DOOM II (the 2024 re-release, Steam app 2280, run through
Proton) on a PWAD, straight into a map.

    scripts/tools/rerelease.py wads/CATHEDRAL.WAD 1          # MAP01, UV
    scripts/tools/rerelease.py wads/CATHEDRAL.WAD MAP02 --skill 3
    scripts/tools/rerelease.py SOMEWAD.WAD E2M4              # an Ultimate Doom PWAD
    scripts/tools/rerelease.py wads/NUKAGE.WAD               # its first map
    scripts/tools/rerelease.py wads/NUKAGE.WAD 8 --dry-run   # print the command only

The level is a number (the WAD's game decides what it means: MAPnn for DOOM
II, ExMy needs both parts), MAPnn, ExMy, or left out for the WAD's first map.
The IWAD follows the WAD's map names (doom2.wad for MAPnn, doom.wad for ExMy);
--iwad picks another of the re-release's own (tnt.wad, plutonia.wad, ...).

It runs `steam -applaunch 2280 -iwad IWAD -file Z:\\path\\to.wad -warp N
-skill S`, the same arguments that worked as Steam launch options: Proton sees
the Linux root as Z:. A WAD loaded with -file stays loaded until the game is
restarted, and the game turns crossplay off while it is. If the game is
already running, Steam only brings it forward and ignores the arguments, so
the script refuses then: quit the game first.
"""
import argparse
import os
import re
import shutil
import struct
import subprocess
import sys

APP_ID = "2280"
MAP_NAME = re.compile(r"^(MAP\d\d|E\dM\d)$")


def map_names(path):
    """Map marker lumps in a WAD, in directory order."""
    with open(path, "rb") as f:
        kind, n, offset = struct.unpack("<4sii", f.read(12))
        if kind not in (b"PWAD", b"IWAD"):
            sys.exit(f"{path} is not a WAD")
        f.seek(offset)
        names = [f.read(16)[8:].rstrip(b"\0").decode("ascii", "replace").upper() for _ in range(n)]
    return [name for name in names if MAP_NAME.match(name)]


def warp_args(level, maps):
    """(-warp arguments, map name) for a level given as a number, MAPnn or ExMy."""
    doom1 = bool(maps) and maps[0].startswith("E")
    if level is None:
        if not maps:
            sys.exit("the WAD has no maps; give a level")
        level = maps[0]
    level = level.upper()
    if m := re.fullmatch(r"E(\d)M(\d)", level):
        return [m[1], m[2]], level
    if m := re.fullmatch(r"(?:MAP)?(\d{1,2})", level):
        if doom1:
            sys.exit(f"{level}: this WAD's maps are ExMy; give the level as E1M{m[1]} and the like")
        return [str(int(m[1]))], f"MAP{int(m[1]):02d}"
    sys.exit(f"{level}: give the level as a number, MAPnn or ExMy")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("wad", help="the PWAD to load")
    ap.add_argument("level", nargs="?", help="number, MAPnn or ExMy (default: the WAD's first map)")
    ap.add_argument("--skill", type=int, default=4, choices=range(1, 6), help="1-5 (default 4, Ultra-Violence)")
    ap.add_argument("--iwad", help="the re-release IWAD to use (default: doom2.wad, or doom.wad for ExMy maps)")
    ap.add_argument("--dry-run", action="store_true", help="print the command instead of running it")
    args = ap.parse_args()

    wad = os.path.abspath(args.wad)
    if not os.path.isfile(wad):
        sys.exit(f"no such file: {args.wad}")
    maps = map_names(wad)
    warp, name = warp_args(args.level, maps)
    if maps and name not in maps:
        print(f"note: {os.path.basename(wad)} has no {name} ({', '.join(maps)}); the IWAD's own map will load",
              file=sys.stderr)
    iwad = args.iwad or ("doom.wad" if name.startswith("E") else "doom2.wad")
    cmd = ["steam", "-applaunch", APP_ID, "-iwad", iwad, "-file", "Z:" + wad.replace("/", "\\"),
           "-warp", *warp, "-skill", str(args.skill)]

    if args.dry_run:
        print(" ".join(f'"{a}"' if " " in a else a for a in cmd))
        return
    if not shutil.which("steam"):
        sys.exit("steam is not on PATH")
    if subprocess.run(["pgrep", "-f", "doom.exe"], capture_output=True).returncode == 0:
        sys.exit("DOOM + DOOM II is already running, and Steam would ignore the arguments: quit it first")
    print(f"launching {name} of {os.path.basename(wad)} on {iwad}, skill {args.skill}")
    subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)


if __name__ == "__main__":
    main()
