# The Cistern (`cistern_rings`)

## Concept

**A round, flooded cistern whose stone causeways make a circular maze round a lit plinth at its centre: you see the whole thing from a gallery high on its rim, go down the stair round its wall, find the causeway path in to the plinth, and its switch raises a straight bridge out of the water to the exit.**

- Plan: `ring-around-core`. Three concentric rings of causeway round a core (the plinth), the core entered last; the gallery, stair, banks and landings are niches in the cistern's outer wall. The maze is the rings; the route is one overlook, one descent, one maze crossing and one straight walk out.
- Theme: the threshold of a labyrinth under an old palace: green-stone masonry, dark water, a sky shaft falling on the plinth. The set is `LABRYNTH.WAD`, every map a maze of a different kind; this one is a **walkway maze** (causeways over water), the gentlest kind, because it is seen whole before it is entered.
- Difficulty: easy, pistol start. Zombiemen, shotgunners, imps, a few demons; the shotgun in the start room, the chaingun in an excursion. No keys.
- Slot: MAP01 of `LABRYNTH.WAD` (a new set, `levels/sets/labrynth.py`, not yet written; the first map in it).

The five pitches (one maze kind each, five plans):

1. **The Cistern** (`ring-around-core`, walkway maze): this map.
2. **The Fence Quarry** (`descent`, see-over maze): a quarry taken terrace by terrace, each terrace a lattice of see-through fences (`NHELL_D2_MAP01`) with the next stair in view and out of reach; terraces (`plutonia__MAP28`), funnel down to a lift.
3. **Catacomb and Bowl** (`linear`, wall maze as contrast): a dark, 128-wide catacomb meander (`BD_MAP10`) that opens on a terraced bowl 3000 across with the exit dais at its centre; the maze's job is to make the bowl huge.
4. **The Stacks** (`hub`, block maze off the route): an octagonal reading hall (polygon-room) whose wings are on the route, with the archive's shelf-stack maze off one side as E1M2's computer maze is, holding the super shotgun and two secrets.
5. **The Turning Halls** (`loop`, gate maze): a loop of chamfered halls round a walled court whose walls are doors (`HELLBND_MAP23`); a switch on the far side reopens the court in a new pattern for the way back.

**Why the Cistern:** it teaches the set's language on its first map. The maze is shown whole from the gallery before the player enters it, so the automap already holds most of it (vanilla marks every line it draws as mapped). A wrong step costs a few seconds in water, not health. The landmark at the goal is in view from every cell. And a theta (circular) maze is a shape almost no DOOM map has: `KILLADV2_MAP07`'s square pinwheel round a pyramid is the nearest. It carries the off-axis targets on its own, where a square walkway grid would sink them. The others suit later slots: the fence quarry exposes the player to every monster at once (sniping on a pistol start), the catacomb is a dread maze that needs a set already in motion, the stacks put the set's idea off the route on the map that should state it, and a gate maze learned twice is too much for a first map.

## Exemplars

| Map | Move and sectors | What it borrows, and what changes |
|---|---|---|
| `community__killadv2__KILLADV2_MAP07` | terraces + interlock: the stepped pyramid room_4 to room_12 at the hub of walkways at 16 (room_34, room_36, room_50, ...) over slime yards at 0 (room_83, room_95, ...) | A goal at the centre of the maze, seen over the walkways from everywhere, the walkways wheeling round it. Here the grid is polar, not square: three rings of causeway, each 24 higher than the one outside it, so the whole cistern steps up toward the plinth like KILLADV2's pyramid, and the water between rings takes the place of its slime yards. |
| `community__whitemar__WHITEMAR_MAP06` | maze: walkways at -312 (room_347, room_350 to room_374) over a sunken floor at -440 (room_109, room_111, room_362), inside a ragged rim at -216 (room_348) | A maze you see whole from its rim and walk on top of, with the goal pad in view. Here the fall is 24 into water, not 128 into a pit, so a wrong step costs a few seconds (step back up), and the rim view is a gallery 168 above the water with a stair down the wall, not a ledge. |
| `community__zone300__ZONE300_MAP31` | light-shapes room_21 to room_28 (32x128 strips at 255 against 112) at junctions; chamfered home base room_8 | Lit marks at junctions as the maze's landmarks. Here the marks are the spokes: every crossing between rings is a steel footbridge, lit 16 above the ring it leaves, in a material no ring uses. The home base is the plinth, which every cell can see. |

Also looked at for the maze kinds: `doom__E1M2` (wall maze; only the light and height of its side passages tell them apart; dead ends empty), `doom__E2M6` (dark notched wall maze, doors between halls), `community__nhell_d2__NHELL_D2_MAP01` (see-over fence lattice), `community__bd__BD_MAP10` (wall maze as contrast before the bowl), `community__nos4dead__NOS4DEAD_E1M4` (the coiled walkway). See **Maze**.

## Route

Heights are floor/ceiling. The cistern is centred on (0,0): angles are degrees counter-clockwise from east, so 90 is north. All cistern sectors have ceiling 384 except the plinth's sky shaft.

1. **Vestibule** (start). `chamfer(-288, 1152, 288, 1536, 96)`, 168/320, light 144, green stone. Start at (0,1400) facing south at the gallery door. Shotgun and 2 boxes of shells on the floor in front of you; a stimpack. No monster can see the start (the gallery door is shut). Secret: berserk in the closet behind the west wall (see **Secrets**).
2. **Corridor** (132 wide, 168/296) to the **gallery door** (DR, `BIGDOOR2`-style wood on `DOORTRAK`). Opening it is **the reveal**: the whole cistern below, 1984 across, the three rings of causeway stepping up toward the plinth, the obelisk lit by the sky shaft, the waterfall in the south-east wall and, due east across the water, the exit door under its `EXITSTON` lintel on the east landing, with no way to it.
3. **Gallery**. A band on the north rim, radii 880 to 992, 60 to 120 degrees, floor 168, light 144. Railed (`MIDBARS3`, impassable) along its inner edge: 232 above the moat. From here the green armor in the lit dead end of the north ring (d) and the sluice house's blinking doorway (a) are both in view: the maze's two enticements. Encounter: 2 zombiemen (deaf, facing west down the stair) at the stair head; 2 imps on the outer ring below (d3) see you over the water and throw fireballs up: the first fight, at range, with cover behind the door jambs. Pickups: clip, shells. Leaving: open; west down the stair, or east up 8 to the arm (excursion).
4. **Stair**. 13 wedge steps down the west wall, 7.5 degrees each (122 deep at their middle radius), 156 to 12, 12 a step, 112 wide (radii 880 to 992), railed on the inner edge. Light falls from 144 to 128. The whole maze turns below you as you go down. Encounter: 1 imp on step 6 (awake), and whatever on the west and south-west rings (e3, a3) sees you. Pickups: a medikit on the landing at the foot.
5. **Bank**. 217.5 to 262.5 degrees, floor 0, light 128. The way into the maze is the **entrance spoke**, a 0-high causeway (103-115 wide) across the moat at 247.5 degrees onto the outer ring. Either side of the spoke, **moat steps** (-16, -40) lead up out of the moat: the way out for anyone who falls in. The one-way door from the sluice passage is in the bank's back wall (it shows a plain `GSTONE1` face from this side). Encounter: 1 shotgunner (HMP and UV, deaf, facing the stair foot). Pickups: shells, clip.
6. **The maze** (see **Maze** for its graph, districts, payoffs and monsters). Outer ring (floor 0) → a steel spoke up to the middle ring (24) → a spoke up to the inner ring (48) at the south-west, right beside the plinth spoke but walled from it by a pier → the long way round the inner ring, east under the exit and north under the gallery, to the north-west → out to the middle ring → round to the west → in to the goal ring → the plinth spoke.
7. **Plinth** (the core). `regular(0, 0, 160, 96)` (drawn on the 3.75-degree grid), floor 72, open to the sky (ceiling 512, the shaft), light 255 glowing. In its middle the **obelisk** (an octagon 88 across, solid, `MARBFAC3` faces), the landmark seen from every cell. On its east edge the **lectern**, a 32x64 block 32 high, with `SW1MARB` on its west face: you press it facing east and see the result over it. Encounter: none on the plinth; the 2 imps of the goal ring follow you up the spoke.
8. **The set piece: the bridge.** The lectern switch (S1, raise floor to next higher floor) lifts the four bridge wedges on the east line out of the water: the inner one from 24 to 48, the next from 0 to 24, the next from -24 to 0 and the moat one from -64 to 0, about 2 s, with the water's edge rising through the gaps between the rings. The result is one straight causeway from the plinth across every ring to the east landing, a line through the maze you just walked round. Walking onto its first wedge (W1 line on the plinth's edge) opens the two closets in the east landing's wall: 2 imps and a shotgunner (HMP and UV) come out at the far end of the bridge, so the walk out is a fight toward the exit, not a re-walk.
9. **East landing**. 345 to 15 degrees, radii 880 to the straight wall at x = 960, floor 0/256, light 160. Exit door (DR) in the middle of the wall, `EXITSTON` above it, the two ambush closets either side.
10. **Exit hall and exit room**. A 132-wide hall (0/128) into a chamfered room (`(1104,-224)-(1424,224)`, 0/192, light 192, glowing). The exit switch (`SW1GSTON` under an `EXITSIGN`) on the east wall. One imp waiting.

## Excursions

**Choice: a few excursions that belong to the shape** (excursion share about 0.15 to 0.25). The map is about one place, the cistern, so its optional parts are the cistern's own: its waterworks, the far side of its gallery, and its water. The maze's long false paths are optional floor too, and each ends in something (see **Maze**), but they're the maze, not excursions.

1. **The sluice house** (south-east). *Job:* carries the theme further (the cistern's waterworks, its own pipe material and the falls) and gives a weapon that changes the next fight: the chaingun, before the inner ring's imps and shotgunner. *Where it leaves the route:* the middle ring's south-east arc (x2, the B3 spoke at 315 degrees) out to the dead-end arc b3, then the sluice spoke across the moat to the **south-east landing**. *Seen first:* from the gallery, its doorway blinking in the south-east wall beside the waterfall. *Opens:* a normal door (DR) on the landing, set on the 311-degree chord (hand-built, see **Build risks**). *Inside:* a wedge-shaped pump room (radii 1008 to 1296, 296 to 326 degrees), 0/256, light 144 blinking; `PIPE2` walls, `SFALL1` on the far wall where the falls start. 3 zombiemen and a shotgunner (UV) round the pumps, deaf. *Reward:* chaingun, 2 clips, a medikit. *Way back:* the **passage**, a 112-wide tunnel curving west behind the cistern wall (radii 1008 to 1120) to a door that opens only from this side (S1 door open on the passage face; the bank face has no action) into the bank: back at the maze entrance, with the chaingun. It is also the maze's surest escape hatch.
2. **The east arm of the gallery** (north-east, 30 to 60 degrees, 176, 8 above the gallery). *Job:* shows the set piece from a side the route doesn't: from its end you look down across the outer rings at the east landing, the exit door, the two closet doors in its wall and the line of water where the bridge will rise, before you have found any of it. *Leaves the route:* at the gallery door (the route turns west, this turns east). *Seen first:* straight ahead and left as the gallery door opens. *Opens:* nothing; a step up. *Inside:* 2 imps (awake) on the arm's far end; armor bonuses along the rail. *Reward:* the view, and the arm's secret (a soulsphere). *Way back:* the way in (60 degrees of arc).

Not excursions, but optional: the moat (the water round the outer ring, -64) is walkable floor anyone who falls in crosses to the steps by the bank; the falls grotto secret is off it.

## Maze

### Job, kind, scale, structure

- **Job: the puzzle the map is about**, at MAP01 strength. The map is the cistern; finding the way in to the plinth is the play, and the reward is the bridge that cuts straight through what you walked round. It fits the first map of a maze set: the set's idea stated plainly, in its friendliest form.
- **Kind: walkway maze** (causeways over water, the gaps as walls), with solid **piers** cutting the rings. It is seen whole from the gallery and the stair, which is the job: a first maze you learn by looking, then by memory. Piers, not water cuts, divide a ring, because a running player crosses a same-height gap narrower than about 150 (see **Build risks**).
- **Scale: a section, the map's centre.** Footprint: the cistern is 1984 across (radius 992), the maze rings 1568 across (radius 784): about E2M6's maze (1700x1800), well under Hunted. Cells are 15 degrees on the outer and middle rings (191 and 136 along their middle radius) and 30 degrees on the inner ring (163). Passage widths: every ring is 112 wide; spokes are 75-88 (outer to middle), 96-121 (middle to inner), 63-100 (inner to plinth); water bands between rings are 96. Rings: inner 256-368, middle 464-576, outer 672-784; plinth to 160; moat 784-880.
- **Structure: partial braid**, two loops (one on the solution, one beside it) and 15 dead ends, every one of them a stub of one or two cells off a junction. The long false paths are branches (the north loop, the west arc, the south-east arc), and each ends in a payoff. A perfect maze would make every wrong turn end too soon for a map whose whole length is the maze; a braid would let fights circle forever on walkways where monsters can't follow.
- **On the critical path**, because it is the map. That is why it is the gentlest kind, seen before entered, with an escape hatch from every cell (step outward into the water; the moat's steps and the sluice passage lead back to the bank), a landmark in view from every cell, and a solution of 21 cells.

### Rules that make the causeways a maze

- **Each ring is 24 above the one outside it** (outer 0, middle 24, inner 48, plinth 72). Inward, the gap can't be crossed: a running player is airborne for the last 64 of the 96 (the gap less their 32-wide body), three tics even straferunning, and falls 2, 5, 9 in those tics, so the far edge is 33 above them, past the 24 step. [INFERENCE from the engine's gravity; `doom-test` should try it.] Outward, the gap can be crossed by running (drop 24), and falling into the water between two rings lets you step up onto the outer one (each band's water is 24 below its outer ring and 48 below its inner one). **Every move outward is free; every move inward is a spoke.** A lost player can always back out toward the bank, which is the escape hatch, and the solution never needs an outward move a hop could shorten (checked: the shortest path is 21 cells with or without the outward hops).
- **Piers** are solid blocks across a ring and across the water band inside it (from the ring's outer edge to the next ring in, or to the plinth): 7.5 degrees wide, floor 64 above their ring (outer 64, middle 88, inner 112), so too high to climb and above eye height along the ring, but below the gallery's view. Because a pier also cuts the water inside its ring, water reached from one ring segment only ever steps back up onto that segment: no wading round a pier. **As built, the inner ring's piers (150, 240) and the middle ring's at 120 and 210 also run out across the band outside their ring** (inner: 160-464; middle: 368-672), and spokes 9 and 16 moved 3.75 degrees off them (131.25-146.25 and 243.75-258.75): drawn as above, a spoke that abuts a pier leaves a corner of water at the pier's outer end, and a player on the spoke (36) slides along the pier's face round that corner onto the far segment (48), 12 up. The engine test found it at both inner piers (spoke 16 to g1: 48 of 566 runs, running; spoke 9 to g1: 88 of 567, some of them walking), which cut the solution from 21 cells to about 4 (bank, a3, x2, spoke 16, g1, plinth). The middle pier at 210 has the same geometry with spoke 14 of B23 (12) and y2 (24); it was extended before it was tested (after: 0 of 567 runs), and 120 with it to match. 345 is already closed by the outer pier.
- **The moat** (outer ring to the cistern wall) is 64 below the outer ring, so it is a trap you walk out of: its only steps are by the bank (either side of the entrance spoke) and by the south-east landing.

### The graph

The rings unrolled: columns are 15-degree cells counter-clockwise from east (column 0 is 0-15 degrees). `#` is a pier on the boundary before the cell, `|` a spoke across the water band between the two rows, `=` a cell on the solution (cells 14-18 of the outer and middle rings are a loop, solved either way round), `.` any other cell, letters the payoffs below. The inner ring's cells are two columns wide. `E` is the entrance spoke from the bank, `a` the sluice spoke, `P` the plinth spoke, `x` the east bridge (water until the lectern switch).

```text
col      0   1   2   3   4   5   6   7   8   9  10  11  12  13  14  15  16  17  18  19  20  21  22  23
deg      0       30      60      90      120     150     180     210     240     270     300     330
outer    X      arm arm gal gal gal gal  st  st  st  st  st  st  st bnk bnk bnk          SE  SE      X
moat     x                                                               E               a
outer 0  .   .   .   c # d   .   .   .   d # f   .   .   f # .   =   =   =   =   = # .   .   .   . # c
B23      x   |                   |                   |           |               |           |
mid 24   .   .   .   .   .   .   .   . # .   =   =   =   =   g # =   =   =   =   =   .   .   .   b # e
B12      x   |               |               |           |               |
inner 48   =       =       =       =       =   #   h       =       =   #   =       =       =       =
w0       x                                                       P   P                               x
```

Ring segments as sectors in the sketch (cells by column; inner cells by pair):

| ring | segment | cells | spokes in it | what it is |
|---|---|---|---|---|
| outer (0) | `a3` | 13-18 | E (16), out to mid 14 and 18 | the entrance arc; the loop's outer half |
| outer | `b3` | 19-22 | sluice (20), mid 21 | dead-end arc to the sluice house (a) |
| outer | `c3` | 23-3 | mid 1 | dead-end arc under the exit (c) |
| outer | `d3` | 4-8 | mid 6 | dead-end arc under the gallery (d) |
| outer | `e3` | 9-12 | mid 11 | dead-end arc under the stair (f) |
| middle (24) | `x2` | 14-22 | outer 14, 18, 21; inner 16 | the loop's inner half and the way in |
| middle | `y2` | 8-13 | outer 11; inner 9, 12 | the doubling-back arc: out from the inner ring at 9, in to the goal ring at 12 |
| middle | `z2` | 23-7 | outer 1, 6; inner 1, 5 | the north loop, the main false path |
| inner (48) | `h1` | cells 8-11, 0-4 (240 round to 150 degrees) | mid 16, 1, 5, 9 | the long way round |
| inner | `g1` | cells 5-7 (150-240) | mid 12; plinth (cell 7) | the goal arc |

**Counts** (cells are nodes; ring adjacency and spokes are edges; the bank, the plinth and the sluice house are terminal nodes):

- 63 nodes (60 cells + bank, plinth, sluice house), 64 edges, **2 loops** (the a3/x2 loop through spokes 14 and 18; the h1/z2 loop through spokes 1 and 5).
- **19 junctions**: 18 three-way and 1 crossroads (middle 1: the ring both ways, the spoke out to c3 and the spoke in to h1), so **20 branches**.
- **18 terminations**: 15 dead ends plus the entrance (bank), the goal (plinth) and the sluice house.
- Check: terminations = branches + 2 - 2 × loops = 20 + 2 - 4 = 18.
- **Solution: 21 cells**, about 3900 map units: outer 16-14 (or 16-18), spoke, middle 14-16 (or 18-16), spoke, inner cells 8, 9, 10, 11, 0, 1, 2, 3, 4 (270 degrees round), spoke out at middle 9, middle 9-12, spoke in, inner cells 6, 7, plinth spoke. It enters the inner ring beside the goal and walks away from it, round three quarters of the circle, and comes back from the other side: the unintuitive choice. Running it straight takes under 10 seconds.
- **Longest deviation**: the south-east arc, 6 cells from the solution (middle 19-21, spoke, outer 21-20, sluice spoke) to the sluice house, 8 if the loop was taken by its west side. The north loop's deepest dead ends (d) are 5 cells off it.

### Dead ends, payoffs and checkpoints

All 15 dead ends are one or two cells from their junction; the long walks are the three branches, and each branch ends in a payoff.

| at | dead end (cells from its junction) | payoff |
|---|---|---|
| a | outer 20, the sluice spoke (1), past b3 | the sluice house excursion: chaingun (see **Excursions**) |
| b | middle 22 (1) | box of shells, beside the spoke out to b3 |
| c | outer 3 and outer 23 (2 each), ends of c3 | an overlook across the moat onto the east landing and the exit door; a box of bullets at 3; at 23 the pier you look past is the one the bridge will run beside |
| d | outer 8 (2), end of d3 | **green armor** in a lit cell (light pad 176 against the arc's 104), seen from the gallery: the map's main enticement; 2 imps guard it |
| d | outer 4 (2) | a stimpack |
| e | middle 23 (2), end of z2 | a medikit, under the exit line |
| f | outer 9 (2), end of e3 | an ambush you see coming: a demon standing in a lit cell (light pad 176) at the arc's end, facing the spoke, with a box of shells behind it |
| f | outer 12 (1) | a stimpack |
| g | middle 13 (1) | health bonuses (4) |
| h | inner 5 (1), past the goal-ring spoke | health bonuses (4); it looks across the water at the plinth spoke a cell away |
| - | outer 13, 19, 22; middle 7, 8 (1 each) | empty one-cell stubs, each seen whole from its mouth |

**Checkpoints:** one, the plinth's lectern. No keys: a first map with one goal you can see.

### Wayfinding

- **Landmark:** the obelisk on the plinth, lit 255 by the sky shaft, seen over every pier from every cell (the piers are 64-112 high; the obelisk reaches the ceiling and the shaft above it). It gives distance; it can't give direction, because it's round.
- **Direction from the walls:** the cistern wall is the compass, and each quarter has its own landmark: the gallery and its door (north), the stair (west), the bank and its arch (south-west), the waterfall and the sluice doorway (south-east), the exit door under `EXITSTON` (east). Every cell can see the wall beyond the outer ring.
- **Home base:** the bank, the one place every outward move leads back to.
- **Districts:** the three rings, each its own floor height, material and light: outer ring brown cobble (`BSTONE2`), middle ring mossy grey brick (`STONE3`), inner ring green marble (`MARBLE1`). Inside a ring, its arcs look alike on purpose; the ring and the wall landmark beyond it say where you are.
- **Junction marks:** the spokes, steel footbridges (`METAL` faces, `FLOOR4_8` treads) at the half-height between their rings, lit 16 above the ring they leave. Seen from a ring, a spoke is the only bright, metal thing in the arc.
- **Light as a tell:** brighter inward and brighter on the way on: outer ring 128 on the entrance arc and 104 on the dead-end arcs; middle 144 on x2 and y2, 112 on z2; inner 160 (h1) and 176 (g1); the plinth 255. "Go to the light" is the right advice here, and a player can learn it from the gallery. No darkness: this is the first map.
- **The automap:** every causeway and pier edge draws, nothing is `ML_DONTDRAW`. The gallery and the stair look down on most of the maze, and vanilla marks every line it draws as mapped, so a player who opens the automap at the bank already has most of the maze. That is intended for MAP01. No computer map.
- **Sound as a cue:** the lectern switch's result is seen and heard (the bridge wedges rising, `seen`); no other required switch.
- **A look before entering:** the gallery (232 above the moat) and the 13-step stair down the west wall, both railed, show the whole tangle and the plinth.

### Escape hatch, and crossing once

- **Escape:** from any cell, go outward: walk or run off the outer edge of a ring and you land in water 24 below the next ring out, one step up. From the outer ring, the moat's steps either side of the entrance spoke lead to the bank. Players who reach the sluice house leave it through the passage to the bank.
- **Crossed once:** the route goes in once, to the centre, and the bridge takes it straight out east over the rings to the exit. The way back is a new straight line through the maze, past the cells walked round, with the closets' monsters coming at you along it.

### Monsters in the maze

Placed, mostly deaf, facing the way the player arrives (UV; HMP drops those marked *, easy keeps about 40%):

| where | monsters | role |
|---|---|---|
| a3 (entrance arc) | 2 zombiemen (deaf, facing the entrance spoke), 1 imp (awake) | fodder; the first maze fight, 128-wide arc with the bank behind |
| x2 (middle, south) | 2 imps (deaf, facing the spokes up), 1 demon* at cell 17 | the demon is a meat shield in the way of the spoke in at 16 |
| b3 (outer, south-east) | 2 imps | guard the sluice spoke |
| h1 (inner, the long way round) | imp at cell 10, shotgunner* at cell 0 (deaf, facing west), demon at cell 3, imp at cell 2 | the shotgunner at the east end is the turret of the inner ring; the demon fills the north arc |
| z2 (north loop) | 2 imps, 1 zombieman (deaf) | punish the false path lightly |
| c3, d3 | 1 shotgunner* at c3's end; 2 imps at d3's armor | guards for the payoffs |
| e3 | 1 demon at the lit end (f) | the ambush you see coming |
| y2 | 2 zombiemen (1 UV only, deaf, facing the spoke from the inner ring) | fodder at the turn back |
| g1 | 2 imps (deaf) | the last fight, up the plinth spoke after you |

- **Width against the largest monster:** rings are 112 wide and the middle-to-inner spokes 96-121, so demons (radius 30, need 92) move along rings and in and out across those spokes; the outer-to-middle spokes are 75-88, so the demons on x2 and the outer arcs stay on their ring: that's deliberate (the e3 demon can't leave its arc). Imps, zombiemen and shotgunners (need 72) pass everywhere. No monster in the maze is wider than a demon.
- **No pathfinding needed:** monsters on walkways won't step down more than 24, so a demon on the inner ring that sees you on the middle ring walks to the edge and stops. Ranged fodder at range is the fighting here, plus demons on your own ring.
- **Sound zones:** the lines on both edges of the B12 water band (the water arcs and the middle-to-inner spokes against x2, y2, z2 on the outside and g1, h1 on the inside) are `SOUND_BETWEEN`, so a shot on the outer rings doesn't wake the inner ring and the reverse. The sluice house is behind its door. Check with `scripts/tools/wake.py` from the gallery, the bank and the plinth.
- **Hitscan range:** the cistern is open, so hitscanners stand only where their sightline is short or blocked by the obelisk and piers: on the entrance arc and y2 (facing along their own arc), the shotgunners deaf and facing away from the gallery; most range fire is imps. No hitscanner on the far side of the plinth from the gallery.
- **Health** in the dead-end payoffs (d, e, f, g, h), as the skill says for a section.

### Expected getting lost

- At **inner cell 8**, where the spoke from the middle ring lands: the plinth spoke is one pier away, in plain view, and the ring only goes the other way. 10-20 s of looking for a way past the pier.
- On the **long way round** (h1), the spokes out at cells 0 and 2 lead to the north loop (z2), toward the exit landing you can see across the water and the green armor you saw from the gallery. This is the main place to be lost: 30-90 s, ending at the armor or the exit overlook (c), then back in to h1.
- At **middle 9-12** (y2), the spoke out to the west arc (e3) with its demon: 10-20 s.
- Total first-play time in the maze: 2-4 minutes with the fights; under a minute for a player who reads the automap at the bank. Stalls anywhere else (the gallery, the stair, the bank) mean a cue is missing.

## Sketch

Drawn by `python3 scripts/tools/sketch.py levels/designs/cistern_rings.md`: no crossings; off-axis share of line length 0.89; 3 of 48 larger spaces axis-aligned (the corridor, the vestibule secret and the exit hall). The cistern's polar sectors are generated, not typed: every vertex is at radius r and an angle that is a multiple of 3.75 degrees, rounded to whole units, on the radii 160, 256, 368, 464, 576, 672, 784, 880 and 992, and every radial side carries the vertices of the radii it passes, so neighbours share vertices exactly. `doom-build` should generate the same loops (one function, `point(r, k)` at `k × 3.75` degrees) rather than copy the long point lists by hand. The bridge wedges are drawn as `lift liquid` at their water heights before the switch. The light pads at d and f, the rails and the falls are only in the build.

**As built:** the block below is rewritten from `levels/cistern_rings.py` (`sketch.py --from-module`) and drawn from it, so it is the map, no longer the plan as approved. The approved plan is in no commit (this doc was untracked when the build began); the changes from it are listed under **As built** below.

```sketch
# name        floor/ceil  tags        : outline (map units), generated from levels/cistern_rings.py
vestibule     168/320                   : -192,1152 -64,1152 64,1152 192,1152 288,1248 288,1440 192,1536 -192,1536 -288,1440 -288,1408 -288,1280 -288,1248
d_vest_secret 168/168       door        : -304,1280 -288,1280 -288,1408 -304,1408
vest_secret   168/264       secret      : -432,1280 -304,1280 -304,1408 -432,1408
corridor      168/296                   : -64,1040 64,1040 64,1152 -64,1152
d_gallery     168/168       door        : -64,1024 64,1024 64,1040 -64,1040
g_recess      168/296                   : 65,990 64,1024 -64,1024 -65,990 0,992
d_arm_secret  176/176       door        : 873,504 838,560 800,614 787,604 825,551 859,496
arm_secret    176/280       secret      : 970,560 931,622 889,682 800,614 838,560 873,504
arm           176/384                   : 859,496 825,551 787,604 746,654 701,701 654,746 604,787 551,825 496,859 448,776 440,762 489,732 536,698 580,662 622,622 662,580 698,536 732,489 762,440 776,448
gallery       168/384                   : 496,859 439,890 380,916 319,939 257,958 194,973 129,984 65,990 0,992 -65,990 -129,984 -194,973 -257,958 -319,939 -380,916 -439,890 -496,859 -448,776 -440,762 -389,789 -337,813 -283,833 -228,850 -172,863 -115,872 -58,878 0,880 58,878 115,872 172,863 228,850 283,833 337,813 389,789 440,762 448,776
stair00       156/384                   : -496,859 -551,825 -604,787 -545,711 -536,698 -489,732 -440,762 -448,776
stair01       144/384                   : -604,787 -654,746 -701,701 -634,634 -622,622 -580,662 -536,698 -545,711
stair02       132/384                   : -701,701 -746,654 -787,604 -711,545 -698,536 -662,580 -622,622 -634,634
stair03       120/384                   : -787,604 -825,551 -859,496 -776,448 -762,440 -732,489 -698,536 -711,545
stair04       108/384                   : -859,496 -890,439 -916,380 -828,343 -813,337 -789,389 -762,440 -776,448
stair05       96/384                   : -916,380 -939,319 -958,257 -865,232 -850,228 -833,283 -813,337 -828,343
stair06       84/384                   : -958,257 -973,194 -984,129 -888,117 -872,115 -863,172 -850,228 -865,232
stair07       72/384                   : -984,129 -990,65 -992,0 -896,0 -880,0 -878,58 -872,115 -888,117
stair08       60/384                   : -992,0 -990,-65 -984,-129 -888,-117 -872,-115 -878,-58 -880,0 -896,0
stair09       48/384                   : -984,-129 -973,-194 -958,-257 -865,-232 -850,-228 -863,-172 -872,-115 -888,-117
stair10       36/384                   : -958,-257 -939,-319 -916,-380 -828,-343 -813,-337 -833,-283 -850,-228 -865,-232
stair11       24/384                   : -916,-380 -890,-439 -859,-496 -776,-448 -762,-440 -789,-389 -813,-337 -828,-343
stair12       12/384                   : -859,-496 -825,-551 -787,-604 -711,-545 -698,-536 -732,-489 -762,-440 -776,-448
bank          0/384                   : -787,-604 -746,-654 -701,-701 -654,-746 -604,-787 -551,-825 -496,-859 -439,-890 -380,-916 -319,-939 -257,-958 -194,-973 -129,-984 -117,-888 -115,-872 -172,-863 -228,-850 -283,-833 -337,-813 -389,-789 -440,-762 -489,-732 -536,-698 -580,-662 -622,-622 -662,-580 -698,-536 -711,-545
se_landing    0/256                   : 496,-859 551,-825 604,-787 654,-746 701,-701 746,-654 787,-604 711,-545 698,-536 662,-580 622,-622 580,-662 536,-698 489,-732 440,-762 448,-776
moat_7.5      -64/384       liquid      : 872,115 863,172 850,228 833,283 813,337 789,389 762,440 732,489 698,536 662,580 622,622 580,662 536,698 489,732 440,762 389,789 337,813 283,833 228,850 172,863 115,872 58,878 0,880 -58,878 -115,872 -172,863 -228,850 -283,833 -337,813 -389,789 -440,762 -489,732 -536,698 -580,662 -622,622 -662,580 -698,536 -732,489 -762,440 -789,389 -813,337 -833,283 -850,228 -863,172 -872,115 -878,58 -880,0 -878,-58 -872,-115 -863,-172 -850,-228 -833,-283 -813,-337 -789,-389 -762,-440 -732,-489 -698,-536 -662,-580 -622,-622 -580,-662 -536,-698 -489,-732 -436,-652 -477,-622 -517,-589 -554,-554 -589,-517 -622,-477 -652,-436 -679,-392 -703,-347 -724,-300 -742,-252 -757,-203 -769,-153 -777,-102 -782,-51 -784,0 -782,51 -777,102 -769,153 -757,203 -742,252 -724,300 -703,347 -679,392 -652,436 -622,477 -589,517 -554,554 -517,589 -477,622 -436,652 -392,679 -347,703 -300,724 -252,742 -203,757 -153,769 -102,777 -51,782 0,784 51,782 102,777 153,769 203,757 252,742 300,724 347,703 392,679 436,652 477,622 517,589 554,554 589,517 622,477 652,436 679,392 703,347 724,300 742,252 757,203 769,153 777,102
msteps_w2     -40/384                   : -489,-732 -440,-762 -392,-679 -436,-652
msteps_w1     -16/384                   : -440,-762 -389,-789 -347,-703 -392,-679
spoke_bank    8/384                   : -389,-789 -337,-813 -283,-833 -252,-742 -300,-724 -347,-703
msteps_e1     -16/384                   : -283,-833 -228,-850 -203,-757 -252,-742
msteps_e2     -40/384                   : -228,-850 -172,-863 -153,-769 -203,-757
moat_258.75   -64/384       liquid      : -172,-863 -115,-872 -58,-878 0,-880 58,-878 115,-872 102,-777 51,-782 0,-784 -51,-782 -102,-777 -153,-769
falls         -64/384       liquid      : 115,-872 172,-863 228,-850 283,-833 337,-813 300,-724 252,-742 203,-757 153,-769 102,-777
moat_292.5    -64/384       liquid      : 337,-813 389,-789 440,-762 489,-732 436,-652 392,-679 347,-703 300,-724
spoke_sluice  8/384                   : 489,-732 536,-698 580,-662 517,-589 477,-622 436,-652
msteps_s1     -16/384                   : 580,-662 622,-622 554,-554 517,-589
msteps_s2     -40/384                   : 622,-622 662,-580 589,-517 554,-554
moat_318.75   -64/384       liquid      : 662,-580 698,-536 732,-489 762,-440 789,-389 813,-337 833,-283 850,-228 863,-172 872,-115 777,-102 769,-153 757,-203 742,-252 724,-300 703,-347 679,-392 652,-436 622,-477 589,-517
c3            0/384                   : 769,-153 777,-102 782,-51 784,0 782,51 777,102 769,153 757,203 742,252 724,300 703,347 679,392 652,436 622,477 589,517 554,554 517,589 477,622 436,652 373,559 409,533 443,505 475,475 505,443 533,409 559,373 582,336 603,297 621,257 636,216 649,174 659,131 666,88 671,44 672,0 671,-44 666,-88 659,-131
d3            0/384                   : 347,703 300,724 252,742 203,757 153,769 102,777 51,782 0,784 -51,782 -102,777 -153,769 -203,757 -252,742 -300,724 -347,703 -392,679 -336,582 -297,603 -257,621 -216,636 -174,649 -131,659 -88,666 -44,671 0,672 44,671 88,666 131,659 174,649 216,636 257,621 297,603
d3_pad        0/384                   : -392,679 -436,652 -477,622 -517,589 -443,505 -409,533 -373,559 -336,582
e3_pad        0/384                   : -589,517 -622,477 -652,436 -679,392 -582,336 -559,373 -533,409 -505,443
e3            0/384                   : -679,392 -703,347 -724,300 -742,252 -757,203 -769,153 -777,102 -782,51 -784,0 -782,-51 -777,-102 -769,-153 -659,-131 -666,-88 -671,-44 -672,0 -671,44 -666,88 -659,131 -649,174 -636,216 -621,257 -603,297 -582,336
a3            0/384                   : -742,-252 -724,-300 -703,-347 -679,-392 -652,-436 -622,-477 -589,-517 -554,-554 -517,-589 -477,-622 -436,-652 -392,-679 -347,-703 -300,-724 -252,-742 -203,-757 -153,-769 -102,-777 -51,-782 0,-784 51,-782 102,-777 153,-769 131,-659 88,-666 44,-671 0,-672 -44,-671 -88,-666 -131,-659 -174,-649 -216,-636 -257,-621 -297,-603 -336,-582 -373,-559 -409,-533 -443,-505 -475,-475 -505,-443 -533,-409 -559,-373 -582,-336 -603,-297 -621,-257 -636,-216
b3            0/384                   : 252,-742 300,-724 347,-703 392,-679 436,-652 477,-622 517,-589 554,-554 589,-517 622,-477 652,-436 679,-392 703,-347 724,-300 742,-252 636,-216 621,-257 603,-297 582,-336 559,-373 533,-409 505,-443 475,-475 443,-505 409,-533 373,-559 336,-582 297,-603 257,-621 216,-636
pier3_60      64/384                   : 436,652 392,679 347,703 297,603 255,517 288,499 320,479 373,559
pier3_135     64/384                   : -517,589 -554,554 -589,517 -505,443 -433,380 -407,407 -380,433 -443,505
pier3_195     64/384                   : -769,-153 -757,-203 -742,-252 -636,-216 -545,-185 -556,-149 -565,-112 -659,-131
pier3_285     64/384                   : 153,-769 203,-757 252,-742 216,-636 185,-545 149,-556 112,-565 131,-659
pier3_345     64/384                   : 742,-252 757,-203 769,-153 659,-131 565,-112 556,-149 545,-185 636,-216
b23_2         -24/384       liquid      : 666,88 659,131 649,174 636,216 545,185 556,149 565,112 571,75
b23_7         -24/384       liquid      : 603,297 582,336 559,373 533,409 505,443 475,475 443,505 409,533 373,559 320,479 351,457 380,433 407,407 433,380 457,351 479,320 499,288 517,255
b23_17        -24/384       liquid      : 297,603 257,621 216,636 174,649 131,659 88,666 44,671 0,672 -44,671 -38,575 0,576 38,575 75,571 112,565 149,556 185,545 220,532 255,517
b23_27        -24/384       liquid      : -131,659 -174,649 -216,636 -257,621 -297,603 -255,517 -220,532 -185,545 -149,556 -112,565
b23_33        -24/384       liquid      : -373,559 -409,533 -443,505 -380,433 -351,457 -320,479
b23_37        -24/384       liquid      : -505,443 -533,409 -559,373 -582,336 -603,297 -621,257 -636,216 -649,174 -659,131 -565,112 -556,149 -545,185 -532,220 -517,255 -499,288 -479,320 -457,351 -433,380
b23_47        -24/384       liquid      : -671,44 -672,0 -671,-44 -666,-88 -659,-131 -565,-112 -571,-75 -575,-38 -576,0 -575,38
b23_53        -24/384       liquid      : -636,-216 -621,-257 -603,-297 -517,-255 -532,-220 -545,-185
b23_59        -24/384       liquid      : -505,-443 -475,-475 -443,-505 -409,-533 -373,-559 -336,-582 -297,-603 -257,-621 -216,-636 -174,-649 -131,-659 -88,-666 -44,-671 0,-672 44,-671 38,-575 0,-576 -38,-575 -75,-571 -112,-565 -149,-556 -185,-545 -220,-532 -255,-517 -288,-499 -320,-479 -351,-457 -380,-433 -407,-407 -433,-380
b23_77        -24/384       liquid      : 216,-636 257,-621 297,-603 336,-582 373,-559 409,-533 443,-505 475,-475 505,-443 433,-380 407,-407 380,-433 351,-457 320,-479 288,-499 255,-517 220,-532 185,-545
b23_87        -24/384       liquid      : 559,-373 582,-336 603,-297 621,-257 636,-216 545,-185 532,-220 517,-255 499,-288 479,-320
b23_93        -24/384       liquid      : 659,-131 666,-88 571,-75 565,-112
spoke23_5     12/384                   : 636,216 621,257 603,297 517,255 532,220 545,185
spoke23_25    12/384                   : -44,671 -88,666 -131,659 -112,565 -75,571 -38,575
spoke23_45    12/384                   : -659,131 -666,88 -671,44 -575,38 -571,75 -565,112
spoke23_57    12/384                   : -559,-373 -533,-409 -505,-443 -433,-380 -457,-351 -479,-320
spoke23_73    12/384                   : 44,-671 88,-666 131,-659 112,-565 75,-571 38,-575
spoke23_85    12/384                   : 505,-443 533,-409 559,-373 479,-320 457,-351 433,-380
z2            24/384                   : 565,-112 571,-75 575,-38 576,0 575,38 571,75 565,112 556,149 545,185 532,220 517,255 499,288 479,320 457,351 433,380 407,407 380,433 351,457 320,479 288,499 255,517 220,532 185,545 149,556 112,565 75,571 38,575 0,576 -38,575 -75,571 -112,565 -149,556 -185,545 -220,532 -255,517 -205,416 -178,429 -149,439 -120,448 -91,455 -61,460 -30,463 0,464 30,463 61,460 91,455 120,448 149,439 178,429 205,416 232,402 258,386 282,368 306,349 328,328 349,306 368,282 386,258 402,232 416,205 429,178 439,149 448,120 455,91 460,61 463,30 464,0 463,-30 460,-61 455,-91
y2            24/384                   : -320,479 -351,457 -380,433 -407,407 -433,380 -457,351 -479,320 -499,288 -517,255 -532,220 -545,185 -556,149 -565,112 -571,75 -575,38 -576,0 -575,-38 -571,-75 -565,-112 -556,-149 -545,-185 -532,-220 -517,-255 -416,-205 -429,-178 -439,-149 -448,-120 -455,-91 -460,-61 -463,-30 -464,0 -463,30 -460,61 -455,91 -448,120 -439,149 -429,178 -416,205 -402,232 -386,258 -368,282 -349,306 -328,328 -306,349 -282,368 -258,386
x2            24/384                   : -479,-320 -457,-351 -433,-380 -407,-407 -380,-433 -351,-457 -320,-479 -288,-499 -255,-517 -220,-532 -185,-545 -149,-556 -112,-565 -75,-571 -38,-575 0,-576 38,-575 75,-571 112,-565 149,-556 185,-545 220,-532 255,-517 288,-499 320,-479 351,-457 380,-433 407,-407 433,-380 457,-351 479,-320 499,-288 517,-255 532,-220 545,-185 439,-149 429,-178 416,-205 402,-232 386,-258 368,-282 349,-306 328,-328 306,-349 282,-368 258,-386 232,-402 205,-416 178,-429 149,-439 120,-448 91,-455 61,-460 30,-463 0,-464 -30,-463 -61,-460 -91,-455 -120,-448 -149,-439 -178,-429 -205,-416 -232,-402 -258,-386 -282,-368 -306,-349 -328,-328 -349,-306 -368,-282 -386,-258
pier2_120     88/384                   : -297,603 -336,582 -373,559 -320,479 -258,386 -204,306 -184,319 -163,330 -205,416 -255,517
pier2_210     88/384                   : -603,-297 -582,-336 -559,-373 -479,-320 -386,-258 -306,-204 -319,-184 -330,-163 -416,-205 -517,-255
pier2_345     88/384                   : 545,-185 556,-149 565,-112 455,-91 361,-72 355,-95 348,-118 439,-149
b12_2         0/384       liquid      : 460,61 455,91 448,120 355,95 361,72 365,48
b12_8         0/384       liquid      : 402,232 386,258 368,282 349,306 328,328 306,349 282,368 258,386 232,402 205,416 178,429 149,439 120,448 95,355 118,348 141,340 163,330 184,319 204,306 224,292 243,277 260,260 277,243 292,224 306,204 319,184
b12_24        0/384       liquid      : 0,464 -30,463 -61,460 -91,455 -120,448 -149,439 -178,429 -205,416 -163,330 -141,340 -118,348 -95,355 -72,361 -48,365 -24,367 0,368
b12_33        0/384       liquid      : -258,386 -282,368 -306,349 -243,277 -224,292 -204,306
b12_41        0/384       liquid      : -416,205 -429,178 -439,149 -448,120 -455,91 -460,61 -463,30 -464,0 -368,0 -367,24 -365,48 -361,72 -355,95 -348,118 -340,141 -330,163
b12_52        0/384       liquid      : -448,-120 -439,-149 -429,-178 -416,-205 -330,-163 -340,-141 -348,-118 -355,-95
b12_57        0/384       liquid      : -386,-258 -368,-282 -349,-306 -328,-328 -306,-349 -282,-368 -258,-386 -204,-306 -224,-292 -243,-277 -260,-260 -277,-243 -292,-224 -306,-204
b12_69        0/384       liquid      : -91,-455 -61,-460 -30,-463 0,-464 30,-463 61,-460 91,-455 120,-448 149,-439 178,-429 205,-416 232,-402 258,-386 282,-368 306,-349 328,-328 349,-306 368,-282 386,-258 402,-232 416,-205 429,-178 439,-149 348,-118 340,-141 330,-163 319,-184 306,-204 292,-224 277,-243 260,-260 243,-277 224,-292 204,-306 184,-319 163,-330 141,-340 118,-348 95,-355 72,-361 48,-365 24,-367 0,-368 -24,-367 -48,-365 -72,-361
b12_93        0/384       liquid      : 455,-91 460,-61 365,-48 361,-72
spoke12_4     36/384                   : 448,120 439,149 429,178 416,205 402,232 319,184 330,163 340,141 348,118 355,95
spoke12_20    36/384                   : 120,448 91,455 61,460 30,463 0,464 0,368 24,367 48,365 72,361 95,355
spoke12_35    36/384                   : -306,349 -328,328 -349,306 -368,282 -386,258 -306,204 -292,224 -277,243 -260,260 -243,277
spoke12_48    36/384                   : -464,0 -463,-30 -460,-61 -455,-91 -448,-120 -355,-95 -361,-72 -365,-48 -367,-24 -368,0
spoke12_65    36/384                   : -205,-416 -178,-429 -149,-439 -120,-448 -91,-455 -72,-361 -95,-355 -118,-348 -141,-340 -163,-330
h1            48/384                   : -163,-330 -141,-340 -118,-348 -95,-355 -72,-361 -48,-365 -24,-367 0,-368 24,-367 48,-365 72,-361 95,-355 118,-348 141,-340 163,-330 184,-319 204,-306 224,-292 243,-277 260,-260 277,-243 292,-224 306,-204 319,-184 330,-163 340,-141 348,-118 355,-95 361,-72 365,-48 367,-24 368,0 367,24 365,48 361,72 355,95 348,118 340,141 330,163 319,184 306,204 292,224 277,243 260,260 243,277 224,292 204,306 184,319 163,330 141,340 118,348 95,355 72,361 48,365 24,367 0,368 -24,367 -48,365 -72,361 -95,355 -118,348 -141,340 -163,330 -184,319 -204,306 -224,292 -243,277 -260,260 -277,243 -292,224 -306,204 -213,142 -203,156 -192,169 -181,181 -169,192 -156,203 -142,213 -128,222 -113,230 -98,237 -82,242 -66,247 -50,251 -33,254 -17,255 0,256 17,255 33,254 50,251 66,247 82,242 98,237 113,230 128,222 142,213 156,203 169,192 181,181 192,169 203,156 213,142 222,128 230,113 237,98 242,82 247,66 251,50 254,33 255,17 256,0 255,-17 254,-33 251,-50 247,-66 242,-82 237,-98 230,-113 222,-128 213,-142 203,-156 192,-169 181,-181 169,-192 156,-203 142,-213 128,-222 113,-230 98,-237 82,-242 66,-247 50,-251 33,-254 17,-255 0,-256 -17,-255 -33,-254 -50,-251 -66,-247 -82,-242 -98,-237 -113,-230
g1            48/384                   : -330,163 -340,141 -348,118 -355,95 -361,72 -365,48 -367,24 -368,0 -367,-24 -365,-48 -361,-72 -355,-95 -348,-118 -340,-141 -330,-163 -319,-184 -306,-204 -292,-224 -277,-243 -260,-260 -243,-277 -224,-292 -204,-306 -142,-213 -156,-203 -169,-192 -181,-181 -192,-169 -203,-156 -213,-142 -222,-128 -230,-113 -237,-98 -242,-82 -247,-66 -251,-50 -254,-33 -255,-17 -256,0 -255,17 -254,33 -251,50 -247,66 -242,82 -237,98 -230,113
pier1_150     112/384                   : -386,258 -402,232 -416,205 -330,163 -230,113 -143,71 -139,80 -133,89 -213,142 -306,204
pier1_240     112/384                   : -258,-386 -232,-402 -205,-416 -163,-330 -113,-230 -71,-143 -80,-139 -89,-133 -142,-213 -204,-306
w0_4          24/384       liquid      : 247,66 242,82 237,98 230,113 222,128 213,142 203,156 192,169 181,181 169,192 156,203 142,213 128,222 113,230 98,237 82,242 66,247 50,251 33,254 17,255 0,256 -17,255 -33,254 -50,251 -66,247 -82,242 -98,237 -113,230 -128,222 -142,213 -156,203 -169,192 -181,181 -192,169 -203,156 -213,142 -133,89 -127,97 -120,105 -113,113 -105,120 -97,127 -89,133 -80,139 -71,143 -61,148 -51,152 -41,155 -31,157 -21,159 -10,160 0,160 10,160 21,159 31,157 41,155 51,152 61,148 71,143 80,139 89,133 97,127 105,120 113,113 120,105 127,97 133,89 139,80 143,71 148,61 152,51 155,41
w0_41         24/384       liquid      : -230,113 -237,98 -242,82 -247,66 -251,50 -254,33 -255,17 -256,0 -255,-17 -254,-33 -251,-50 -247,-66 -242,-82 -237,-98 -230,-113 -222,-128 -213,-142 -133,-89 -139,-80 -143,-71 -148,-61 -152,-51 -155,-41 -157,-31 -159,-21 -160,-10 -160,0 -160,10 -159,21 -157,31 -155,41 -152,51 -148,61 -143,71
w0_65         24/384       liquid      : -113,-230 -98,-237 -82,-242 -66,-247 -50,-251 -33,-254 -17,-255 0,-256 17,-255 33,-254 50,-251 66,-247 82,-242 98,-237 113,-230 128,-222 142,-213 156,-203 169,-192 181,-181 192,-169 203,-156 213,-142 222,-128 230,-113 237,-98 242,-82 247,-66 155,-41 152,-51 148,-61 143,-71 139,-80 133,-89 127,-97 120,-105 113,-113 105,-120 97,-127 89,-133 80,-139 71,-143 61,-148 51,-152 41,-155 31,-157 21,-159 10,-160 0,-160 -10,-160 -21,-159 -31,-157 -41,-155 -51,-152 -61,-148 -71,-143
spoke_p       60/384                   : -213,-142 -203,-156 -192,-169 -181,-181 -169,-192 -156,-203 -142,-213 -89,-133 -97,-127 -105,-120 -113,-113 -120,-105 -127,-97 -133,-89
br_w0         24/384       liquid      : 247,-66 251,-50 254,-33 255,-17 256,0 255,17 254,33 251,50 247,66 155,41 157,31 159,21 160,10 160,0 160,-10 159,-21 157,-31 155,-41
br_b12        0/384       liquid      : 460,-61 463,-30 464,0 463,30 460,61 365,48 367,24 368,0 367,-24 365,-48
br_b23        -24/384       liquid      : 666,-88 671,-44 672,0 671,44 666,88 571,75 575,38 576,0 575,-38 571,-75
br_moat       -64/384       liquid      : 872,-115 878,-58 880,0 878,58 872,115 777,102 782,51 784,0 782,-51 777,-102
plinth        72/512       sky         : 160,0 160,10 159,21 157,31 155,41 152,51 148,61 143,71 139,80 133,89 127,97 120,105 113,113 105,120 97,127 89,133 80,139 71,143 61,148 51,152 41,155 31,157 21,159 10,160 0,160 -10,160 -21,159 -31,157 -41,155 -51,152 -61,148 -71,143 -80,139 -89,133 -97,127 -105,120 -113,113 -120,105 -127,97 -133,89 -139,80 -143,71 -148,61 -152,51 -155,41 -157,31 -159,21 -160,10 -160,0 -160,-10 -159,-21 -157,-31 -155,-41 -152,-51 -148,-61 -143,-71 -139,-80 -133,-89 -127,-97 -120,-105 -113,-113 -105,-120 -97,-127 -89,-133 -80,-139 -71,-143 -61,-148 -51,-152 -41,-155 -31,-157 -21,-159 -10,-160 0,-160 10,-160 21,-159 31,-157 41,-155 51,-152 61,-148 71,-143 80,-139 89,-133 97,-127 105,-120 113,-113 120,-105 127,-97 133,-89 139,-80 143,-71 148,-61 152,-51 155,-41 157,-31 159,-21 160,-10
switch_nook   72/200                   : 32,-32 48,-32 48,32 32,32
landing       24/280                   : 850,-228 863,-172 872,-115 878,-58 880,0 878,58 872,115 863,172 850,228 960,257 960,240 960,144 960,80 960,64 960,-64 960,-80 960,-144 960,-240 960,-257
d_exit_alcove 24/152                   : 960,-64 976,-64 976,64 960,64
d_exit        24/24        door        : 976,-64 992,-64 992,64 976,64
exit_hall     24/152                   : 992,-64 1104,-64 1104,64 992,64
exit_room     24/168                   : 1168,-224 1360,-224 1424,-160 1424,-128 1424,-112 1424,-48 1424,-32 1424,32 1424,48 1424,112 1424,128 1424,160 1360,224 1168,224 1104,160 1104,64 1104,-64 1104,-160
exit_nook     24/152                   : 1424,-32 1440,-32 1440,32 1424,32
d_closet_n    24/24        door        : 960,144 976,144 976,240 960,240
d_closet_s    24/24        door        : 960,-240 976,-240 976,-144 960,-144
closet_n      24/152                   : 976,144 1072,144 1072,240 976,240
closet_s      24/152                   : 976,-240 1072,-240 1072,-144 976,-144
d_sluice      0/0         door        : 614,-800 665,-758 713,-713 701,-701 654,-746 604,-787
sluice        0/256                   : 573,-1162 648,-1122 720,-1078 789,-1028 855,-974 916,-916 974,-855 1028,-789 1078,-720 931,-622 838,-560 800,-614 758,-665 713,-713 665,-758 614,-800 560,-838 504,-873 446,-904 495,-1004
passage       0/128                   : -360,-1061 -290,-1082 -219,-1098 -146,-1110 -73,-1118 0,-1120 73,-1118 146,-1110 219,-1098 290,-1082 360,-1061 429,-1035 495,-1004 446,-904 386,-931 324,-955 261,-974 197,-989 132,-999 66,-1006 0,-1008 -66,-1006 -132,-999 -197,-989 -261,-974 -324,-955
d_bank        0/0         door        : -324,-955 -261,-974 -197,-989 -194,-973 -257,-958 -319,-939
grotto_door   -64/-64       liquid door : 175,-879 232,-865 288,-848 283,-833 228,-850 172,-863
grotto        -64/64        liquid secret : 129,-984 194,-973 257,-958 319,-939 380,-916 343,-828 288,-848 232,-865 175,-879 117,-888
* 0,1400 start (facing south)
* 0,1300 shotgun, 2 shell boxes
* -368,1344 secret 1: berserk (lion panel)
* 891,596 secret 2: soulsphere (arm's end)
* 244,-912 secret 3: backpack (behind the falls)
* 0,936 gallery: the reveal
* -918,183 stair, 156 down to 12
* -570,-743 bank; shotgunner
* -318,-769 E entrance spoke
* -416,-721 moat steps (way out of the moat)
* 588,-588 moat steps by the SE landing
* -443,-578 a3: 2 zombiemen, imp
* -68,-516 x2: demon (HMP+), 2 imps
* 221,-221 h1 cell 10: imp
* 309,41 h1 cell 0: shotgunner
* -41,309 h1 cell 3: demon
* -480,199 y2: 2 zombiemen
* -301,-81 g1: 2 imps
* -147,-147 P plinth spoke
* -301,81 h: health bonuses
* -480,-199 g: health bonuses
* 480,-199 b: shells
* 516,-68 e: medikit
* 443,578 c: overlook on the exit, bullets
* 722,-95 c
* -443,578 d: green armor (lit), 2 imps
* 279,673 d: stimpack
* -578,443 f: demon in a lit cell, shells
* -722,-95 f: stimpack
* 443,-578 b3: 2 imps
* 0,0 obelisk (landmark)
* 40,0 switch in the obelisk's east niche: bridge rises east
* 176,0 W1: ambush closets open
* 617,-704 SE landing
* 659,-752 a: sluice door
* 758,-865 chaingun; 3 zombiemen, shotgunner (UV)
* -259,-966 one-way door to the bank
* 1016,192 closet: 2 imps
* 1016,-192 closet: shotgunner (HMP+)
* 1380,0 exit switch
```

## Materials

| Area | Walls | Trim | Flats (floor / ceiling) | Reason |
|---|---|---|---|---|
| Vestibule, corridor, passage, exit hall (base) | `GSTONE1` | `SUPPORT3` round doors; `DOORTRAK` door tracks | `FLOOR7_2` / `CEIL5_1` | The palace's green-stone masonry: one material for the connective tissue. |
| Cistern wall above the gallery, stair, bank and landings (base) | `GSTONE1` (the gallery's door in `BIGDOOR2`) | `SUPPORT3` at every doorway in the wall; `MIDBARS3` rails on the gallery and stair edges | gallery, arm, stair treads, bank, landings `FLOOR7_2` / `CEIL5_1` | The same masonry as the rooms behind it: the cistern is built of it. Most-used wall texture. |
| Cistern wall where the moat touches it | `GSTVINE1` | `SUPPORT3` where it meets `GSTONE1` in one plane (at the ends of each niche) | moat `FWATER1` / `CEIL5_1` | The wet wall: vines grow where the water reaches. Same family, a variant, with a reason. |
| Outer ring district (a3 to e3, their piers) | `BSTONE2` (brown cobble) on the ring's faces and the piers | spokes are the trim (below) | ring `FLAT1_1` (brown cobble), pier tops `FLAT1_2`; water band B23 `FWATER1` / `CEIL5_1` | District 1: rough outer causeways. |
| Middle ring district (x2, y2, z2, their piers) | `STONE3` (mossy grey brick) | spokes | ring `FLAT5_4` (grey stone), pier tops `FLAT1_2`; water band B12 `FWATER1` / `CEIL5_1` | District 2: older, mossier masonry nearer the water's heart. |
| Inner ring district (g1, h1, their piers) | `MARBLE1` | spokes | ring `DEM1_5` (green marble), pier tops `DEM1_6`; water band w0 `FWATER1` / `CEIL5_1` | District 3: the sanctum ring, marble like the plinth. |
| Spokes (every crossing between rings, the entrance and sluice spokes) | `METAL` on every face | they are the trim | `FLOOR4_8` (steel plate) / `CEIL5_1` | Steel footbridges: the junction marks, in a material no ring uses, so they read as the maze's joints. |
| Plinth, obelisk, lectern | plinth faces `MARBLE3`; obelisk `MARBFAC3`; lectern `SW1MARB` on its west face, `MARBLE3` elsewhere; the shaft's rim (384 to 512) `MARBLE2` | `MARBLE3`'s own banding | plinth `DEM1_2` (pentagram) / `F_SKY1` (shaft); obelisk top `DEM1_6`; lectern `DEM1_6` | The goal and landmark: marble like the inner ring, with faces; the pentagram says where the labyrinth leads. |
| Bridge wedges | `METAL` faces (as the spokes) | - | `FLOOR4_8` once risen, `FWATER1` before (the flat changes with the rise; set the risen flat by the floor special's model or keep `FWATER1` if the builder can't, see **Build risks**) / `CEIL5_1` | Same steel as the spokes: the bridge is the biggest spoke. |
| East landing, ambush closets | `GSTONE1`; `EXITSTON` above the exit door; closet doors `GSTONE1` (flush) | `SUPPORT3`, `DOORTRAK` | `FLOOR7_2` / `CEIL5_1` | Base masonry; the exit sign is the landmark on the east wall. |
| Exit room | `GSTONE1` with `GSTSATYR` panels either side of the switch; `SW1GSTON` under `EXITSIGN` | `SUPPORT3` | `FLAT1_1` / `CEIL5_1` | Base masonry; the satyr panels hint at what is below. |
| South-east landing, sluice house | `PIPE2` (brown pipes); far wall `SFALL1` (the falls' source) | `SUPPORT3` at the sluice door | `FLAT1_3` (grating) / `CEIL1_2` | Signature area: the cistern's waterworks. |
| Falls grotto (secret) | `ROCK2` (mossy rock); its door's cistern face `SFALL1` | - | `FWATER1` (moat height) / `FLAT5_8` | A cave behind the falls; the door is the falls. |
| Secret closets (vestibule, arm) | `GSTONE1`; the doors `GSTLION` panels | - | `FLOOR7_2` / `CEIL5_1` | Base masonry; the lion panel is the map's secret language. |

## Secrets

1. **Behind the lion** (vestibule, west wall): the only `GSTLION` panel in the start room, set 8 back and shifted off the wall pattern (`SECRET_HINT`). Reward: berserk. (A first map's secret near the start, to teach the lion panel.)
2. **The arm's end** (north-east, 30 degrees): a `GSTLION` panel at the end of the gallery's east arm, the same language as secret 1. Reward: soulsphere.
3. **Behind the falls** (south-east, in the moat): the waterfall pours down the cistern wall at 277.5-292.5 degrees, lit 160 flickering against the moat's 96; its middle panel (`SFALL1` on a door, 281-289 degrees) opens on use. You reach it only by dropping into the moat, which the falls invite from the gallery. Reward: backpack and 4 shell boxes. Way out: back into the moat and up the steps beside the entrance spoke, 40 degrees west.

## Targets

From the build's table (DOOM II medians in brackets), and where each comes from in the plan.

| Target | Plan | Where it comes from |
|---|---|---|
| Distinct floor heights ≥ 15 [23] | about 30 | Moat -64, moat steps -40 and -16, outer water -24, outer ring 0, outer spokes 12, middle water 0, middle ring 24, middle spokes 36, inner water 24, inner ring 48, plinth spoke 60, plinth 72, lectern 104, piers 64/88/112, stair 12 to 156 (13), gallery 168, arm 176, closets. |
| Secrets ≥ 2 [4] | 3 | Lion panel, arm's end, behind the falls. |
| Light-effect sectors ≥ 3 [9] | 4 | Plinth (glow), sluice house (blink), falls grotto and the falls' wall strip (flicker), exit room (glow). |
| Deaf share (UV) ≥ 0.2 [0.42] | about 0.5 | The maze's monsters, the sluice house, the gallery zombiemen; awake: the imps that fight across the water, the closets. |
| Most-used wall texture 0.2–0.45 [0.3] | about 0.35-0.4 (`GSTONE1`) | The cistern wall round the galleries, stair, bank and landings, and the rooms behind it. Estimated from the plan: the cistern wall is about half the map's wall area, and the vine variant on its moat sections keeps `GSTONE1` under 0.45. If the build measures above 0.45, move the bank's back wall to `GSTVINE1` too (it touches the moat). |
| Rule-2 seams with a border ≥ 0.5 [0.31] | most | Every doorway in the cistern wall and the rooms is framed in `SUPPORT3`; `GSTONE1`/`GSTVINE1` meet only at niche ends, trimmed; the spokes are `METAL` and stand between every two ring materials; the rings' own faces change material only at a spoke or across water, which is not one plane. |
| Off-axis share ≥ 0.11 [0.23] | 0.89 (sketch) | Everything in the cistern is on circles and radii. It is far above id's range because the map is one round space; that is the shape, not walls turned to pass a check. |
| Axis-aligned share of rooms ≥ 128×128 ≤ 0.5 [0.39] | 0.06 (3/48, sketch) | Only the corridor, the exit hall and a secret closet are boxes. |
| Lowest ammo ratio near the route (UV) ≥ 1.2 [0.65] | well above | Shotgun and 2 shell boxes at the start, shells at the gallery and bank, shells and bullets in the payoffs (b, c, f), the chaingun and clips in the sluice house; the heaviest monster is a demon. Plan about 2.5 overall: a first map. |
| Excursion share [0.21] | about 0.15–0.25 | A few excursions: the sluice house and passage (about 270k units² of 3.5M), the gallery's east arm; the maze's false-path arcs (c3, d3, e3, b3, z2) count too where they are 512+ off the route. Upper bound from the sketch 0.27. |

The maze is not a box (its polar grid carries the off-axis share), so no target leans on the rest of the map.

**As built** (`python3 -m levels cistern_rings`), every target is met: distinct floor heights 24 (the plan's 30 counted the lectern and closet floors the build doesn't have; still above 15), secrets 3, light-effect sectors 4, deaf share 0.59, most-used wall texture 0.29 (`GSTONE1`), rule-2 seams with a border 0.85, off-axis share 0.89, axis-aligned share 0.02 (1 of 46: the vestibule secret), lowest ammo ratio near the route 4.80 (detour curve, leg 1), excursion share 0.15 (three excursions: the sluice house and passage 8%, the north loop with the armor 5%, the arm 2%). No build warnings. What stays, and why:

- Rule-1 slip `d_bank`/`passage`: the passage door's threshold (`FLOOR7_2`) against the passage's grating; a door threshold.
- Rule-2 seams: the two lion panels (`GSTLION` in `GSTONE1`) are the secret hints, meant to stand out; the pier stack at 345 degrees (outer pier `BSTONE2` on middle pier `STONE3`, the one place two piers meet end to end) changes material where the ring changes, as every pier does.
- Long-range hitscan peak 56/s on leg 1 (id median 0, 90th percentile 88.4, not flagged): the gallery zombiemen, the bank's and h1's shotgunners and the c3 shotgunner see long stretches of the open cistern. All are deaf, and the ones out on the rings face away from the gallery, as the Sightlines risk asks.
- The gallery fight is the map's heaviest: in every batch of fight runs it is where the damage lands and the bot dies (final runs: 88, 138 and 408 health lost there; deaths 0, 1 and 4, all on the gallery between the stair head and the arm; earlier batches 0-3 per seed in the same place), because from the gallery every awake imp in the cistern (the arm's 2, d3's 2, the stair's, a3's) and the stair-head zombiemen walking along the gallery engage at once, and the resource curve can't see ranged exposure across an open room. Called a bot problem: deaths come seconds apart in one spot (its crossfire weakness), the footage shows it trading pistol shots with imps across the cistern instead of stepping back into the door recess, and how many times it dies swings from 0 to 4 between batches with the same monsters. But it is the first place to watch in the user's play; if a person is hurt there too, make the arm's imps deaf and facing their secret (they'd fight when you go to the arm), and leave d3's imps as the reveal's fight the doc meant. Already eased: the b3, z2 and c3 monsters are deaf and face away from the gallery (the doc had them awake or facing it).
- Explore runs (seeds 1-3, no user play yet): exits at 0:51, 0:49, 0:50; walked 1.3x, 1.2x, 1.3x the critical path (8,620); saw 100% of the map. No stall inside the maze on any seed: each went from the bank (or out of the sluice house) to the plinth switch in about 10-18 s. The one long stretch on every seed is the whole opening up to the switch (0:00-0:39/0:40: the gallery, corridor, the sluice house and the south-east landing; seed 2 the passage too): every seed took the sluice house's lure before the maze. None of the doc's **Expected getting lost** spots (inner cell 8, the h1 long way round and the north loop, y2) showed, as expected for a bot that saw the whole maze from the gallery and remembers it exactly, the case the doc puts at "under a minute for a player who reads the automap". The user's play is still to come and is the real check of those spots.

## Build risks

- **The polar geometry.** About 110 sectors, most of them annular wedges with many vertices (h1 has about 150). Generate them in the module from one point function (`r`, `k × 3.75` degrees, rounded) exactly as the sketch does, and give every radial side the vertices of the radii it passes; a hand-copied list will drift by a unit somewhere and leave a T-junction.
- **Running jumps.** The maze holds only because inward gaps are 24 up and same-ring gaps are solid piers. `doom-test` should try straferunning inward across each water band (96 wide) and along a ring past a pier; if a gap is crossable, widen the band to 128 (radii move out by 32 a ring) rather than add rails.
- **Water you can step out of.** Each band's water is 24 below its outer ring by design; check in the build that no water arc touches two segments of its outer ring (the piers must cut the band inside their ring, as drawn), or wading becomes a way round a pier.
- **The bridge.** Four sectors on one tag with "raise floor to next higher floor" must stop at 48, 24, 0 and 0: check each against its neighbours (the w0 wedge also touches the plinth at 72 and must not rise to it). The risen flat: vanilla's raise-to-next-higher keeps the sector's flat, so the bridge stays `FWATER1` on top unless the builder sets it; a water-textured bridge is acceptable, a model-flat change is better.
- **Rails.** The gallery and stair edges are `SPECIAL_BETWEEN` bars (impassable, `MIDBARS3`) over a 232-unit drop: many short lines on the arc; they must not block the view down (bars, not a solid sill).
- **Doors on angled walls.** The sluice door (311 degrees), the passage's one-way door into the bank (255), the arm's secret (34) and the falls door (285) are on chords of the circle, not axis-aligned: hand-build them with `door()`. The gallery door and the exit door sit symmetric about 90 and 0 degrees, so they are axis-aligned.
- **The lectern switch** is the lower face of a 32-high block: set its y offset so the switch plate shows (`OVERRIDES`).
- **Sightlines.** The cistern is one open room 1984 across; check that no awake hitscanner can see the gallery door or the bank from more than 768 away, and the "nearest monster to the start" (the start room is closed, so it should pass).
- **The sky shaft** over the plinth (ceiling 512 against 384 round it) is the only sky; the shaft's rim is an upper wall, `MARBLE2`.
- **Automap.** The design relies on vanilla marking drawn lines as mapped; confirm in a port that the gallery view fills the automap before the player goes down.

## As built

What `levels/cistern_rings.py` does differently from the plan above, and why. The polar sectors come from one function, `point(r, k)`, as the polar-geometry risk asks (radii 160 to 1296, with 896, 1008, 1120 and 1296 added for the grotto, the doors in the rim, the passage and the sluice house).

- **The maze's corners (a maze break, fixed).** See **Piers**: the inner ring's piers now run out to 464 and the middle ring's at 120 and 210 out to 672, and spokes 9 and 16 sit one 3.75-degree step off the inner piers. Before that, a player who stepped from inner cell 8 onto spoke 16 and ran along the pier came round its outer corner onto g1, beside the plinth spoke: the doc's main **Expected getting lost** spot had a way past the pier.
- **The east landing and everything behind it stand at 24, not 0 (a maze break, fixed).** At 0, straferuns from c3 crossed the moat (96 wide, same height) onto the landing in 43 of 168 engine runs, reaching the exit door with no plinth and no bridge (c3 is reached by the north loop, off h1). At 24 none from the ring did (2 of 168 did from the top of the 345-degree pier, where the test placed them and no player can get). The risen bridge (0) is one step below the landing. The doc's own number predicted it: a same-height gap under about 150 is crossable running, and the moat in front of the landing is 96.
- **The switch is in a niche in the obelisk's east face, not on a lectern** (`switch_nook`, 64x128, you face west to press it). A switch picture must fill its wall (the build's style check): the shortest marble switch is 128 tall, and a lectern that tall east of the obelisk would hide the bridge from the plinth. The bridge is behind you when you press it; the static check still calls it `seen`. The obelisk is a chamfered square 96 across (64-wide faces) instead of an octagon 88 across, so the niche fits a face.
- **The bridge rises fast** (`S1_FLOOR_NEXT_FAST`, about 0.5 s, not 2 s), on water flats. The builder only gives lower textures to sectors that the fast raisers and the raise-and-change actions move (`doom2.FLOOR_RAISERS`); the slow "raise to next higher" (18) would leave the bridge's sides untextured as it rose. Raise-and-change would take the plinth's pentagram flat. The wedges stop at 48, 24, 0 and 0 (checked in the engine).
- **Lights are the doc's plus 32** on the rings, water and spokes (pads 192, the moat 112): at the doc's 104-176 the maze was near black from the gallery and the reveal didn't read. The order (brighter inward and on the way on) is the doc's.
- **Doors:** the gallery and exit doors are `BIGDOOR5` (wood; `BIGDOOR2` is grey metal, and the doc asked for wood). The sluice and passage doors sit on two-segment chords, which no `BIGDOOR` picture fits, so the sluice door is `WOODMET1` and the passage door plain `GSTONE1` both sides. The exit door has a 16-deep recess on the landing side (its wall is 256 tall) with `EXITSTON` above it and `SUPPORT3` either side.
- **Small changes:** the exit room is 144 tall, not 192 (the doc's 192 left no room for `EXITSIGN`, 16 tall, over a 128-tall switch); its floor is `FLOOR7_2`, as the hall's (no floor change without a height change). The entrance and sluice spokes are 8 above the stone (steel footbridges, and no texture change at one height). The passage floor is the sluice house's grating. The falls' strip is framed in `SUPPORT3` either side of the grotto door; `SFALL1` is on the door. Stair risers are `GSTONE1`; the niches' moat faces `GSTVINE1`. The corridor is 128 wide (the door's width), not 132.
- **Monsters:** see the gallery note in **Targets**. The b3 and z2 imps and the c3 shotgunner are deaf and face away from the gallery; the h1 imp at cell 10 faces 225 (it faced the start, behind the closed door).
- **Sound zones:** every line from the B12 band (water, spokes, the bridge wedge and the piers that cross it) to anything else is sound-blocking. A vanilla sound flood over the built WAD from the plinth reaches no sector of the outer two rings. `wake.py` from the gallery and the bank woke no deaf monster of the inner zone that faced away. From the plinth, within 2 s, the only outer-zone deaf monster facing away that moved was the x2 imp the test's pistol shot hits (it fires the way the player faces, south); over 10 s a b3 imp facing away moved too (cause not determined: fireballs from the inner ring's imps are the likely one). In an open cistern most monsters wake by sight anyway.
- **Automap.** Viewing the maze from the gallery does mark it: in ViZDoom (a ZDoom renderer) the automap after a full turn on the gallery shows every ring, spoke and pier below, and before it only the vestibule and corridor. Vanilla doom2.exe was not tested.
- **Running jumps, checked in the engine** (ViZDoom, Doom strict compatibility; vanilla inputs: run 50, straferun 50+40 and 50+50; each run tracked sector by sector, a crossing counting only through water): no inward crossing of any band away from a spoke (B23 a3/e3 to the middle ring, B12 x2/z2/y2 to the inner ring, w0 h1/g1 to the plinth: 1,350 runs; the 8 that reached the next ring in did so over a spoke's side, between segments that spoke already joins); none along a ring past any of the 10 piers (10,260 runs); none round the inner and middle piers' corners after the fix (1,700 runs); outward crossings work (B12 34 of 90, B23 32 of 90, w0 64 of 90).

## Blind play

The user's first play (UV, buddha, 2026-12-02, under Mesa's software renderer after a driver update broke OpenGL): exited at 3:08, walked 5.1x the critical path, saw the whole map, pressed L once, at 2:21 on the middle ring's south arc (x2), because they didn't know where they were on the circle. The three explore seeds stalled in the same place and exited in about 50 s. Verdict: "very unique", but strange: it didn't read as a maze, the water rules were unclear (which edges drop, why some steps up fail), it was disorienting, the fights across water felt odd, and the plinth switch and bridge ending were confusing or anticlimactic. The `doom-maze` skill took "walls look like walls", "landmarks need a facing" and "fights through the maze, not across it" from this play.
