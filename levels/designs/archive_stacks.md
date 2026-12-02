# The Archive (`archive_stacks`)

## Concept

**The palace archive above the cistern: a tall library hall whose bookcases make a maze you walk aisle by aisle, under a bronze lantern tower where the old hall meets a later wing turned on its own grid, to a domed reading room where the books open.**

- Plan: `linear`. A chain of four spaces along one line: the porter's lodge, the old stacks, the crossing under the tower, the new wing, and the reading room at the end. The maze is the two halls of stacks, crossed once.
- Theme: the archive of the palace whose cistern was MAP01: warm wood, books and tan brick after the green stone and water. The set is `LABRYNTH.WAD`, every map a maze of a different kind; this one is a **block maze**: each hall is one floor sector punched with bookcases 72 high (a head taller than the marine), under a ceiling 384 high.
- Difficulty: easy to medium, pistol start. Zombiemen, shotgunners, imps, demons, spectres in the darker wing, and the set's first hell knight in the reading room. Shotgun in the lodge; the chaingun and the computer area map in the old stacks' dead ends; the super shotgun on top of the tower (optional, in view). No keys.
- Slot: MAP02 of `LABRYNTH.WAD` (`levels/sets/labrynth.py`, after `cistern_rings`).

### The five pitches

All five are block mazes (one floor punched with solid blocks), on five plans, none of them MAP01's `ring-around-core`.

1. **The Archive** (`linear`). A library hall's bookcase stacks, a second hall of them turned on its own grid, and a domed reading room. Moves: the stacks are holes punched in one floor sector, as E2M2's crate stacks are in room_157 (`doom__E2M2`, 64-128 grid, aisles 128-256); the new wing is a whole room turned off the grid with its contents on the same turn, as E1M3's room_131 (`doom__E1M3`); a stair hooks round the lantern tower's core as E3M3's wedge steps curl round hazard_51 (`doom__E3M3`, room_130-137); the reading room is a polygon room. Route: the lodge's high window shows the hall above the bookcases (its windows, the tower's lit column far off) but not the aisles; you walk the old stacks, cross the court under the tower, walk the wing, and the reading room's lit arch shows over the wing's cases from the start of it. Gates: no keys; the maze, and a grille that drops behind you at the reading room. Set piece: the reading room, where four bookcases in its wall are doors and a hell knight waits behind the desk. Optional: the tower stair (an overlook over the wing, and the super shotgun), the stacks' long false paths, each with a payoff, three secrets.
2. **The Quarry Floor** (`descent`). An open quarry cut in benches round its pit, and the pit floor a block maze of uncut rock stumps under sky. Moves: terraces stepping down round a centre (`plutonia__MAP28` room_166-169, octagonal rings each 24 lower), blocks punched in one floor (`community__hellbnd__HELLBND_MAP19`), a free-drawn rim. Route: the bench road winds down the quarry wall, the stump maze in view below the whole way, to the adit out at the bottom. Gates: a drop off the last bench that can't be climbed back. Set piece: the bench road's last turn, with the maze's monsters waking below. Optional: the benches' spoil heaps and the quarry office.
3. **The Walled Garden** (`open`). The palace garden: a hedge maze filling a walled yard under sky, with three pavilions standing in it as islands, each holding a key for the next. Moves: courtyard, island, light-shapes (`community__zone300__ZONE300_MAP31`: 128-wide hedge corridors round a chamfered hall, lit floor bars as the only landmarks). Route: in through the garden gate, pavilion to pavilion, out by the far gate. Gates: three keys. Set piece: the glasshouse pavilion in the middle. Optional: the garden wall's walk.
4. **The Wine Cellars** (`tree`). A vaulted trunk gallery under the palace with three cellars off it, each a block maze of barrel racks, a different rack pattern per cellar. Moves: a trunk with branches (`doom__E2M6` room_6, an octagon with a corridor on every face, as the trunk's crossing), crate-packed rooms inside an outer ring (`tnt__MAP11` room_198 round the crate rooms). Route: down the trunk, into each cellar and back. Gates: a switch in each cellar lowers the next cellar's door. Set piece: the great tun cellar. Optional: the cooper's shop.
5. **The Columbarium** (`ascent`). A square tower of urn niches climbed floor by floor, each floor a small block maze of niche walls with the way up in a different corner. Moves: stair-wrap round a core (`doom__E3M3` room_130-137), nested rooms, a view down the tower's well. Route: up five floors to a bell loft. Gates: each floor's stair. Set piece: the bell loft. Optional: none.

**Why the Archive.** It is the clearest answer to what the user said about MAP01. A bookcase reads as a maze wall at a glance, from a game of DOOM or from any library: aisles between cases are passages, so the map reads as a maze the moment you walk into the hall, and there's one rule, the same everywhere: a bookcase is a wall. No water, no drops, no steps inside either hall. Its landmark sits at the joint between the two halls, not at the centre, so it gives direction as well as distance, and the two halls are told apart by their grid, their cases and their light. Fights happen in the aisles, round the stacks, where nothing can see over them. And the end is a place, not a mechanism: the reading room's arch is lit at the far end of the wing, and the exit door is straight across the room from it. It contrasts with MAP01 on every axis: a line, not a ring; wood and books, not stone and water; a maze you see only in part before you enter it, not one shown whole from a gallery; tight aisles, not an open cistern. Against the others: the Quarry is MAP01's "seen whole from above" again, and its benches bring back the question of which edges drop; the Garden has no good hedge texture in DOOM II (`ASHWALL6` and `ZIMMER*` read as rock or moss) and makes the whole map the maze, which doom-maze keeps for bonus slots; the Cellars repeat one maze three times and send the player back through the trunk each time; the Columbarium stacks its floors over one another, so the automap draws them on top of each other, the complaint players make most about mazes.

## Exemplars

| Map | Move and sectors | What it borrows, and what changes |
|---|---|---|
| `doom__E2M2` | crate maze: room_157 (floor 0, ceiling 128, 361 vertices) punched with 14 crate-stack holes on a 64-128 grid, aisles 128-256; room_84, the tall hall with four octagonal pillars south of it | The kind and the proportions: one floor sector per hall, stacks 64 thick on a 192 grid, aisles 128. Here the stacks are 72 high under a 384 ceiling, not solid to a 128 ceiling, so the hall's walls, its windows and the tower show above them, which E2M2's low ceiling never lets you see; E2M2's "maze you read by its walls" stays. |
| `doom__E1M3` | skewed-room: room_131, a square turned 45 degrees with a spiral of walls inside on the same turn | The new wing: a whole hall turned off the grid with its maze on the same turn, so the turn is the wing's identity. Turned by 26.6 degrees (a 2:1 lattice, so every vertex is a whole unit) instead of 45, and joined to the old hall at a wedge-shaped court rather than by a corridor. |
| `doom__E3M3` | stair-curved: room_130-137, 8-unit wedge steps curling 270 degrees round the kidney pool hazard_51 | The tower stair: wedge steps rising 16 round the lantern core, 330 degrees, to a railed top 152 above the court. Round a solid core instead of a pool, and railed, because its top looks over the stacks (see **Maze**). |
| `community__zone300__ZONE300_MAP31` | maze: 128-wide hedge corridors in a 2944x2560 rectangle; room_8, the chamfered start hall at its heart; light-shapes room_21-28 at junctions | Lit floor patches at junctions as the maze's marks, and a shaped home base: here the crossing, a court under the tower that both halls open onto, at their joint rather than in the middle. |

Mazes looked at (doom-maze step 1):

| Maze | Kind | How a player knows where they are | What sits at its dead ends |
|---|---|---|---|
| `doom__E2M2` (crate warehouse) | block | Barely: the low uniform ceiling hides everything beyond the next stack; only the warehouse's outer walls and the tall pillar hall south of it | Mostly nothing; a few crate-top steps up to ledges, one secret off the west wall |
| `doom__E2M6` (notched halls) | wall | Hardly at all: dark look-alike halls with 45-degree notches; the octagon hub room_6 is the one node | Doors on to further halls, some items; the oppressive feeling is the point |
| `community__zone300__ZONE300_MAP31` (hedge maze) | block | The chamfered start hall at its heart and lit floor bars at a few junctions; the outer wall you can always reach | The three keys and three corner doors, a secret off the north |
| `community__hellbnd__HELLBND_MAP19` (vast rectilinear labyrinth) | block | Landmarks round its edge: a round pillared hub with a cross of halls, a round arena, a walled sanctum | Small alcoves and items; the escape is out to the edge landmarks |
| `community__squadron__SQUADRON_MAP18` (octagon lattice, room_109-121) | cell | It is tiny (a 2x2 lattice of octagons about 200 across, every cell opening four ways), with the cross of corridors leaving it east and west and the lift pit beside it | Small square nubs capping the outer spokes, their ends lines with specials: closets and doors, so a dead end is where something comes at you |

Also looked at, for the other pitches: `plutonia__MAP28` (terraced octagonal rings stepping down to a slime pool), `tnt__MAP11` (crate-packed warehouse rooms inside a yard that runs round them).

## Route

Heights are floor/ceiling. North is +y. The old hall runs x 0-1152, y 0-896. The new wing is turned 26.6 degrees: its "along" axis U is (2, 1) (east-north-east, the way on) and its "across" axis V is (-1, 2), with every vertex on the lattice W(u, v) = (2160 + 60u - 60 - 30v, 64 + 30u - 30 + 60v) (one lattice step 67 long). Cells are named by column and row in each hall: (x, y) in the old hall, (a, b) in the wing (see **Maze**).

1. **Cistern stair and porter's lodge** (start). The stair comes up from the west out of the dark (cistern foot -64, three steps -48, -32, -16, all 64 deep; light 96 flickering at the foot, where bars close the way down: where you came from). The lodge is `chamfer(-640, 288, -64, 896, 96)`, 0/192, light 160, wood panelling. Start at (-544, 560) facing east. Straight ahead in the east wall is **the window** (y 576-704, sill 64, top 224): from eye height you see up through it into the hall, above the bookcases: the hall's far ceiling, the bright window bays high on its north wall (left), and 1600 units away the crossing's sky light and the bronze column of the lantern tower. You can't see the aisles (the sill and the stacks hide the floor), so the automap gets the hall's outline and nothing of the maze. To the right of the window, the hall door (`BIGDOOR5`, wood). The porter's desk (40 high) stands in the room; the shotgun and a box of shells lie on the floor beside it. No monster can see the start (the door is shut, the window looks over the stacks). Secret 1 is in the north wall. Leaving: the hall door (DR).
2. **The old stacks** (the maze's first district; see **Maze** for the graph). One floor sector 1088x896 at 0/384, light 128, punched with six bookcase stacks 72 high (`PANBOOK`), aisles 128 wide on a 192 grid, and a 64-thick screen of cases along its east side between the hall and the crossing, with one gap. The north wall carries five window bays (sills 160, sky above, light 224) over five of the six top-row cells; the other walls are plain tan brick. You enter at cell (0, 2) facing east. Lamp pools (light-only patches, 176) on the floor at five junctions; the **reading bay**, a 2x2 block of cells with no stacks in it (320x320), at the hall's middle under a flickering lamp (192). Encounter: placed and mostly deaf (see **Maze**): zombiemen and imps along the north loop, a shotgunner at (3, 3), the bay's demon and two imps (the hall's first highlight: a demon coming at you across the bay while imps throw from its corners), two zombiemen at (4, 0). Pickups in the dead ends: the computer area map (a), the chaingun (b), a medikit (c), a stimpack. Leaving: the gap at (5, 1), down 16 into the crossing. Visible: over the screen, the tower's column and the sky light of the crossing.
3. **The crossing** (home base, combat bowl). A skewed four-sided court between the old hall's east screen (x 1152) and the wing's west screen (the line from W(0, 0) = (2100, 34) to W(0, 14) = (1680, 874)), -16/512, open to the sky, light 192, tan brick walls (the north and south walls angled to meet the wing's corners). In it, at (1530, 420), the **lantern tower**: a round core 192 across (`BRONZE3`) rising to the sky, and wrapped round it a stair of ten wedge steps 112 wide, each 30 degrees and 16 up (-8 to 136), to a railed top landing (152) spanning the north-east 60 degrees. The straight line from the old hall's gap to the wing's gap runs through the tower, so the way across bends south round it, past the stair's lower steps. Encounter: two demons (one HMP+) on the court floor facing the old hall's gap, two imps (one UV) on the floor north of the tower: a fight round the tower, the map's one combat bowl, after the aisles. Pickups: a box of shells and a medikit at the stair foot; the super shotgun on the top landing, seen from the court floor as you round the tower toward the wing. Leaving: the wing's gap, up 16; or up the stair (excursion).
4. **The new wing** (the maze's second district). One floor sector 939x939 on the turned lattice, 0/384, light 112 (darker than the old hall: the wing's lamps are failing), punched with four stacks of plain closed cases (`PANCASE2`) and one bookcase pillar, aisles 134 wide on a 201 grid, behind a screen of cases with one gap. Its left-hand (V+) wall carries four window bays as the old hall's north wall does (left as you go on); its far end is the reading room's arch, lit 176 beyond, visible over the cases from the entrance. Lamp pools (152) at junctions, one blinking (2, 2); the goal cell (4, 3) glows 192 under the arch. Encounter: spectres (the wing's new monster, hard to see in its light) on the bottom row and in the middle; a demon and an imp round the bookcase pillar (the wing's highlight: a loop to circle); imps in the false paths; a zombieman at the top row's west end; a shotgunner at the goal cell, round the last bend. Pickups: a medikit and a box of shells at the dead end beside the arch (e), two boxes of shells at the goal cell, a stimpack, health bonuses. Leaving: the arch.
5. **The arch.** A short funnel along U from the wing's east wall to the reading room, 134 wide at the wing and 175 at the room, 201 long, 0/256, light 160, with the iron grille's slot at its wing end. From its mouth: **the reveal** of the reading room, 896 across, one 24-unit step down, the round desk under the bright oculus straight ahead, the hell knight standing behind it, and straight across the room, past the desk, the exit door under its `EXITSIGN`. Gate: walking off the arch into the room (a W1 line on its mouth) drops the grille behind you (W1 door close) and opens the four bookcase closets.
6. **The reading room** (the set piece). A 16-sided room, radius 448, centred (3273, 1371) on the wing's axis, -24/512, light 176, walls lined with books floor to ceiling (`PANBOOK`). In the middle the **reading desk**, a 16-sided island 224 across and 40 high, under the oculus (sky at 640, light 255 glowing). Four of the wall's sixteen faces are bookcase doors: the closets (two either side of the room's axis) hold two demons and two spectres (HMP+); the knight is deaf, facing the arch. The fight circles the desk: the knight throws across it, the demons come round both sides, and there is no going back. Pickups: none in the room (they were at the goal cell and the arch). Leaving: the exit door (DR) on the far face, on the axis.
7. **Exit room.** A small room along U, 175x215, -24/104, light 192 glowing, the exit switch (`SW1WOOD`) on its far wall under `EXITSIGN`.

## Constraints and Walk

Constraints (doom-fps):

1. From every cell of both halls, looking down any aisle it opens on, something above the cases says which way you face: the tower's column, a hall's window bays, its plain right-hand wall, the lodge's window wall or the reading room's arch.
2. No floor the player can reach is higher than 48 within 300 units of a bookcase, except behind rails: the cases stay walls.
3. Every fight in the maze is on the player's own aisle: no monster stands anywhere it can see over a case.
4. The route crosses each hall once and nothing sends the player back.
5. The exit door is in view from the arch mouth before the reading room's fight starts.

| # | Space | On arrival you see | New here | Choice | Fight: purpose, foothold, pattern, palette | Beat |
|---|---|---|---|---|---|---|
| 1 | Lodge | The window: the hall above the cases, its north windows, the tower's lit column far ahead; the hall door to the right | The set's second place: wood and books; the shotgun | - | - | 0 |
| 2 | Old hall, (0, 2) | An aisle east, cases 96 high both sides; above them the windows (left) and the tower | Bookcases as walls; lamp pools at junctions | North or east (east is the long false path to the catalogue) | - | 1 |
| 3 | North loop (0, 3)-(3, 4) | The aisle running east under the windows | Fodder round corners | Round the free-standing case either way | challenge; player ambushes (deaf, facing away); aisle fight; zombiemen + imps | 2 |
| 4 | Reading bay | The bay's lamp, a demon coming | The first open space in the maze | Out south (the way on) | challenge; monsters seen as you come round the case; small arena; demon + imps | 3 |
| 5 | East run (3, 0)-(5, 1) | The gap's lamp ahead, the crossing's sky light through it | The way on is the brighter cell | (4, 1) north to the lit dead end (c) | challenge; zombiemen facing away; aisle; one kind | 2 |
| 6 | Crossing | The tower and its stair, the court open to the sky; the super shotgun on the railed top as you round it | Sky, a combat bowl, the landmark close up | Up the tower or into the wing | challenge; demons facing the gap you come out of; combat bowl round the tower; demons + imps | 4 |
| 6a | Tower top (excursion) | Over the wing: its cases, aisles and the reading room's arch beyond | The look before the wing | - | - | 1 |
| 7 | Wing, (0, 1) | A darker hall on a new grid; the arch lit at its far end over the cases | The turned grid, spectres | South-east (the way on) or north (false path) | - | 1 |
| 8 | Bottom row and pillar loop | The long aisle east, a case pillar ahead | A loop round a pillar | Through the loop either side; on east to the dead end beside the arch | challenge; spectre and demon in the loop; circle the pillar; spectre + demon + imp | 3 |
| 9 | The hairpin (3, 2)-(1, 2) | The aisle leading back west, away from the arch | The way on leads away | (2, 3) north to the stub (s2) | punish; a spectre round the corner in the blinking light; aisle; one kind | 2 |
| 10 | Top row (1, 3)-(4, 4) | The left-hand windows, the arch's top over the cases ahead | - | - | challenge; zombieman facing away, shotgunner round the last bend; aisle; hitscan pair | 2 |
| 11 | Goal cell, arch | Two boxes of shells; the reading room through the arch | The reveal | - | - | 1 |
| 12 | Reading room | The desk under the oculus, the knight behind it, the exit door straight across | The books open; a hell knight; no way back | Round the desk left or right | kill (the peak); vista then commit; arena round a dead zone; knight + demons + spectres | 5 |
| 13 | Exit room | The exit switch | - | - | - | 0 |

Checks. Landmark: the tower is in the "you see" column of rows 1, 2, 5 and 6 (from the lodge, the hall, the gap, and close up), the last the closest; the reading room's arch takes over as the goal in rows 7, 10 and 11. Approach: the reading room is seen from the arch (row 11) before row 12; the crossing from the gap (row 5). Rhythm: starts at 0, peaks at 5 in the last third with a 0 after, no run of three 4+ beats; the pulse is the aisle fight (rows 3, 5, 10), the accents the bay, the crossing's bowl and the pillar loop. Teach, test, twist: the bookcase is a wall (rows 2-5), on a turned grid in poor light (rows 7-10), then the bookcases open (row 12). Choices: every maze row has one, both ways visible from the junction; the reading room is a commitment by design. Snags: none on the route; the stair's rails are on the stair, not the court. Restraint: no keys, no backtracking, no second open area besides the crossing and the reading room.

Codes:

- A bookcase face (`PANBOOK`, `PANCASE2`) is a maze wall: never climbable, never a door, until the reading room, where four of them open (the code broken once, as the set piece).
- Tan brick (`BRICK7`, `BRICK6`) is a hall's outer wall.
- Bright window bays high in a wall: the hall's left-hand side as you go on, in both halls.
- A lamp pool on the floor: a junction. A brighter or flickering lamp: the way on (the gap cell, the goal cell) or a space to fight in (the bay).
- A carved wooden face (`WOODGARG`) in a wall where a window or a plain panel should be: a secret door (MAP01's lion panel, the same carved-face language).
- `EXITSIGN` over a door: the exit.

## Parts

| Part | Spaces | Parti | Off-grid lines from | Typologies | Floor planes | Longest sightline, and its break | Grade |
|---|---|---|---|---|---|---|---|
| The lodge | cistern stair, lodge, window, hall door | a chamfered room looking through a high window at where it leads | chamfer: the porter's room as one shaped room | corridor (stair), intimate (lodge), overlook (window) | -64 to 0 by steps; 0 | lodge to the tower through the window, 2100, broken by the stacks below it (only the column shows) | advanced |
| The old stacks | old hall, stacks, bay, lamp pools, window bays | a reading hall packed with cases, one open bay at its heart | none: the stacks are a square grid on purpose (the old hall is the grid the wing turns from) | maze cells; one small arena (the bay) | 0; stacks 72 | the north row, 896, ended by the hall's east wall; the x3 column, 896 | advanced |
| The crossing | crossing, tower, stair | a wedge court where two grids meet, round a lantern tower | a second grid (the wing's west wall) and a centre (the tower) | combat bowl; connector (stair); overlook (top) | -16; steps -8 to 136; top 152 | gap to gap, 830, broken by the tower | expert |
| The new wing | wing, stacks, pillar, lamp pools, window bays | the old hall's later wing, built on its own turn | a second grid, 26.6 degrees | maze cells; loop round a pillar | 0; stacks 72 | the bottom row, 939; the top row, 737 | expert |
| The reading room | arch, rotunda, desk, closets, exit | a round room of books round a desk under the sky | a centre (the desk and oculus), on the wing's axis | funnel (arch), arena, refuge (exit room) | 0 (arch), -24, desk 16 | arch to exit door, 880, broken by the desk only below eye height (the door stays in view) | expert |

Connections: lodge to old hall by a door at (0, 2) and by sight only through the window at (0, 3); old hall to crossing through the screen gap at (5, 1), down 16 (two-way); crossing to wing through the screen gap at (0, 1), up 16; crossing to tower top by the stair (two-way; the top's radial edge drops 160 to the stair foot, one-way down); wing to reading room through the arch from (4, 3), one-way once the grille drops; reading room to exit room by a door on the opposite face. The lodge door and the hall gap sit on different walls and rows; the two screen gaps are offset south of the tower, so no line runs through the crossing. Loops: the bay and the north loop in the old hall, the pillar loop in the wing, the circle round the tower and round the desk. The reading room is the map's commitment (the grille), named in the concept.

Arenas and bowls: **the bay** (cover: the corners of the cases round it; middle ring: its four lamp-lit cells; dead zone: none, it's small; edge loop: round the bay's own perimeter). **The crossing** (cover island: the tower and its lower steps; middle ring: the court between the tower and the screens, 170-400 wide; dead zone: the tower; edge loop: right round the tower). **The reading room** (cover: the desk, 40 high: it stops demons and spectres, not the knight's fireballs; middle ring: the band between the desk and the wall, 336 wide; dead zone: the desk under the oculus; edge loop: round the wall, past the four closets).

## Excursions

**Choice: almost none beyond the maze's own false paths, and one excursion that belongs to the shape.** The map is a walk through one place, the archive, crossed once; the exploring is in the stacks, where each long false path ends in a payoff (see **Maze**), and doom-maze asks a maze map for one open space beside its maze, not more maze. Expected excursion share: about 0.05-0.1 (the build counts the stacks' false-path cells 512+ off the route, about 0.2M of 3.2M units of floor, plus the tower stair). The reading room is the open space, on the route.

1. **The tower stair.** *Job:* shows the maze from a side the route doesn't (from 152 above the court you look over the wing's cases at its aisles and the reading room's arch, and the automap draws most of the wing), and gives a weapon that changes the next fight (the super shotgun, for the reading room's knight). *Leaves the route:* in the crossing, at the stair foot on the tower's east side, which the route passes on its way to the wing. *Seen first:* the super shotgun on the railed top, in view from the court floor as you round the tower. *Opens:* nothing; the first step is 8 up. *Inside:* ten steps round the core, railed; nothing on them (no monster stands high enough to see over the cases). *Reward:* the super shotgun and the view. *Way back:* the stair, or off the top's radial edge (a 160 drop onto the stair foot).

## Maze

### Job, kind, scale, structure

- **Job: a different way to fight**, cell by cell, round the stacks (`SQUADRON_MAP18`'s job, in a block maze). The user found MAP01's fights odd because they were across water; here every fight in the maze happens on the aisle you are in, at the next corner, and the maze's look (a library) gives it a sense of place. Finding the way is the second thing it does: two halls of moderate size, the second harder.
- **Kind: block maze.** Each hall is one floor sector punched with stacks of bookcases (doom-maze's table: "many loops, cheap to build, read by its walls"). It is the kind the set hasn't used, and readable: a case is a wall at a glance. Cases are 72 high: 31 above eye height (41), 16 above the marine's head and three steps' worth above any step, so nobody sees over one and nobody climbs one; solid faces, never a gap or a ledge. They are kept that low, rather than solid to the ceiling as E2M2's crates are, so the hall above them shows from inside the aisles: facing a case 64 away its top is 26 degrees up, under the top of the screen (32), and the hall's walls, windows and tower show over it.
- **Scale: a section, the map's middle.** The old hall is 1088x896 (6x5 cells), the wing 939x939 on its turn (5x5 cells): together about E1M2's maze (2400x1000) in area, well under Hunted. Cells sit 192 apart in the old hall (aisles 128, cases 64 thick) and 201 apart in the wing (aisles 134, cases 67 thick). The bay is 320x320. The ceilings are 384, the cases 72: the hall above them is the map you see.
- **Structure: partial braid,** three loops and eight dead ends. Two loops sit on or beside the old hall's solution (the bay, and the north loop round a free-standing case) and one on the wing's solution (round a case pillar): rooms for fights to circle. Every dead end more than two cells from the solution has a payoff. A perfect maze would leave no fight room; a braid would hide that a path is wrong.
- **On the critical path**, because the map is the maze; the doom-maze rules are met with room to spare: seen in part before entering, the landmark in view over the cases down the aisles of both halls, a computer area map early in the first hall, and a solution of 26 cells, of which the first hall's is short.

### Rules that make the cases a maze

- **Every maze wall is a bookcase 72 high**: a solid face above eye height and head height, the same everywhere. There is no water, pit, step or ledge inside either hall; the floor of each hall is flat at 0. The only height changes are the 16-unit thresholds at the two screen gaps and the 24-unit step into the reading room, all outside the maze's cells.
- **No vantage over the cases.** The case tops are a walkway (72 high, 64-67 wide, joined at their posts), so nothing the player can stand on may let them reach one: no reachable floor above 48 within 300 units of a case, except the tower stair and top, whose outer edge is railed with impassable bars along its whole length. The tower top's outer edge is 130 from the wing's screen and 80 above its top, so the rails are not optional (see **Build risks**). The lodge window's sill is 64 high and the window bays' sills 160, both unreachable.
- **Corners.** In a block maze every floor cell joined to another is joined on purpose; the corner risk doom-maze names (sliding round a block's corner on to a passage beyond) is a walkway-maze risk. Here the danger is two stacks touching only at a corner, which would leave a zero-width gap and a T-junction for the builder: every stack is one connected run of 64-unit tiles, the posts at the grid points are kept wherever any case runs into them, and no two stacks meet at a point (the sketch draws each stack as one outline).
- **No floor under the maze.** There is no pit, pool or liquid anywhere in the map, so there is no second maze below this one and nothing to fall into; the only drop the player can take is off the tower's radial edge, on to its own stair foot in the crossing.

### The graph

Old hall, cells (x, y), x0-x5 west to east, y0-y4 south to north. `|` and `----` are bookcases, a gap is an open aisle, `=` a cell on the solution, `B` the reading bay (its four cells open into one 320x320 space, the post at its middle removed), letters the payoffs below, `E` the hall door from the lodge, `X` the gap to the crossing.

```text
        x0   x1   x2   x3   x4   x5 
      +----+----+----+----+----+----+
  y4  | s1 | .    .    .    .    .  |   north wall: windows over x0 x1 x3 x4 x5; gargoyle panel (secret 2) over x2
      +    +    +----+    +----+    +
  y3  | =    =    =    =  | b    .  |
      +    +----+----+    +----+----+
  y2  E =    .  | B    =B | .    c  |   E: the hall door from the lodge
      +----+    +    +    +    +----+
  y1  | .    .  | B    =B | .  | =  X   X: the gap in the east screen, down 16 into the crossing
      +    +----+----+    +    +    +
  y0  | .    .    a  | =    =    =  |
      +----+----+----+----+----+----+
```

The new wing, cells (a, b), a0-a4 along U (the way on), b0-b4 along V (b4 on the left as you go on). `X` the gap from the crossing, `R` the arch to the reading room.

```text
        a0   a1   a2   a3   a4 
      +----+----+----+----+----+
  b4  | d  | =    =    =    =  |   left-hand (v+) wall: windows over a1-a4; gargoyle panel (secret 3) over a0
      +    +    +----+----+    +
  b3  | .  | =  | .    s2 | =  R   R: the arch to the reading room
      +    +    +    +----+----+
  b2  | .  | =    =    =  | e  |
      +    +----+----+    +    +
  b1  X =    =  | .    =  | .  |   X: the gap in the west screen, up 16 from the crossing
      +----+    +    +    +    +
  b0  | s3   =    =    =    .  |   the post between a2 a3 / b0 b1 stays: a bookcase pillar (wstack5)
      +----+----+----+----+----+
```

The whole maze as one graph: the 55 cells, the crossing (a node joining the two gaps and the tower stair), and three terminal nodes: the lodge (entrance), the tower top (excursion) and the reading room (goal).

- **59 nodes, 61 edges, 3 loops**: the old hall's bay (the 4-cycle of its cells), the old hall's north loop ((1,3)-(1,4)-(2,4)-(3,4)-(3,3)-(2,3), round the free-standing case `ostack6`), and the wing's pillar loop ((2,0)-(3,0)-(3,1)-(2,1), round `wstack5`).
- **15 junctions**, all three-way, so **15 branches**: old hall (0,2), (0,3), (1,3), (3,3), (3,4), (3,2) and (3,1) in the bay, (4,0); wing (0,1), (1,0), (2,0), (3,0), (3,1), (2,2); the crossing.
- **11 terminations**: 8 dead ends (old (0,4), (2,0), (4,3), (5,2); wing (0,0), (0,4), (3,3), (4,2)) plus the entrance, the goal and the tower.
- Check: terminations = branches + 2 - 2 × loops = 15 + 2 - 6 = 11.
- **Solution: 26 cells and the crossing, about 5700 map units.** Old hall 11 cells, about 1950: (0,2), north to (0,3), east along y3 to (3,3), south through the bay (3,2), (3,1) to (3,0), east to (5,0), north to (5,1) and the gap. The crossing, about 950 round the south of the tower. The wing 15 cells, about 2800: (0,1), (1,1), south to (1,0), east along the bottom to (2,0), round the pillar (either side) to (3,1), (3,2), then **back west** along b2 to (1,2), north up a1 to (1,4), east along the top row to (4,4), and south into (4,3) under the arch. The wing's solution leads away from the arch twice (the hairpin west along b2, and the climb to the top row), and the tempting way straight at it, the bottom row, ends in the dead end beside it (e). Running it straight takes about 10 seconds.
- **Longest deviation: 6 cells**, the old hall's south-west path from the entrance cell: (1,2), (1,1), (0,1), (0,0), (1,0), (2,0) (a). The wing's longest are 3: west (0,2)-(0,4) (d) and east (4,0)-(4,2) (e).

Cells to sectors (the sketch's names; every hall cell is floor of its hall's one sector, with a lamp patch where listed):

| Cells | Floor sector | Light patch | Stacks round them |
|---|---|---|---|
| old (0,2) entrance, (1,2) | `old_hall` | - | `ostack1` (case between (0,1) and (0,2)), `ostack2` |
| old y3 run (0,3)-(3,3), (0,4) | `old_hall` | `o_lamp_03`, `o_lamp_13`, `o_lamp_33` | `ostack2` (case between (1,2) and (1,3)), `ostack3` (between (0,4) and (1,4)), `ostack6` (free-standing, between (2,3) and (2,4)), `ostack4` |
| old y4 run (1,4)-(5,4), (5,3), (4,3) b | `old_hall` | `o_lamp_34` | `ostack3`, `ostack6`, `ostack4` (cases round (4,3), and the east screen north of the gap) |
| old bay (2,1), (3,1), (2,2), (3,2) | `old_hall` | `o_bay_lamp` | `ostack2` (west and south sides), `ostack4` (east side) |
| old south-west path (1,1), (0,1), (0,0), (1,0), (2,0) a | `old_hall` | - | `ostack1`, `ostack2` |
| old east run (3,0), (4,0), (5,0), (5,1) X | `old_hall` | `o_lamp_40`, `o_gap_lamp` | `ostack2` (case between (2,0) and (3,0)), `ostack4`, `ostack5` (east screen south of the gap) |
| old east false path (4,1), (4,2), (5,2) c | `old_hall` | `o_lamp_52` | `ostack4` |
| crossing | `crossing` | - | the screens `ostack4`, `ostack5` (west), `wstack1`, `wstack2` (east); the tower `step0`-`step9`, `tower_top`, `tower_core` |
| wing (0,1) entrance, (1,1), (0,0) | `wing` | `w_lamp_01` | `wstack1` (screen south of the gap and the case between (0,0) and (0,1)), `wstack3` |
| wing bottom row (1,0)-(4,0) and pillar loop (2,1), (3,1) | `wing` | `w_lamp_10`, `w_lamp_31` | `wstack5` (the pillar), `wstack3`, `wstack4` |
| wing east false path (4,1), (4,2) e | `wing` | - | `wstack4` |
| wing hairpin b2 (3,2), (2,2), (1,2), and (2,3), (3,3) | `wing` | `w_lamp_22` | `wstack3`, `wstack4` |
| wing west false path (0,2), (0,3), (0,4) d | `wing` | - | `wstack2` (screen north of the gap), `wstack3` |
| wing a1 column (1,3), (1,4) and top row (2,4)-(4,4), (4,3) R | `wing` | `w_goal_lamp` | `wstack3`, `wstack4` |

### Dead ends, payoffs and checkpoints

| at | dead end (cells from the solution) | payoff |
|---|---|---|
| a | old (2,0), 6 | **the computer area map** ("the catalogue") and a box of shells: the first long false path pays with the map of everything else |
| b | old (4,3), 5 (from (3,3) by the north loop) | **the chaingun** and a box of bullets, guarded by a zombieman (HMP+) at (5,3) and an imp at (4,4) |
| c | old (5,2), 3 | an ambush you see coming: a demon standing in a lit lamp pool (192) at the end, facing you, a medikit behind it |
| s1 | old (0,4), 1 | a stimpack, seen from (0,3) |
| d | wing (0,4), 3 | a carved face (`WOODGARG`) in the left-hand wall where a window should be: secret 3 (backpack, shells); health bonuses on the floor |
| e | wing (4,2), 3 (from (3,0)) | a medikit and a box of shells, in the cell beside the goal: the arch's top shows over the case between them |
| s2 | wing (3,3), 2 | a stimpack |
| s3 | wing (0,0), 1 | an imp facing out, seen from (1,0) |

**Checkpoints:** none. No keys and no switches: the two gaps and the arch are open, so the halls are one maze in two districts, solved in order because they are in a line.

### Wayfinding

- **Landmark: the lantern tower** in the crossing, at the joint of the two halls, not the middle of either: a bronze column 192 across rising into the sky light, seen over the cases from both halls (the cases are 72, the halls' ceilings 384, the column rises to the crossing's sky at 512): from any cell, look down an aisle toward the crossing. In the old hall it is always east, in the wing always behind you; so it says which way you face as well as how far you've come. Unlike MAP01's obelisk it doesn't need a face per side.
- **The halls' own walls** tell the rest: in both halls the window bays (sky, light 224) are high on the left-hand wall as you go on and the right-hand wall is plain brick; the old hall's far end is the crossing's light, its near end the lodge's window wall; the wing's far end is the reading room's lit arch.
- **Home base: the crossing**, the one shaped open space, which both halls open on to, under the sky.
- **Districts: two.** The old stacks: bookcases (`PANBOOK`, `PANCASE1` ends) on the square grid, floor `FLAT5_1`, light 128 with lamps 176. The new wing: closed cases (`PANCASE2`, `PANBORD1` ends) on the turned grid, floor `FLAT5_2`, light 112 with lamps 152. Inside each, sameness is the maze; between them, the grid's angle alone tells you where you are.
- **Junction marks:** a lamp pool, a light-only patch 96 across on the floor (light 176 in the old hall, 152 in the wing), at five junctions of the old hall and three of the wing, and at the bay. The ends of the cases (`PANCASE1`, `PANBORD1`) mark where an aisle turns.
- **Light as a tell:** the way on is brighter: the old hall's gap cell (192) shows the crossing's sky beyond; the wing's goal cell (192) is under the arch, and the arch is lit. Dead ends are at the hall's light, except the lit ambush (c), which is an enticement on purpose. The wing is darker than the old hall, for the spectres, but nothing is dark enough to need the light-amp visor, and there is none.
- **The automap:** every case and wall draws (no `ML_DONTDRAW`). The lodge window gives the hall's outline and the window bays, not the aisles. The computer area map at (a) draws the rest for a player who took the first false path. The tower top draws most of the wing's cases. Nothing is pre-mapped.
- **Sound as a cue:** no required switch. The reading room's grille and its closets are heard and seen together.
- **A look before entering:** the lodge window (the old hall's shape and its landmark, not its maze) and the tower top (most of the wing).

### Escape hatch, and crossing once

- **Escape:** the computer area map in the old hall's first false path, and the crossing for the wing: it is one cell from the wing's entrance, under the sky, and the tower shows the way back to it from every wing cell. A player lost in the old hall can always see the lodge's window wall (west) and the crossing's light (east) above the cases.
- **Crossed once:** lodge, old hall, crossing, wing, reading room, in a line. Nothing later sends the player back: no keys, and the grille closes the wing behind them.

### Monsters in the maze

Placed, mostly deaf, facing the way the player arrives, each on an aisle where you meet it round a corner. UV; * marks HMP and UV only; easy keeps about 40%.

| where | monsters | role |
|---|---|---|
| old (0,3) | zombieman (deaf, facing south toward the entrance) | the first shot: fodder |
| old y4 (1,4), (2,4) | 2 imps (deaf, facing west) | the north loop's harassers |
| old (3,3) | shotgunner* (deaf, facing west down y3, 576 of aisle) | the hall's one hitscanner on the solution |
| old (0,1) | imp (deaf, facing north) | the south-west path |
| old bay | demon (deaf, facing north toward (3,3)), 2 imps (deaf) in its south corners | the bay fight: a meat shield crossing the bay with imps behind it |
| old (5,3), (4,4) | zombieman* (deaf, facing north), imp | guard the chaingun (b) |
| old (5,2) | demon in the lit pool, facing west | the ambush you see coming (c) |
| old (4,0) | 2 zombiemen (deaf, facing west) | the east run |
| crossing | 2 demons (one *; deaf) facing the old hall's gap, 2 imps (one UV; awake) north of the tower | the combat bowl round the tower |
| wing (0,0) | imp facing east | the stub (s3) |
| wing (1,0) | spectre (deaf, facing north toward (1,1)) | the first spectre, at the turn south |
| wing pillar loop | demon (deaf), imp (awake) | the wing's loop fight round the pillar |
| wing (0,3) | imp (deaf, facing south) | the west false path |
| wing (2,2) | spectre (deaf, facing east), under the blinking lamp | the hairpin |
| wing (1,4) | zombieman (deaf, facing south) | the top row's west end |
| wing (4,3) | shotgunner* (deaf, facing north) | round the last bend, beside the shells |

- **Width against the largest monster:** the largest in the maze are demons and spectres (radius 30, they need 92): every aisle is 128 (old) or 134 (wing) and both screen gaps are 128-134, so they go everywhere a player can. Nothing wider is in the maze; the hell knight (needs 80) is in the reading room.
- **No pathfinding needed:** monsters wake and come straight at you; a stack between you stops them, which is what the aisles are for. The crossing's demons can come through the old hall's gap after you.
- **Sight over the cases:** every monster's eye is below 72 (a hell knight's is about 48, an imp's 42; an imp on the crossing's floor, -16, sees from 26): no monster sees over a case, and none stands on the tower stair, the only floor high enough to.
- **Sound zones:** `SOUND_BETWEEN` on the old hall's east screen and its gap (old hall against the crossing), on the wing's west screen and its gap (crossing against the wing), and across the arch (wing against the reading room); the lodge's door is shut. A shot in the old hall doesn't wake the crossing, and so on. Check with `scripts/tools/wake.py` from (0,2), the crossing and (0,1).
- **Hitscan range:** the long straight runs are the old hall's y4 row (896) and x3 column (896) and the wing's bottom row (939) and a0 column (737); no hitscanner stands at the end of any of them. The shotgunner at old (3,3) sees 576 down y3; the wing's zombieman at (1,4) faces south, off the top row.
- **Health** in the dead ends (c, e, s1, s2, d), at the crossing's stair foot, and the soulsphere in secret 2.

### Expected getting lost

- **Old hall, the first choice at (0,2):** east is the long south-west path (6 cells) to the computer map (a): 20-40 s, ending with the map in hand.
- **Old hall, the north row:** from (3,4), east along y4 to the chaingun (b): 15-30 s; then back to (3,3) and down through the bay.
- **Old hall, the east false path** from (4,0) north to the lit demon (c): 10-20 s, one cell from the gap.
- **Wing, the bottom row:** straight at the arch along the bottom, round the pillar, on to (4,0) and the dead end beside the arch (e): 20-40 s. This is the wing's main place to be lost.
- **Wing, the hairpin:** from (3,1) the way on goes north and then back west along b2, away from the arch; players avoid it: 20-60 s, with the spectre at (2,2).
- **Wing, the west false path** from (0,1) north to (0,4) (d): 10-20 s.
- Total first-play time in the halls: 3-5 minutes with the fights; under 2 for a player with the computer map or who climbed the tower. Stalls in the lodge, the crossing or the reading room mean a cue is missing.

## Sketch

Drawn by `python3 scripts/tools/sketch.py levels/designs/archive_stacks.md`: no crossings; off-axis share of line length 0.54; 8 of 26 larger spaces axis-aligned (the cistern foot, the lodge and old-hall secret closets, the old hall's floor, three of its six stacks, and the bay's lamp patch). The old hall's stacks are traced from its maze on a 64-unit tile grid (cells 2x2 tiles, cases 1 tile, posts kept wherever a case runs into them); the wing's the same on the turned lattice W(u, v) (one tile is one lattice step, 67 long), so all its vertices are whole units on the 2:1 line. Stacks that touch a hall's edge are separate sectors beside its floor; the rest are holes in it. The tower's steps and top are wedges between radii 96 and 208 round (1530, 420), every 15 degrees; together they are one 24-sided hole in the crossing, and the core is the 24-gon inside them. The reading room is a 16-gon of radius 448 turned so a face meets the arch square-on, its closets and exit door built out from its faces along their normals. Every vertex one outline shares with another's edge is in both outlines.

**As built:** the block below is rewritten from `levels/archive_stacks.py` (`sketch.py --from-module`) and drawn from it, so it is the map, no longer the plan as approved. The approved plan is in no commit (this doc was untracked when the build began); the changes from it are listed under **As built** at the end.

```sketch
# name        floor/ceil  tags        : outline (map units), generated from levels/archive_stacks.py
cistern_below -96/96                    : -1088,496 -960,496 -960,688 -1088,688
cistern_foot  -64/96                    : -960,496 -832,496 -832,688 -960,688
cstair1       -48/160                   : -832,528 -768,528 -768,656 -832,656
cstair2       -32/160                   : -768,528 -704,528 -704,656 -768,656
cstair3       -16/160                   : -704,528 -640,528 -640,656 -704,656
lodge         0/192                   : -544,288 -160,288 -64,384 -64,800 -160,896 -256,896 -448,896 -544,896 -640,800 -640,384
lodge_desk    40/192                   : -352,640 -256,640 -256,768 -352,768
d_lodge_secret 0/0         door        : -416,896 -288,896 -288,912 -416,912
lodge_secret  0/128       secret      : -448,912 -256,912 -256,1040 -448,1040
lodge_window  64/224                   : -64,576 0,576 0,704 -64,704
d_hall_alcove 0/128                   : -64,384 -40,384 -40,512 -64,512
d_hall        0/0         door        : -40,384 -24,384 -24,512 -40,512
d_hall_far    0/128                   : -24,384 0,384 0,512 -24,512
old_hall      0/384                   : 768,128 704,128 704,768 960,768 960,704 768,704 768,576 1088,576 1088,896 544,896 352,896 192,896 192,704 128,704 128,896 0,896 0,384 192,384 192,320 0,320 0,0 512,0 512,128 128,128 128,192 320,192 320,512 128,512 128,576 576,576 576,512 384,512 384,192 576,192 576,0 1088,0 1088,320 960,320 960,128 896,128 896,384 1088,384 1088,512 768,512
o_gap         0/384                   : 1088,192 1152,192 1152,320 1088,320
o_screen_s    72/384                   : 1088,0 1152,0 1152,192 1088,192
o_screen_n    72/384                   : 1152,896 1088,896 1088,320 1152,320
ostack1       72/384                   : 384,512 576,512 576,576 128,576 128,512 320,512 320,192 128,192 128,128 512,128 512,0 576,0 576,192 384,192
ostack2       72/384                   : 1088,512 1088,576 768,576 768,704 960,704 960,768 704,768 704,128 768,128 768,512
ostack3       72/384                   : 960,320 1088,320 1088,384 896,384 896,128 960,128
ostack4       72/384                   : 192,320 192,384 0,384 0,320
ostack5       72/384                   : 128,704 192,704 192,896 128,896
ostack6       72/384                   : 576,704 576,768 320,768 320,704
wing          0/384                   : 3000,484 2760,964 2640,904 2820,544 2760,514 2580,874 2400,784 2370,844 2550,934 2490,1054 2190,904 2280,724 2220,694 2100,934 2520,1144 2610,964 2730,1024 2655,1174 2580,1324 1920,994 2160,514 2520,694 2550,634 2370,544 2460,364 2400,334 2310,514 2130,424 1860,964 1740,904 2070,244 2250,334 2280,274 2100,184 2160,64
w_gap         0/384                   : 2010,214 2070,244 2010,364 1950,334
w_screen_s    72/384                   : 2070,244 2010,214 2100,34 2160,64
w_screen_n    72/384                   : 1740,904 1680,874 1950,334 2010,364
wstack1       72/384                   : 2280,274 2250,334 2070,244 2100,184
wstack2       72/384                   : 2580,424 2640,454 2610,514 2550,484
wstack3       72/384                   : 2400,334 2460,364 2370,544 2550,634 2520,694 2160,514 1920,994 1860,964 2130,424 2310,514
wstack4       72/384                   : 2640,904 2760,964 2745,994 2730,1024 2610,964 2520,1144 2100,934 2220,694 2280,724 2190,904 2490,1054 2550,934 2370,844 2400,784 2580,874 2760,514 2820,544
o_lamp_03     0/384                   : 16,592 112,592 112,688 16,688
o_lamp_13     0/384                   : 208,592 304,592 304,688 208,688
o_lamp_33     0/384                   : 592,592 688,592 688,688 592,688
o_lamp_34     0/384                   : 592,784 688,784 688,880 592,880
o_lamp_40     0/384                   : 784,16 880,16 880,112 784,112
o_gap_lamp    0/384                   : 976,208 1072,208 1072,304 976,304
o_lamp_52     0/384                   : 976,400 1072,400 1072,496 976,496
o_bay_lamp    0/384                   : 416,224 672,224 672,480 416,480
w_lamp_01     0/384                   : 2085,289 2145,319 2115,379 2055,349
w_lamp_10     0/384                   : 2355,199 2415,229 2385,289 2325,259
w_lamp_31     0/384                   : 2625,559 2685,589 2655,649 2595,619
w_lamp_22     0/384                   : 2355,649 2415,679 2385,739 2325,709
w_goal_lamp   0/384                   : 2625,1009 2685,1039 2655,1099 2595,1069
o_window0     160/448       sky         : 0,896 128,896 128,960 0,960
o_window1     160/448       sky         : 192,896 320,896 320,960 192,960
o_window3     160/448       sky         : 576,896 704,896 704,960 576,960
o_window4     160/448       sky         : 768,896 896,896 896,960 768,960
o_window5     160/448       sky         : 960,896 1088,896 1088,960 960,960
w_window1     160/448       sky         : 1920,994 2040,1054 2010,1114 1890,1054
w_window2     160/448       sky         : 2100,1084 2220,1144 2190,1204 2070,1144
w_window3     160/448       sky         : 2280,1174 2400,1234 2370,1294 2250,1234
w_window4     160/448       sky         : 2460,1264 2580,1324 2550,1384 2430,1324
d_old_secret  0/0         door        : 384,896 512,896 512,912 384,912
old_secret    0/128       secret      : 384,912 512,912 512,1040 384,1040
d_wing_secret 0/0         door        : 1770,919 1830,949 1815,979 1755,949
wing_secret   0/128       secret      : 1725,934 1845,994 1785,1114 1665,1054
crossing      -16/512       sky         : 1152,0 2100,34 2010,214 1950,334 1680,874 1152,896 1152,320 1152,192
step0         -8/512       sky         : 1710,524 1731,474 1738,420 1626,420 1623,445 1613,468
step1         8/512       sky         : 1738,420 1731,366 1710,316 1613,372 1623,395 1626,420
step2         24/512       sky         : 1710,316 1677,273 1634,240 1578,337 1598,352 1613,372
step3         40/512       sky         : 1634,240 1584,219 1530,212 1530,324 1555,327 1578,337
step4         56/512       sky         : 1530,212 1476,219 1426,240 1482,337 1505,327 1530,324
step5         72/512       sky         : 1426,240 1383,273 1350,316 1447,372 1462,352 1482,337
step6         88/512       sky         : 1350,316 1329,366 1322,420 1434,420 1437,395 1447,372
step7         104/512       sky         : 1322,420 1329,474 1350,524 1447,468 1437,445 1434,420
step8         120/512       sky         : 1350,524 1383,567 1426,600 1482,503 1462,488 1447,468
step9         136/512       sky         : 1426,600 1476,621 1530,628 1530,516 1505,513 1482,503
tower_top     152/512       sky         : 1530,628 1584,621 1634,600 1677,567 1710,524 1613,468 1598,488 1578,503 1555,513 1530,516
d_grille      0/256                   : 2730,1024 2760,1039 2700,1159 2670,1144
arch          0/256                   : 2760,1039 2919,1096 2841,1253 2700,1159
rotunda       -24/512                   : 2919,1096 3051,982 3217,927 3391,939 3548,1017 3662,1149 3717,1315 3705,1489 3694,1510 3637,1624 3627,1646 3495,1760 3329,1815 3155,1803 2998,1725 2884,1593 2829,1427 2841,1253
desk          16/640       sky         : 3185,1302 3218,1274 3259,1260 3303,1263 3342,1283 3370,1316 3384,1357 3381,1401 3361,1440 3328,1468 3287,1482 3243,1479 3204,1459 3176,1426 3162,1385 3165,1341
d_closet_n1   -24/-24       door        : 3329,1815 3328,1831 3154,1819 3155,1803
closet_n1     -24/104                   : 3328,1831 3320,1943 3146,1931 3154,1819
d_closet_n2   -24/-24       door        : 2998,1725 2986,1735 2872,1603 2884,1593
closet_n2     -24/104                   : 2986,1735 2901,1809 2787,1677 2872,1603
d_closet_s1   -24/-24       door        : 3217,927 3218,911 3392,923 3391,939
closet_s1     -24/104                   : 3218,911 3226,799 3400,811 3392,923
d_closet_s2   -24/-24       door        : 3548,1017 3560,1007 3674,1139 3662,1149
closet_s2     -24/104                   : 3560,1007 3645,933 3759,1065 3674,1139
ex_lintel     -24/120                   : 3694,1510 3637,1624 3652,1631 3666,1603 3694,1545 3709,1517
ex_alcove     -24/104                   : 3709,1517 3694,1545 3666,1603 3652,1631 3666,1639 3723,1524
d_exit        -24/-24       door        : 3723,1524 3666,1639 3680,1646 3737,1531
ex_far        -24/104                   : 3737,1531 3680,1646 3695,1653 3752,1538
exit_room     -24/120                   : 3762,1517 3752,1538 3695,1653 3684,1674 3842,1753 3859,1717 3866,1702 3895,1645 3902,1631 3920,1595
exit_nook     -24/104                   : 3895,1645 3866,1702 3881,1710 3909,1652
* -544,640 start (facing east: the window over the hall ahead, the hall door to the right)
* -304,592 shotgun, box of shells
* -352,976 secret 1: green armor (gargoyle panel)
* -32,640 window: sill 64, the hall above the stacks
* -32,448 hall door
* -912,592 bars: the stair down to the cistern
* -760,592 cistern stair (from MAP01)
* 64,448 maze entrance (0,2)
* 64,640 zombieman (deaf, facing S)
* 256,832 imp (deaf, facing W)
* 448,816 imp (deaf, facing W)
* 640,640 shotgunner* (deaf, facing W)
* 480,416 bay: demon (deaf, facing N), 2 imps
* 64,256 imp (deaf, facing N)
* 448,64 a: computer area map, shells
* 64,832 stimpack
* 832,640 b: chaingun, bullets
* 1024,640 zombieman* (deaf, facing N)
* 832,832 imp
* 1024,448 c: demon in a lamp pool (facing W), medikit
* 832,64 2 zombiemen (deaf, facing W)
* 1024,256 gap to the crossing; shells
* 448,976 secret 2: soulsphere (gargoyle panel, no window)
* 1300,110 crossing: demon (deaf, facing W)
* 1760,160 demon* (deaf, facing W)
* 1260,760 imp
* 1800,640 imp*
* 1600,330 tower core (bronze lantern)
* 1606,552 tower top 152: super shotgun; railed overlook
* 1677,459 stair foot (step0)
* 2100,334 wing entrance (0,1)
* 2370,244 spectre (deaf, facing N)
* 2535,439 pillar loop: demon, imp
* 2190,154 imp (facing E)
* 1920,694 imp (deaf, facing S)
* 1830,874 d: gargoyle panel (secret 3), health bonuses
* 2370,694 spectre (deaf, facing E)
* 2460,964 stimpack
* 2010,964 zombieman (deaf, facing S)
* 2730,874 e: medikit, shells; the arch over the stack
* 2640,1054 shotgunner* (deaf, facing N); 2 shell boxes
* 1740,1054 secret 3: backpack
* 2730,1100 arch grille: a bronze gate, open; shuts behind you, opens again after 30 s
* 2825,1146 W1 across the arch, 60 short of its mouth: the grille shuts
* 2880,1175 W1 on the arch mouth: the four closets open
* 3433,1451 hell knight (deaf, facing the arch)
* 3273,1371 reading desk under the oculus
* 3237,1890 closet: demon
* 2881,1712 closet: spectre*
* 3309,852 closet: demon
* 3665,1030 closet: spectre*
* 3702,1585 exit door (BIGDOOR5 under EXITSIGN)
* 3895,1681 exit switch (SW1WOOD under EXITSIGN)
* 1786,465 stair foot: box of shells, medikit
```

## Materials

| Area | Walls | Trim | Flats (floor / ceiling) | Reason |
|---|---|---|---|---|
| Cistern stair and foot | `BRICK7` | - | `FLAT5_1` steps, foot `FLOOR0_1` / `CEIL5_1` | The way up from MAP01's cistern, in the archive's brick; the bars at its foot are `MIDBARS3`. |
| Porter's lodge, its desk, secret closet | `PANEL2` panelling, `PANEL3` above the desk; the secret door `WOODGARG` | `PANBORD1` at the window, the hall door and the stair arch; `DOORTRAK` on the door's tracks | `FLOOR0_1` / `CEIL1_1`; desk top `CEIL1_1` | Signature area: the porter's room, panelled, the only panelled room in the map. |
| Old hall, crossing (base) | `BRICK7` | `PANBORD1` where a doorway or the window meets the brick | old hall `FLAT5_1` / `CEIL1_1`; crossing `FLOOR5_2` / `F_SKY1` | The archive's tan brick shell: the old hall and the court are one space above the cases, so one material. Most-used wall texture. |
| Window bays (both halls) | `BRICK7` (old), `BRICK6` (wing) reveals, back wall `BRICKLIT` | - | sill `CEIL1_1` / `F_SKY1` | Light from the left in both halls: the bays are the brightest thing on a hall's walls, at the same side each time. |
| Old stacks (district 1) | `PANBOOK` on the long faces; `PANCASE1` on the 64-wide ends | the ends are the trim (each face of a stack is its own plane) | stack tops `CEIL1_1`; old hall floor `FLAT5_1` | Books on open shelves: the old library. The end panels mark where an aisle turns. |
| Lamp pools (both halls) | - | - | the hall's floor and ceiling (light only) | Junction marks; rule 1 holds (no height change, no flat change). |
| New wing (district 2), shell | `BRICK6` | `PANBORD1` at the arch and the secret | `FLAT5_2` / `CEIL1_1` | The same brick shell, its variant: the wing was built later, and it meets the crossing's `BRICK7` only at corners (different planes). |
| New wing cases | `PANCASE2` on the long faces; `PANBORD1` on the ends | the ends | tops `CEIL1_1` | Closed presses, not open shelves: the later wing's archive. Calm where the old hall's books are busy, so the two districts differ at a glance. |
| Tower | core `BRONZE3`; steps' risers `STEP6`, their outer faces `BRICK7`; rails `MIDBARS3` | the risers | treads and top `FLOOR5_2` (the court's stone) / `F_SKY1` | The landmark: the only metal in the archive, lit by the sky. |
| Arch | `BRICK6` sides, the grille `MIDBARS1`-faced door (`DOORTRAK` jambs) | `PANBORD1` where the arch meets the wing's wall | `FLAT5_2` / `CEIL1_1` | The wing's material up to the reading room's threshold. |
| Reading room, desk, closets | `PANBOOK` floor to ceiling; the four closet doors `PANBOOK` too; desk sides `PANEL1` | `PANBORD2` at the arch, the exit door and either side of each closet door | `FLOOR0_2` / `CEIL3_3`; desk `CEIL1_1` / `F_SKY1` (oculus); closets `FLOOR0_2` / `CEIL1_1` | Signature area: a round room of books. The closets are bookcases that open: the map's one break of its code, as the set piece. |
| Exit room | `PANEL2`; `SW1WOOD` under `EXITSIGN` | `PANBORD1` | `FLOOR0_1` / `CEIL1_1` | The porter's panelling again: the way out matches the way in. |
| Secret closets (old hall, wing) | `PANEL2`; doors `WOODGARG` | - | `FLOOR0_1` / `CEIL1_1` | The carved face is the secret language. |

## Secrets

1. **The lodge's carved face** (north wall, behind the desk): the only `WOODGARG` panel in the lodge's `PANEL2`, set 8 back. Reward: green armor. (A secret near the start teaches the panel, as MAP01's lion did.)
2. **The missing window** (old hall, north wall above cell (2,4)): five window bays run along the north wall over the top row, and the sixth, over (2,4) on the north loop, is a carved face at floor level instead. Reward: soulsphere.
3. **The wing's missing window** (wing, left-hand wall above cell (0,4), the end of the west false path d): the same: four window bays, and a carved face where the fifth would be. Reward: backpack and a box of shells.

## Targets

From the build's table (DOOM II medians in brackets), and where each comes from in the plan.

| Target | Plan | Where it comes from |
|---|---|---|
| Distinct floor heights ≥ 15 [23] | about 22 | Cistern foot -64 and its steps -48, -32, -16; lodge, halls and arch 0; lodge desk 40; window sill 64; cases 72; window bays 160; crossing -16; the tower's steps -8 to 136 (10) and top 152; reading room -24; desk 16. |
| Secrets ≥ 2 [4] | 3 | The lodge's carved face, the old hall's missing window, the wing's missing window. |
| Light-effect sectors ≥ 3 [9] | 5 | Cistern foot (flicker), the bay's lamp (flicker), the wing's lamp at (2,2) (blink), the desk under the oculus (glow), the exit room (glow). |
| Deaf share (UV) ≥ 0.2 [0.42] | about 0.68 | 21 of 31 on UV: the maze's and the crossing's demons, the knight. Awake: the crossing's two imps, the chaingun's imp, the lit ambush demon, the wing's stub imp and pillar imp, the four closet monsters. |
| Most-used wall texture 0.2–0.45 [0.3] | about 0.3 (`BRICK7`) | Estimated from the sketch (edge length times wall height): `BRICK7` about 0.29 (the old hall's and the crossing's shell), `PANBOOK` about 0.27 (old stacks 0.10, the reading room 0.17), `BRICK6` 0.15, `PANCASE2` 0.09. If the build puts `PANBOOK` above 0.45, line the reading room's upper half (above 128) with `PANEL1`. |
| Rule-2 seams with a border ≥ 0.5 [0.31] | most | Every doorway, the window, the arch and the closet doors are framed in `PANBORD1`/`PANBORD2`; materials otherwise change only between planes (stack faces against stack ends, brick against cases, the two bricks at the crossing's corners). |
| Off-axis share ≥ 0.11 [0.23] | 0.54 (sketch) | The wing (every line of it on the 2:1 turn), the crossing's angled walls, the tower and the reading room. The old hall's grid is all axis-aligned on purpose; the wing carries the share, and that is the wing's reason to exist (a second grid), not lines turned to pass. |
| Axis-aligned share of rooms ≥ 128×128 ≤ 0.5 [0.39] | 0.31 (8/26, sketch) | The old hall's floor and three of its stacks, the lodge-side closets and the cistern foot; the wing's stacks, the crossing, the tower and the reading room are off-axis. |
| Lowest ammo ratio near the route (UV) ≥ 1.2 [0.65] | about 3 | Pistol 50 bullets, the shotgun and a box of shells in the lodge (about 2,500 HP of shot) before the old hall's 770 HP; shells at the gap and a box at the stair foot before the crossing's 420 HP; a box at (e) and two at the goal cell before the wing's last fights and the reading room's 1,100 HP; plus the chaingun (b), the catalogue's box of shells (a), the super shotgun on the tower. About 3,000 HP on UV against about 10,000 HP of ammo (every shot a hit). |
| Excursion share [0.21] | about 0.05–0.1 | Almost none (see **Excursions**): the stacks' false paths 512+ off the route and the tower stair. |

**As built** (`python3 -m levels archive_stacks`): every target is met. Distinct floor heights 21; secrets 3; light-effect sectors 5; deaf share (UV) 0.67 (20 of 30: the doc's monster list has 30, not 31); most-used wall texture 0.27; rule-2 seams with a border 0.95 (no unbordered seam left); off-axis share 0.54; axis-aligned share of rooms 0.41 (above the sketch's 0.31, still under 0.5: the screens split off the stacks, `o_screen_n` among them, and the cistern's barred pit count as rooms); lowest detour ammo ratio 3.88 on the one leg (start to exit), thorough 4.87, health 100 at the exit on the curve; excursion share 0.05, with no excursion of 2%+ (the false paths are mostly under 512 walking units off the route). No static warnings. Beyond the targets, flagged against id's maps and kept: ammo 4.87x and health 67 per 1000 HP are high, and the three fight-bot seeds finished with no deaths (lowest health 67, seed 2, after the top row's hitscan pair and the reading room). That is the doc's "easy to medium" leaning easy; tighten the shells at (e) and the goal cell first if it should bite. HMP/UV 0.97 is high because the doc's `*` marks only four monsters.

## Build risks

- **Generate the halls, don't copy them.** The old hall's six stacks and floor, and the wing's five stacks and floor, come from the two maze graphs in **Maze** and one tile-tracing function (the old hall on 64-unit tiles from (0, 0); the wing on the lattice W(u, v)). A hand-copied wing vertex that misses the 2:1 line by one unit is a T-junction. The sketch's outlines are the reference; regenerate them from the graphs and compare.
- **Case tops are a walkway.** The cases are sectors 72 high, joined at their posts, so a player who reaches one can walk the whole maze from above. The tower's outer edge must be railed with impassable bars (`MIDBARS3`, blocking) along every step from the first and the whole top: the top is 130 from the wing's screen and 80 above it, well inside a straferun's reach. `doom-test` should try straferunning off every step and the top toward both screens, and confirm nothing else the player can reach above 48 is within 300 of a case.
- **The turned wing's doors, windows and arch.** The arch, the grille, the window bays and the wing's secret door sit on the wing's angled walls: hand-build them (`door()` for the grille and secret door) on the lattice points the sketch gives. The arch's far end meets the reading room's face at two rounded 16-gon vertices; the funnel's sides are free.
- **The grille closes behind you.** It's a door sector that starts open (ceiling 256) and closes on a W1 line (door close) at the arch's mouth, the same line that opens the four closets. If the builder can't start a door open, raise a bars sector out of the floor instead (W1 raise floor to the arch's ceiling, `MIDBARS1` faces), or drop the lock-in and keep only the closets.
- **Doors on the reading room's angled faces.** The four closet doors and the exit door are on faces of a turned 16-gon: hand-built with `door()`; their `PANBOOK` must align with the wall beside them so the closets read as bookcases.
- **The crossing's hole.** The ring of steps and the top together are one 24-gon hole in the crossing; the core is a 24-gon inside the steps' inner edges.
- **Sight over the cases.** No monster should see over a case: check in the engine that an imp on the crossing's floor beside a screen can't see a player in the next aisle (eye -16 + 42 against a case top 72), and that a demon two aisles away can't see a player over the case between.
- **Long views down the aisles:** the old hall's y4 row and x3 column (896) and the wing's bottom row (939) have no hitscanner at their ends; keep it so if monsters move.
- **Sound zones** as in **Maze**: check with `wake.py`.
- **The lodge window shows the hall but not the aisles.** Check in a port that the automap after the start shows the hall's outline and window bays and only the nearest stack faces; and that the tower top draws most of the wing.
- **Window bays** have a sky ceiling (448) above the hall's (384): their reveals are upper walls; keep the bays' back wall `BRICKLIT` so they read as light, not as alcoves.
- **Easy-skill knight.** On easy the knight could be an imp pair; on HMP keep the knight.

## As built

What `levels/archive_stacks.py` does differently from the plan above, and why, then what the engine said about the maze's claims.

- **The halls are generated from the graphs**, as **Build risks** asks: the module holds the two maze diagrams from **The graph** and traces them on 64-unit tiles (old hall) and on the lattice W(u, v) (wing). The traced case tiles are the sketch's exactly (compared tile by tile), and the graphs measure as the doc says: 2 loops in the old hall, 1 in the wing, an 11-cell and a 15-cell solution.
- **The screens and their gaps are sectors of their own** (`o_gap`, `o_screen_s`, `o_screen_n`, `w_gap`, `w_screen_s`, `w_screen_n`), and every line of them blocks sound. With only the hall/screen and screen/crossing lines flagged, a shot reached the crossing through an inside case run that touches a screen (one flagged line on that path): `wake.py` from (0, 2) woke the crossing's imp, and from the crossing it woke the old hall's lit demon and the wing's imps. Now, from (0, 2), the crossing, (0, 1) and the goal cell, each shot moves only its own zone's monsters (the knight moves from the goal cell by sight, through the arch, as planned).
- **Stack sectors carry the hall's brick on their wall** and the cases on their lower faces, so the hall wall above a case that meets it is brick, not books. Every one-tile edge of a whole stack is an end (`PANCASE1`, `PANBORD1` in the wing); the 16-unit steps at the gaps are `PANBORD1`.
- **Lights are the doc's plus 32** (old hall 160, lamps 208; wing 144, lamps 184; the gap, the lit ambush, the bay and the goal 224). At the doc's values the halls beyond the next case were black in the screenshots, and neither the tower over the old hall nor the arch at the far end of the wing read. The wing stays darker than the old hall.
- **The start is at (-544, 640), not (-544, 560).** From y 560 the line to the tower (y 324-516) passes south of the window (y 576-704), so the window showed the hall's ceiling and wall but not the column. From 640 the window is straight ahead and frames the tower, small and dim at 1,600 units (look for it in a port).
- **The tower top's radial edge is railed too** (`tower_top`/`step0`), so the only way down is the stair; the doc's "way back off the radial edge" is gone. In the engine (ViZDoom, strict Doom compatibility), with that edge open, 101 of 5,832 straferuns from the upper steps and the top went east off the 160 drop and landed standing on the wing's screen (z 72), plain running (forward 50) among them. Railed, 0 of 5,832.
- **The grille is a bronze gate** (`BRONZE2` on the uppers that come down), not `MIDBARS1`: vanilla draws an upper or lower texture solid, so a see-through texture there shows garbage. It's framed in `PANBORD1` on the wing's end wall. It closes on a W1 line across the arch about 60 short of its mouth (one line can't hold two actions; the mouth line opens the closets) and **opens again 30 s later** (`W1_DOOR_CLOSE_30`): with a plain close, fight seed 1 crossed the trigger, backed off into the wing while the gate came down and was shut out of the reading room for good. Run in the engine, a player who turns back at once is in the wing 2 s later; the gate shuts at 5 s and is open again by 38 s. The lock-in is now a lock-in for the fight, not for the rest of the game.
- **The exit door is 128 wide (`BIGDOOR5`) in the middle of its face**, in a 128-high recess under a 16-high lintel whose face is `EXITSIGN`, with a 128-high recess behind it: a door picture must fill its wall exactly, and the face is 175 long and the room 536 high. The exit room is 176 deep and 144 high, the switch (`SW1WOOD`) in a niche under a second `EXITSIGN`, framed in `PANBORD1`. All of it is built in the face's own frame; the frame's centre is moved a fraction of a unit so the pictures' lines round to 128 and 64. The exit room's floor is the reading room's `FLOOR0_2` (no flat change at one height).
- **The closet doors are whole faces of the 16-gon**, `PANBOOK` like the wall, with no `PANBORD2` either side: trimming them would mean moving the 16-gon's vertices. Shut, they are bookcases like the rest of the wall, which is the code the set piece breaks.
- **The carved faces are framed in `PANBORD1`** on the wall and inside the closet (the build listed them as unbordered seams); the wing's secret door is 67 wide (u 1.5 to 2.5) so its frame fits the cell.
- **Wing lamp pools are one lattice step across (67)**, not 96: the lattice has whole-unit points only every half step.
- **Smaller changes:** the cistern foot's bars stand between the foot and a lower, darker pit beyond (`cistern_below`, -96), so they close a way down; the knight is two imps on easy; easy keeps 12 of 30 monsters (40%); the lit ambush's medikit moved off the wall it stood on; the arch's step down is `PANBORD2`.

### The maze's claims in the engine

Each was run in ViZDoom with the runner's strict Doom compatibility (throwaway harnesses, not committed).

- **No way onto a case top.** Tower: 5,832 runs from every step and the top (3 radii, 18 headings, run 50, straferun 50+40 and 50+50 both ways, and forward 100), 0 left the tower at case height. The lodge window sill (64) and the porter's desk (40): 816 runs at them from 8 spots, the player never left the floor. Nothing else the player can reach is above 48: the only such floors are the railed steps 56-136 and the top.
- **No gaps between stacks; the aisles are the graph.** 3,300 runs (from every cell of both halls at every walled-off neighbour, every diagonal cell, and the crossing from the screen columns, straight and straferunning, 30 degrees either side), tracking the cells passed through: 0 steps between cells the graph doesn't join, 0 tics inside or on a case, 0 ways into the crossing but the gaps.
- **Monsters travel the aisles and the gaps.** Woken and then left behind: the crossing's demon came through the old hall's gap to (5, 1), (5, 0) and (4, 0); the bay's demon went up through (3, 3) and along y3 to (1, 3); the wing's first spectre went (1, 1), (0, 1), out through the gap into the crossing and reached the player; the pillar demon went round the pillar (2, 1), (2, 0), (1, 0); the hairpin spectre went along b2 and up a1 to (2, 4). None pathfinds: the crossing demon idled at (4, 0) beside its zombiemen, and a monster with a case straight between it and you stays behind the case, as the doc expects.
- **The tower top's view marks the wing on the automap: yes, but so does the court below it.** Lines are mapped by whether they are in view across the screen, not over it: a case's lines don't hide what is behind them from the automap, as one-sided walls do. A full turn on the top maps every case of the wing and most of the old hall; a full turn on the court floor at the stair foot maps all of the wing's cases too; a full turn at the start maps the old hall's cases inside the window's view. So the doc's "the lodge window gives the hall's outline, not the aisles" is not what the engine does: a player who looks round with the automap open sees each aisle's cases drawn as soon as they look down it. Only `ML_DONTDRAW` on the cases would stop it, and that also hides them from the computer map at (a), the first false path's payoff; that call is left to the designer. (ViZDoom is ZDoom; vanilla marks a line mapped when the renderer draws any of it, which for a two-sided line is the same rule. Not run in vanilla.)
- **The grille shuts behind you and the closets open**: the wiring run checks the gate's ceiling at 0 and the four closet doors open (100) after the arch, and the engine run above shows it opening again 30 s later.

### Playtest

- **Wiring:** 22 checks, 0 fails. **Fights** (UV, seeds 1-3): 0 deaths, no skipped steps on the final map, kills 29, 30 and 28 of 30 (the rest were never engaged), ammo left 84-92 shells and 91-115 bullets. Earlier runs had one skipped step each on seeds 1 and 3: seed 1 the grille lock-out above (map, fixed); seed 3 the bot stuck on a case end at (976, 772) heading west along y4 (bot; it didn't recur).
- **Explore** (seeds 1-3): exits at 0:49, 0:47 and 0:40, walking 2.4x, 2.2x and 2.0x the critical path, seeing 100% of the map. With no keys or switches the whole run is one stretch (old hall 17-23%, wing 10-13%, lodge 10-13%, crossing and rotunda about 10% each). **The explorer can't measure getting lost in this maze**: its sight rays stop only at one-sided walls and shut doors, so it sees down every aisle over the 72-high cases, which no player can. A throwaway copy with sight stopped at eye height (run on the build before the top's radial rail) took 63-68 s, about 2x the critical path. Against **Expected getting lost**: the explorer took the old hall's first false path to the catalogue on every seed (about 3 s each) and the chaingun row on seed 2 (2 s), and none of (c), (d), (e) or the tower; the eye-height copy skipped the catalogue, took (e) on every seed (1-2 s), climbed the tower on two (6.5 s) and never went to (d). Nothing came near the doc's 20-60 s per false path. Replayed sector by sector, the lodge time is 4-7 s in the lodge, 3-6 s at the hall door's recesses (opening it) and 2-3 s down the barred cistern stair (a dead end it sees as unexplored); the reading room's is about 4 s crossing the rotunda, 1-2 s in an opened closet and about 3 s opening the exit door. None of it is a missing cue on that evidence, but neither explorer is a player here: the user's blind play is the real check of the doc's 3-5 minutes.

## Blind play

The user's first play (UV, buddha, 2026-12-02): exited at 1:38, walked 5.6x the critical path, saw the whole map, never pressed L. About 45% of the time was in the two halls, against the 3-5 minutes **Expected getting lost** predicted. Verdict: not a maze, and "boring". What worked: the cases read as walls, the lantern tower gave a facing, the fights round corners, and the library as a place. What didn't: they saw over the cases too much and read the layout at a glance, it was too small to get lost in, and the fights were too easy. The `doom-maze` skill took its "rules readable, layout hidden" rule and its scale numbers from this play.
