---
name: doom-design
description: Design a DOOM II level for this repo's level builder before any code is written. Use when asked to make, create, or plan a new map or set of maps.
---

Produce a **design doc** for one map (or one per map, for a set): the shape a player will remember, the route through it, and enough layout to build from. No level code in this skill; `doom-build` takes the doc from here.

A map is remembered by its **shape**. Features (keys, a lift, a secret, a trap) serve the shape. Left to defaults, maps here have converged on three things, so treat them as the shapes to beat:

- **The template**: start room, central room, one wing per key, each key opening the next wing's door off the centre, exit room. It's a very tired trope, and six speed-built maps came out as it; there are better alternatives. Central rooms themselves, and rooms the route returns to, aren't the problem: half the official maps have a hub, often a landmark (an octagon, a lake, a hand) seen from new sides on each return.
- **The box plan**: every space an axis-aligned rectangle joined by rectangular corridors. All eight NUKAGE maps put 98-100% of their line length on the axes; id's DOOM II maps put a median 77% there, and three in five of their larger rooms have an angled, polygonal or curved edge.
- **Round it or across it**: NUKAGE's Tower, Crossing, Lockdown and Drain all go round one central feature, and Undercurrent crosses one and comes back underneath.

Shapes come from real maps. The **geometry atlas** has an agent's reading of 758 of them (every official map that decompiles, and community maps from releases rated 4.25 or higher): each map's shape in a sentence, its plan, and the geometry moves it makes, with sectors, coordinates and numbers. `geometry.md` in this skill's directory summarises it: the moves, how often id and community maps make them, how to build each with the builder's helpers, and maps to look at.

## 1. Read

- `research/REPORT.md` (gitignored, present locally): "The short version" (line 14), Part 2 sections that bear on your idea, "Part 4: Anti-patterns checklist" (line 459), "Part 6" (line 493).
- `geometry.md` (this skill's directory), whole.
- `docs/maps.md` and `SPOILERS.md`: the maps that already exist, so yours differs from them.
- For the target WAD, every map already in it (its set, `levels/sets/<set>.py`, lists them by slot; each module's docstring and `wads/previews/<module>.svg` preview).
- Atlas maps, looked at, not just listed. `python3 scripts/metrics/atlas.py find --plan <plan>`, `find --move <move>` or `find <words>` lists matches, official maps first, with the sectors and coordinates of each move; `read` the map's image (`research/atlas/maps/<key>.png`) and find the move in it. Look at five or more, at least three of them with a plan no map in the target WAD has.
- The texture contact sheets: `uv run --with pillow scripts/tools/texture_sheets.py`, then `/tmp/texture-sheets/doom2/index.txt` and the sheets (`read` the PNGs) for the families your theme suggests. Pick textures from what they look like, not from their names.

Done when you can name the shape and plan of each existing map in the target WAD in a phrase, and you have looked at five atlas maps.

## 2. Pitch

Write **five concepts**, each one paragraph:

- the shape in a phrase, and its plan (one of the atlas plans: `linear`, `loop`, `multi-loop`, `hub`, `ring-around-core`, `ascent`, `descent`, `crossing`, `tree`, `maze`, `arena`, `open`);
- the two or three geometry moves from `geometry.md` that make the shape, and the atlas map (key) you saw each in;
- how the route moves through it, and what the player sees before reaching it (the reveal);
- how progress is gated: keys, but also floors lowering, bridges rising, lifts, a door opened from its far side, a drop that can't be climbed back. Not every map needs three keys, or any keys at all: use as many as the shape calls for, and none when the other gates carry the route;
- the set piece;
- what the optional space is for, if anything (see **Excursions** in step 3): none, a few that belong to the shape, or a map that is mostly excursions.

Make the five structurally different from each other and from the maps in step 1: five different plans, none a plan the target WAD already has twice. Central rooms and rooms you return to are fine; a central room with a key in each wing off it is the template, and there are better alternatives.

A maze is a good part of a larger map: a section the route passes through, or an excursion off it, with open spaces, set pieces and fights around it. A map that is only a maze isn't fun. Four maze-only maps (LABRYNTH.WAD, 2026-12) went from "strange" to "boring" to at best "mixed" in the user's blind plays, even as each fixed the last one's faults. So pitch `maze` as one of a map's parts, not its plan, and use `doom-maze` (skill://doom-maze) to design that part.

For a set of maps, pitch for the whole set in one pass so the maps differ from one another; parallel designers working blind converge on the same idea.

The **Menu** at the end has ideas for a concept's hook, fights and look. Take the ones a concept calls for; none is required.

Optionally, read `doom-fps` (skill://doom-fps) and give each concept its pitch-depth lines: constraints, landmark, the set piece's approach and foothold, one choice. If you do, weigh them in the comparison.

Pick one per map and say why it beats the others. If the user is present and the choice is close, offer the top two or three with the `ask` tool.

Done when each chosen concept passes: it isn't the template (a central room with one key per wing), a player could describe the map in one sentence that isn't a list of rooms, and its shape depends on at least two moves that aren't boxes.

Optional: for each concept, name its parts (the districts a player would name) and give each a parti in a phrase, as `doom-geometry` describes. A concept whose parts are a room, a corridor and a room is weaker than one whose parts each have a shape; say so in the comparison.

## 3. Write the doc

Save to `levels/designs/<module>.md` (`<module>` is the level module name the build will use, e.g. `quarry_descent`). Sections:

- **Concept**: the one-sentence shape, plan, theme, difficulty, slot (`MAPnn`, WAD).
- **Exemplars**: the two or three atlas maps the plan borrows from: key, the move, its sectors, and what you take from it and change. Borrow the idea and its proportions, not the outline.
- **Route**: ordered list of spaces. For each: its shape (which move), rough size, floor and ceiling heights, what gates leaving it, what's visible from it, encounter (monster roles, not just counts), pickups.
- **Constraints** and **Walk** (optional): once Route and Sketch exist, you can run `doom-fps` at doc depth. It writes three to five constraints and a Walk table after the Route, and fixes the Route and Sketch where the walk fails.
- **Excursions**: the optional parts off the route, and what job they do for this map. Decide it from the concept; don't add them to make a number move. There are three broad choices, and each can make a good map:
  - **None, or almost none.** The route is the map, and the optional space is secrets, ledges and pools beside it. That suits a map about commitment or momentum: a descent that can't be climbed back, a siege, an arena, a run through a collapsing place. A quarter of id's maps are like this (17 of 68 have an excursion share of 0.03 or less: MAP04, MAP06, MAP14, E2M1, E4M1, E4M2, and the boss arenas E1M8, E2M8, E3M8 and MAP30).
  - **A few excursions that belong to the shape.** Each one is part of what a player would say about the map: the walk round the outside of the landmark the route goes through, the flooded basement under the pump hall, the bell tower the nave keeps showing. This is the usual id choice (median excursion share about 0.2, one to three excursions).
  - **The map is mostly excursions.** A sandbox with a short spine, where finding the way is the play. Romero's E1 maps "present a fast, linear solution coupled with a much larger exploratory area"; E2M4 puts 39% of its floor in six excursions.

  Size isn't what makes one good. E2M4's excursions are big, and it's still criticised for "a lot of empty spaces… quite a few optional extra areas… none of them are really that interesting" (ThatNukemGuy); E3M4's "little bits that head off from the main pathway… don't really contain all that much interesting to see or do". The praised ones are tied to the map: E2M2's optional-key trails, E4M7's optional keys that open its secrets. An excursion earns its place when it does one of these:
  - shows the map's landmark or set piece from a side the route doesn't (an overlook onto the arena before the fight, a catwalk under the dome);
  - carries the theme further than the route can (the reactor's cooling ponds, the cathedral's crypt), with its own material from the palette;
  - changes how the route plays: a shortcut or teleporter onto a later part of the route, a weapon that changes the next fight, a switch that opens a second way into a set piece;
  - is a set piece of its own, smaller than the main one (a trap room, a hazard crossing, a crusher run);
  - opens an optional fight rather than handing over a pickup: "uncovering an extra megasphere just isn't as exciting as unlocking a whole new fight" (Magnolia). A secret fun to find can be its own reward.

  A door beside the route with one room and a pickup behind it does none of these, and the build doesn't count it: it measures only optional floor 512+ walking units off the critical path. For E2M4's strong ones, see its walkthrough: the blue-key platform's switch lowers a wall onto a walkway through two crushers to a bridge over nukage, with a drop back to the start; a curved stair from the ring hall down to a lava room with five doors, each its own trap or prize; a gap in the ring hall's floor hiding the plasma gun and a teleporter onto a platform the route only reaches after three rising staircases.

  Say which choice the map makes and why it fits the concept. For each excursion: which of the jobs above it does; where it leaves the route and what the player sees of it first; what opens it; what happens inside; the reward; and the way back (the way in, a drop to an earlier space, or a door or teleporter onto a later part of the route). Across a set, vary the choice: an episode whose every map has three wings off the route reads as one map.
- **Parts** (optional, when the shape matters more than usual or the plan keeps coming out as boxes): run `doom-geometry` after the Route and before the Sketch. It groups the spaces into parts, gives each a parti, a typology per space, a connections list, floor planes and sightlines, and grades each part on Yang's whiteboard ladder; draw the Sketch from it.
- **Sketch**: a ```` ```sketch ```` block with every space in the route as a polygon in map units (64 = one grid square), and marks for the start, keys, doors, lifts, switches, triggers and secrets. One space per line, `name floor/ceil [tags] : outline`; the outline is `x,y` pairs or a call to the builder's loop helpers (`rect`, `regular`, `chamfer`, `arc`, `inset`); later spaces draw over earlier ones, so an island follows the room it stands in. Marks are `* x,y text`:

  ```sketch
  # name     floor/ceil  tags        : outline (map units)
  yard       0/320       sky         : 0,0 1024,0 1024,640 768,896 0,896
  moat       -48/320     liquid sky  : regular(512, 448, 288, 8)
  tower      96/256                  : regular(512, 448, 160, 8)
  dock       24/160                  : chamfer(1024, 128, 1408, 512, 64)
  * 128,128 start
  * 512,448 yellow key
  ```

  Draw it with `python3 scripts/tools/sketch.py levels/designs/<module>.md`, which writes `levels/designs/<module>.svg` and reports crossings (errors: sectors meet only along shared edges), islands, and the plan's off-axis share and axis-aligned rooms. `read` the SVG with `:img` and redraw until it is the shape you pitched. Spaces that meet share their edge's vertices exactly, as the build will need. `doom-build` copies these outlines, so they are the map's real geometry: a box here is a box in the map.
- **Materials**: the palette, chosen from the sheets. Past maps here picked a new material for every room, or for each side of one courtyard, so the walls read as a collage. Plan instead:
  - A **base family** for the connective tissue (corridors, halls, the main open space), aiming for the most-used wall texture near id's 30% of wall area. Variants within one family (`STARTAN1`/`STARTAN3`, `BROWN1`/`BROWN96`) give variety without breaking the palette.
  - One **signature family per area** (a wing or a set-piece space, not each room), with what it says about the place: pipes for the pump wing, `COMP*` screens for the control room. Rooms within an area share it.
  - A **trim set** of one or two border textures (yellow on the sheets: `SUPPORT3`, `DOORTRAK`, `METAL`, `LITE5`, ...) for door frames, around switches, and wherever two materials meet in one wall plane.
  - A **reason for every material change**: an area boundary at a doorway or trim, a key colour, a secret cue, a landmark. One continuous space keeps one material; tell its sides apart with light, height and landmarks, never a different texture per side.
  - Floor and ceiling flats per area, to match the walls (rule 1: a flat changes only with a height change).

  Write it as a table: area, wall family (with the textures used), trim, flats, reason.
- **Secrets**: where, the hint a player gets, the reward.
- **Targets**, from the build's measurement table (DOOM II medians in brackets): distinct floor heights ≥ 15 [23], secrets ≥ 2 [4], light-effect sectors ≥ 3 [9], deaf share (UV) ≥ 0.2 [0.42], most-used wall texture 0.2–0.45 [0.3] (below id's range means no material holds the map together; above it, monotexture), rule-2 seams with a border texture ≥ 0.5 [0.31; Romero 0.75; DOOM's best-liked third 0.57 against 0.18 for its worst], off-axis share of line length ≥ 0.11 [0.23], axis-aligned share of rooms ≥ 128×128 ≤ 0.5 [0.39], lowest ammo ratio near the route (UV) ≥ 1.2 [0.65] (the curve counts every shot as a hit; below 1.2 the build warns). Say where each comes from in the plan; a small map may miss area or monster counts, not these. The excursion share of floor [0.21] and excursions of 2%+ of the floor [1] follow from the Excursions choice, not a fixed target: name the share the choice implies (near 0 for none, 0.1–0.35 for a few, above that for a sandbox) and the spaces that make it. It counts only optional floor 512+ walking units off the critical path, off damaging floor and outside the sectors the route crosses, so splitting a sector or flooding a courtyard with nukage doesn't move it; the build lists each excursion with its monsters and pickups. The two plan-geometry numbers come from the sketch report and should come from the moves: walls turned off the grid just to pass them are a miss. For the ammo, plan where each big fight's shells sit, on the way to it: ammo in secrets and side rooms doesn't count.
- **Build risks**: mechanisms the shape depends on that are slow or fragile in this builder (rising floors, lifts, long drops, wide-open sightlines, doors or stairs on angled walls). `doom-build` lists the known gotchas.

Done when every section is filled, the sketch draws with no errors and has every space in the route, the Excursions section names its choice and why it fits the concept, every excursion says which job it does, how it opens, what's in it and the way back, each target names the spaces that meet it, every space in the route has a row in the materials table, and, if you ran the `doom-fps` walk, it passes its checks or names each exemption.

## Menu

Ideas from maps people remember, for when a concept needs one. Pick what fits; a map that uses them all is a checklist, not a design. Each says where it goes in the doc if you use it.

- **A hook as well as a shape.** How the map plays, in a clause: an ammo-starved chase round a tight loop, a small perch over a canyon with threats above and below, a ring fight with a Cyberdemon and Pinkies blocking your lines (Khorus' Speedy Shit MAP02, MAP05, MAP07). A hook keeps five pitches from being one map with five outlines. In the pitch, beside the shape.
- **Events that answer the player.** Guess what the player will do in a space (duck for cover, run for the weapon, grab the key) and make that set off the next thing: in Speedy Shit MAP01 a switch lowers bars in front of the red key, and taking it raises a Hell Knight in your face. In the Route, under the space's encounter.
- **One or two fights to remember.** Not every fight needs an idea. Stardate 20x6 spent most fights on two or three species placed round a well-shaped arena, with little choreography beyond shutting you in, and saved its sophisticated ideas for the highlights; plain fights give the highlights something to stand out from. In the Route: name the highlights, and let the rest be plain on purpose.
- **A highlight colour.** One bright texture or light level kept for the route's next goal or the landmark, so the eye finds it (Ar Luminae's rainbow highlights). Used anywhere else, it's a material change without a reason. A row in the Materials table.
- **The landmark from many windows.** Bastion of Chaos shows its fortress "each time you step outside or come to a window". If the map has a landmark, list where the route sees it from, each a new angle. In the Route, under what's visible.
- **Big framing over fine detail.** Reverie gets "less is more" from tall verticality, long views, ceiling bars, cornices, curved facades, rows of pillars and midtexture cages; 1000 Lines 3 turned curved arches into chunky pillars and heavy flat ceiling bars. One or two framing moves per area read better than trim everywhere (cage and fence midtextures must be single-patch; `doom-build` has the medusa rule). In the Materials table or the Route.
