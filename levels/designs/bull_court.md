# The Bull Court (`bull_court`)

## Concept

**The Labyrinth itself: three districts walked blind between walls that rise to the sky, each on its own grid (the square Old Walls, the skewed Undercroft, the round Bull's Walk), winding in to a sunken court where a bronze bull stands and the Minotaur waits behind the walls.**

- Plan: `maze`. The maze is the map: 188 cells in three districts in a line (Old Walls, Undercroft, Bull's Walk), crossed once, round a 16-sided court, the map's big open space and its goal.
- Theme: the labyrinth the set is named for, under the palace whose cistern was MAP01 and whose archive was MAP02. You come down the archive's back stair into the labyrinth's forecourt. Grey ashlar under the sky, then brown vaults in the dark, then green marble rings round the court.
- Kind: **wall maze** (doom-maze's table: corridors with void beyond their walls), fixed by the user. Every maze wall is one-sided, 128 to 288 high: nothing is seen over it, and the automap fills only as you walk.
- Difficulty: medium-hard for a MAP03, pistol start. 53 monsters on UV, about 9,300 HP (MAP02 had 30 and about 3,000): zombiemen, shotgunners, the set's first chaingunner and revenant, imps, demons, spectres, two cacodemons, hell knights, and a baron in the court. Shotgun in the yard; the super shotgun and the chaingun are the Old Walls' two long false paths' payoffs; a rocket launcher in a secret. No keys.
- Slot: MAP03 of `LABRYNTH.WAD` (`levels/sets/labrynth.py`, after `archive_stacks`).

### The five pitches

All five are wall mazes, on five plans, none of them the WAD's `ring-around-core` (MAP01) or `linear` (MAP02).

1. **The Bull Court** (`maze`). This map. Three districts, three grids, one court. Moves: one sector folded into a corridor maze with void walls (`doom__E1M2` room_87, the 77-vertex E), a whole district on its own skew with its maze on the same skew (`doom__E1M3` room_131), concentric corridor rings with staggered gaps round a centre (`community__b2b__B2B_E2M5` room_52, room_2, room_72), and a polygon court with an island (the bull) in it. Route: the forecourt shows only the labyrinth's facade; in by the gate to a fountain plaza (home); north and back south through the Old Walls; down an arch into the dark Undercroft; up a step into the rings, where the first window shows the bull and the court gate straight across; round to the gate; down into the court. Gates: none but the court gate, which shuts behind you for the fight. Set piece: the court fight round the bull. Optional: the maze's own false paths, each with a payoff.
2. **The Ossuary Stair** (`descent`). Three catacomb levels, each a wall maze of 128 tunnels, joined by one-way drops through broken floors, so every level is crossed once and never revisited. Moves: organic tunnels round thin voids (`community__f_ep2__F_EP2_E2M6` room_16, room_33), a stair-curved descent into the last level, a bone-pit arena. Gate: drops that can't be climbed back. Set piece: the pit, seen from the last tunnel's mouth. Optional: none (commitment).
3. **The Storm Drains** (`multi-loop`). A braid maze of 45-degree sewer tunnels with water running in their gutters toward the outfall, round three pump chambers; each pump floods or drains a set of tunnels, so the maze changes as you work it. Moves: diagonal-run, channel, polygon-room (`community__f_ep2__F_EP2_E2M6` again, `tnt__MAP22`'s guttered passages). Gate: the pumps. Set piece: the outfall chamber.
4. **The Coiled Keep** (`ascent`). A square wall maze wound inward and upward round a keep, each lap 64 higher, the keep's roof the goal, the walls full height so you see only the next bend. Moves: stair-wrap round a core (`community__nos4dead__NOS4DEAD_E1M4` room_272), nested-rooms, interlock. Gate: the climb. Set piece: the roof fight.
5. **The Mine Galleries** (`tree`). A trunk adit with three worked-out galleries off it, each a wall maze of narrow drives; a winch at the end of each lowers one stage of the cage lift at the trunk's foot. Moves: a trunk with branches, a lift shaft, low timbered drives. Gate: three winches. Set piece: the cage ride down.

**Why the Bull Court.** It answers both earlier failures at once. MAP02's walls, landmark and corner fights worked and its layout showed over the cases; here every wall is one-sided, so there is nothing to see over, and the landmark is shown only through three windows into the court, each from a different side of the bull (head, flank, rump), so it gives facing without giving the layout. MAP01 read as rings over water and its rules were unclear; here a wall is a wall everywhere, and the round district is corridors, not walkways, with the bull's faces to say where on the circle you are. It is big enough (188 cells, a 61-cell solution, false paths of 6 to 15 cells), and each district is told from the others at a glance by its grid, material, floor height and light, which is the most a lost player needs. It ends on a real fight, which MAP01's switch-and-bridge didn't. The others lose on one of those: the Ossuary's levels are each small, and drops make wrong turns cheap; the Storm Drains' braid hides when a path is wrong, and water rules confused the user in MAP01; the Coiled Keep is close to unicursal, a long walk rather than a puzzle; the Mine is a central trunk with three wings, the template's shape with winches for keys, and every return to the trunk is a reset.

## Exemplars

| Map | Move and sectors | What it borrows, and what changes |
|---|---|---|
| `doom__E1M2` | maze: room_87, room_146, room_148, room_83 at (-672,-640), 2368x1024: one 77-vertex sector at -16 folded into an E of 128-192 wide corridors, void between them, darker side passages at -8 | The Old Walls: 128 corridors with 64 of void between them on a square grid, folded round each other. Here open to the sky with 256-high walls, about 1100x2400, and a fountain plaza at its mouth as home base; E1M2's maze "only works because the rest of the map is open", and here the open space is the court at the end. |
| `doom__E1M3` | skewed-room: room_131, a square turned 45 degrees with a spiral of walls inside on the same diagonal | The Undercroft: a whole district on its own skew, its maze on the same skew. Sheared 2:1 rather than turned, so its east-west passages stay on the grid and its two seams to the other districts stay square; its north-south passages lean 26.6 degrees. |
| `community__b2b__B2B_E2M5` | ring: room_52, room_2, room_72, room_73, room_55 at (272,535), 1300x1325: two or three concentric C-shaped corridors 128-160 wide, separated by thick curved walls with gaps staggered round the circle, round a 16-sided centre room | The Bull's Walk: three rings of 128 corridors with staggered radial openings round a 16-sided centre. Here the centre is the goal, not the start, the rings are a maze (some arcs end blind), and windows in the inner ring look into the centre. |
| `community__f_ep2__F_EP2_E2M6` | diagonal-run: room_47, room_16, room_33, a tangle of 128-192 tunnels bending round long voids; its districts sit at their own floor heights (-24, 8, 48, 72) round a cross-shaped hall | Districts told apart by floor height as well as material: the Undercroft is 32 below the Old Walls, and the walk's rings rise 8 a ring toward the court. |

Mazes looked at (doom-maze step 1), from the atlas images and entries:

| Maze | Kind | How a player knows where they are | What sits at its dead ends |
|---|---|---|---|
| `doom__E1M2` (the computer-room maze, room_87 etc.) | wall | Barely: the side passages are darker and lower than the main corridor; nothing else | Nothing much: blind ends of the same corridor |
| `doom__E2M6` (notched halls, room_100, room_113, room_137) | wall (halls with notched outlines) | Hardly: dark look-alike halls; the octagon (room_6) with its spokes is the one node | Doors to further halls, a few items; the oppressive feeling is the point |
| `tnt__MAP22` (the catacombs, room_44, room_135, room_136) | wall (guttered passages in nested spirals) | By turns, not landmarks: every passage looks the same; the grass hill beside it is the contrast | Doors at T-junctions and secret cross-links |
| `community__f_ep2__F_EP2_E2M6` (sewer tangle, room_16, room_33) | wall (45-degree tunnels round thin voids) | Each tangle's own floor height, and the cross-shaped hall at the centre the tangles leave from | Hooks and pockets; a secret in one hook |
| `community__bd__BD_MAP10` (the meander, room_121) | wall (128 S-bends round solid blocks) | The base's octagon rooms beside it; leaving it is the reward (the bowl) | S-bend ends, one secret |
| `community__btsx_e1__BTSX_E1A_MAP31` (cell grid, room_361 etc.) | cell (another kind) | The lake lifts at its two ends; inside, the cells are alike on purpose | Closed cells behind bars and doors: monsters come from them |

Also looked at for the plan: `community__b2b__B2B_E2M5` (above) and `doom__E1M3` (above). The WAD's maps in a phrase: MAP01 `cistern_rings`, causeway rings over water round a lit plinth, seen whole from a gallery (`ring-around-core`, walkway maze); MAP02 `archive_stacks`, two halls of bookcases on two grids meeting at a lantern-tower crossing, ending in a round reading room (`linear`, block maze).

## Route

Heights are floor/ceiling. North is +y. Cells are named as in **Maze**: (x,y) in the Old Walls and the Undercroft (192 apart; a cell is 128 square, its walls 64 of void), and rN:i in the walk (ring N, cell i counted counter-clockwise from east). The walk and the court are centred on (2240,1792).

1. **The archive stair** (start). Three steps down from a barred landing at 64 (the way back to MAP02 is shut: the bars are `MIDBARS3` on the landing's far edge), 128 wide, `BRICK7`, light 144. Start on the landing at (-1056,1408) facing east, down the stair into the yard. Nothing can see the start: the gate is shut.
2. **The forecourt** (yard). A six-sided yard opening east to the labyrinth's facade, 640 deep, 1536 along the facade, 0/320 sky, light 192. The facade is one plain `STONE` wall the whole width of the yard, the gate in its middle under a horned marble face (`MARBFAC3`): this is all you see of the maze before you enter. Pickups: shotgun at (-640,1408) (350 from the start), two 4-shell pickups. No monsters.
3. **The gate**. A 128-wide arch through the facade, 0/160, light 160, a wooden door (`BIGDOOR6`, DR) in it. Opening it shows a straight 2-cell look into the plaza and its fountain, nothing else.
4. **The plaza** (home base). A 512x512 court of 9 cells with no walls between them, 0/320 sky, light 192, round an octagonal fountain (basin -16, water; a 64-wide spout pillar at 96 faced with `MARBFAC2`). Openings: west (the gate cell (0,7)), north (2,9), east (4,7), south (2,5). Encounter: 2 zombiemen (deaf) on its far side, facing away; the first shots. Pickups: a medikit by the fountain. Leaving: open on three sides, see **Maze** for which is the way on. The east opening points at the goal and is a 2-cell stub.
5. **The Old Walls** (the maze's first district: square grid, `STONE`, 0/256 sky, light 160, lamp pools 208 at its 9 junctions). The way on leaves the plaza north and winds a serpentine up to the north edge and back down the east edge, 20 cells, through a 6-cell loop at the top, to a straight run south (c5) and the lit arch down. Encounter (see **Maze**, Monsters): imps round corners, a loop fight with imps and a shotgunner, a demon, zombiemen, and the set's first chaingunner round the last corner before the arch. Pickups: 4 shells at (2,10), a clip at (5,8), a box of shells at (5,6). The south quarter (15 deep, the super shotgun) and the north row (6 deep, the chaingun) are its false paths.
6. **The arch down** (`ou_arch`): the wall tile between (5,5) and (5,4), one step at -16, ceiling 128, light 176, jambs `SUPPORT3`. A lit arch is the code for the next district's door. Pickups: 4 shells, a stimpack.
7. **The Undercroft** (second district: sheared 2:1, `BSTONE2`, -32/96, light 112, no junction marks; dark on purpose). The way on is 18 cells: west and down through four turns to the long dark run along its south edge (y0), east to the little well, north through a 4-way junction, and east to (11,3), where daylight comes down a step. Its north-south passages lean 26.6 degrees: 128 across the grid, 114 square to the walls. Encounter: an imp and a shotgunner at the first corners; the revenant in the little well; a demon and a spectre teleported in behind you; spectres in the loop beside the junction; a shotgunner and an imp before the step. Pickups: a box of shells in the little well (behind the revenant), a medikit at (9,3), 4 shells at (10,3).
8. **The little well** (8,0). One cell open to the sky (ceiling 320), light 208 flickering, floor -32. It ends the 4-cell dark run: the first thing in the Undercroft you see from far off. The revenant stands in it.
9. **The great well** (12,2), off the way on: two cells east of the step up, light 208 glowing, sky. In its east wall a 64-wide niche with a `GATE4` pad (-24): the home pad, a one-way teleporter to the plaza.
10. **The step up** (`uk_step`): from the top of (11,3) up into the walk's outer ring at 270 degrees, one step at -16, light 176. Daylight and green marble at the top. Pickups: a medikit at the top (r3:24).
11. **The Bull's Walk** (third district: three rings round the court, `MARBLE1`, sky 288; ring 3 at 0, light 144; ring 2 at 8, light 160; ring 1 at 16, light 176; inward is up and brighter). You arrive at a 4-way: the outer ring both ways, and a radial opening up into ring 2. Four cells in (r2:18, r2:17, r1:11, r1:12) is **the south window**: through bars, 32 above the ring-1 floor, you look down 64 into the court at the bull's right flank (its head to your right, east), and straight across the court at the gate in the north face, and the four doors in the diagonal faces, one of them under `EXITSIGN`. The way on goes east round the court: ring 2, the **east window** at r1:0 (the bull's head and horns, head-on), ring 2 again round a loop, and in to the gate cell r1:4. The other way round, west, is the same length plus three cells and passes the **west window** (the bull's rump). Encounter: imps at the south window facing the court, a hell knight round the east curve, a revenant at the east window and a second one teleported in behind you, a hell knight and a chaingunner in the loop, a shotgunner at the gate; the cacodemon drifts in the outer ring. Pickups: a box of shells at r1:12, a medikit and 4 shells at r1:0, a box of shells and a medikit in the gate cell r1:4.
12. **The court gate** (`d_court`). A 73-deep porch through the void from r1:4 to the court's north face, a wooden door (`BIGDOOR6`, DR) under the horned face, light 176. Opening it is **the reveal**: the whole court at your feet, the bull, the exit door across at the south-east. Gate: walking off the porch onto the stair (W1 on the court's face line) shuts the gate behind you (it opens again 30 s later, MAP02's lesson) and opens the three closet doors.
13. **The court** (the set piece). A 16-sided court, radius 448 (880 across), -48/384 sky, light 208, walls `MARBLE2` (the marble with the skull frieze). The gate stair comes down two steps (0, -24) from the north face. In the middle the bull on its dais: dais 320x192 at -32 (glowing), body 224x96 at 80, head 64x80 at 112 facing east, two horns at 176. Four doors in the diagonal faces: north-east (a revenant and two imps), north-west (two hell knights), south-west (the baron: the Minotaur), and the south-east exit door (`BIGDOOR7` under `EXITSIGN`, DR), which never locks. The fight circles the bull: the knights and baron come round both sides, the revenant's missiles break on the bull. No pickups in the court; they were in the gate cell.
14. **Exit room** (`exit_room`, the ring-1 slot at 315 degrees). -40/80 (one 8 step up from the court), light 192 blinking, exit switch (`SW1MARB` under an `EXITSIGN`).

## Constraints and Walk

Constraints (doom-fps):

1. No floor in the maze sees over a maze wall: every maze wall is one-sided, and the only views out of the maze are the court's three windows and its gate.
2. The bull is in view within four cells of entering the walk (the south window), before the walk's first choice.
3. Each window shows the bull from a different side (east: head-on; south: right flank, head to the right; west: rump), so a window says which way you face and where on the circle you are.
4. Each district differs from the others at a glance in grid, wall material, floor height and light.
5. Every fight in the maze is on the player's own passage: no monster sees the player through a wall or window; the court is empty until the gate.

| # | Space | On arrival you see | New here | Choice | Fight: purpose, foothold, pattern, palette | Beat |
|---|---|---|---|---|---|---|
| 1 | Archive stair | The yard below, the labyrinth's facade across it, the gate under the horned face | The place: a grey wall with no end in view | - | - | 0 |
| 2 | Yard | The facade 1536 long, the shotgun on the flagstones | Shotgun | - | - | 0 |
| 3 | Gate, (0,7) | Two cells ahead, the plaza's light and its fountain | Full-height walls under sky | - | - | 1 |
| 4 | Plaza | Three openings, the fountain, two zombiemen facing away | Home base | North, east or south, all three in view | challenge; player ambushes; small arena round the fountain; zombiemen (one kind) | 1 |
| 5 | Old Walls, the serpentine | A corridor turning every cell or two, a lamp pool at each junction | Lamp pools mean junctions | The north row (chaingun) or on | challenge; corners, then the north loop to circle; imps + shotgunner | 2 |
| 6 | The c5 run | A straight corridor south ending at the lit arch | The chaingunner | (4,5), where he waits | punish; seen at the corner; choke point; chaingunner (one kind) | 3 |
| 6a | South quarter (false path) | Branching corridors, a loop | The super shotgun | Many | challenge; the knight in the end cell facing you, an ambush seen coming; corners and a loop; knight + demon + imps | 3 |
| 7 | Arch, first vaults | A low dark vault on the skew | The dark, the skew, the low ceiling | - | challenge; corners; imp + shotgunner | 2 |
| 8 | The y0 run | A long dark corridor, a column of light at its end with a skeleton standing in it | The revenant | - | challenge; vista then fight; a gallery: the target at the end of a straight run, cover at the corner behind; revenant (one kind) | 3 |
| 9 | Little well, the 4-way | The shaft of light, three ways on | Monsters behind you | Loop north or on east | punish; demon and spectre teleported in behind, spectres in the loop; pincer, then the loop to circle; demon + spectres | 4 |
| 10 | (9,1) to (11,3) | The great well's glow to the east, daylight up a step to the north | The well, the pad home | Great well (east) or the step | challenge; corners; shotgunner + imp | 2 |
| 10a | Undercroft east (false path) | Dark loops | Blue armor, the cacodemon | Many | challenge; loops in the dark, two spectres in the last cell; roamers (the caco); demons + spectres + caco | 3 |
| 11 | Step up, r3:24 | The outer ring curving away both ways, green marble, sky | The round district | Left, right or up | - | 1 |
| 12 | South window, r1:12 | Through the bars: the bull's flank, the gate straight across, four doors, `EXITSIGN` | The landmark and the goal | East or west round the court | challenge; player ambushes (imps facing the window); imps (one kind) | 2 |
| 13 | Ring 2 east | A curved corridor | A hell knight | - | challenge; met round the curve (corner); knight (one kind) | 3 |
| 14 | East window, r1:0 | The bull's head and horns, head-on | A revenant ahead, another behind | - | punish; pincer: revenant ahead, one teleported behind; revenants (one kind) | 4 |
| 15 | Ring 2 loop, r2:2-r2:5 | A curved corridor round a block | A knight and a chaingunner | Round the loop either way | challenge; loop to circle; knight + chaingunner | 3 |
| 15a | West half (the other way round) | Curved corridors, the west window | The bull's rump; a knight in a lit end | - | challenge; corners, the knight an ambush seen coming; knight + revenant + imps | 3 |
| 16 | Gate cell, r1:4 | The gate under the horned face; shells and a medikit | - | - | challenge; corner; shotgunner (one kind) | 2 |
| 17 | Court | From the porch: the whole court, the bull, four doors, the exit across | The lock-in; walls that open | Round the bull either way | kill (the peak); vista then commit; arena round a dead zone (the bull); baron + knights + revenant + imps | 5 |
| 18 | Exit room | The exit switch | - | - | - | 0 |

Checks. Landmark: the bull is in "On arrival you see" for rows 12, 14, 15a and 17, from three sides and then close; the last is the closest. Approach: the court is seen from the south window (row 12), and again from the gate (row 17's vista), before the fight. Rhythm: 0, 0, 1, 1, then the pulse of corner fights (2-3), accents at the Undercroft's teleport (4), the east window (4) and the court (5); no run of three 4+; the peak in the last third, 0 after. Teach, test, twist: a wall is a wall (Old Walls), in the dark and on the skew (Undercroft), curved, with windows (walk), then three court walls open (the code broken once, as the set piece). Fights: doom-fps's patterns are for rooms; a maze's fights are corners, loops, pincers and the odd gallery (doom-maze: fights through the maze, not across it). No two consecutive rows share both pattern and palette; one kill, at the peak; the three monster ambushes have three triggers (crossing into a junction, reaching a window, stepping into the court). Choices: the plaza's three openings are all in view from its middle; the south window's fork (east or west) is a real choice, both reaching the gate. Place: the first space is the archive's stair, where the player came from. Exemption: a maze's forks are meant to look alike (doom-maze, Repetition), so the route is not on the main-looking branch; the plaza's openings are all 128 wide on purpose. Snags: the walk's narrowest radial links are 84 wide at their inner end (see **Build risks**); no lifts; steps 64 deep.

Codes:

- A grey stone, brown cobble or green marble face rising to the sky or ceiling is a maze wall: never climbable, never a door, never a window. In the court three marble faces open: the code broken once.
- A lit arch with `SUPPORT3` jambs and one step is the way between districts.
- A lamp pool on the floor (Old Walls): a junction.
- A column of daylight (Undercroft): a well, the district's landmark. A `GATE4` pad beside one: home to the plaza.
- In the walk, inward is up (8 a ring) and brighter (16 a ring).
- Bars in a window: a view of the court, never a way in.
- A horned marble face (`MARBFAC3`) over a door: the bull's court. A grey carved face (`MARBFAC4`) in a plain wall: a secret (MAP01's lion panel, MAP02's carved wooden face, the same language).
- `EXITSIGN` over a door: the exit.

Restraint: no keys, no switches, no backtracking; the only lock is the court gate during the fight.

## Excursions

**Choice: none outside the maze; the optional space is the maze's own false paths.** The map is one place, the labyrinth, and finding the way through it is the play; doom-maze asks every false path longer than two cells to pay at its end, which is the job an excursion would do, and asks for one open space beside the maze, which is the court on the route. Expected excursion share: about 0.25-0.35 (the build counts the long false paths 512+ walking units off the route: the Old Walls' south quarter (`walls06`, `walls07`, `walls09`-`walls11`, `walls13`, `walls14`) and north row (`walls08`, `walls15`), the Undercroft's east vaults (`vault04`-`vault10`, `well_great`) and loop (`vault11`, `vault12`), the walk's west half (`ring1_05`, `ring1_06`, `ring2_06`-`ring2_13`) and outer arcs (`ring3_02`-`ring3_07`)). Each is listed with its payoff in **Maze**.

## Maze

### Job, kind, scale, structure

- **Job: the puzzle the map is about.** The user's brief for this map is to get lost and enjoy it; the maze is the whole map, and finding the way in to the bull is the play. Dread is its second note, in the Undercroft (dark, things behind you), as Hunted does it; the fights are the third (round corners, on your own passage).
- **Kind: wall maze.** Corridors with void beyond their walls. Every wall is one-sided and runs to the sky or the ceiling: 256 in the Old Walls, 128 in the Undercroft, 280-288 in the walk. Nothing is seen over a wall, no floor reaches a wall top, and the automap draws a wall only when you have seen it. Doom-maze's table: "no sightlines; the automap fills in as you go".
- **Scale: the whole map.** 188 cells: Old Walls 68 (the plaza's 9 among them), Undercroft 52, walk 68. Footprint about 3400x2800 (the maze; 4500x2960 with the forecourt). Cells 192 apart in the Old Walls and Undercroft (128 passages, 64 walls), and in the walk 22.5, 15 and 11.25 degrees apart round rings 128 wide with 64 between rings. Solution **61 cells**, about 12,000 map units (doom-maze asks for 40+); false paths of 15, 10, 8, 7, 7 and 6 cells ending blind, and the walk's other way round, 19. Hunted's size isn't in the atlas; at 188 cells this is the set's big one, and the doc expects 6-10 minutes in it (see **Expected getting lost**).
- **Structure: partial braid.** Five loops: two in the Old Walls (one on the solution, one in the south quarter), two in the Undercroft (one beside the solution's 4-way, one in its east vaults), and one in the walk that runs right round the court. 24 dead ends; every false path longer than two cells pays at its far end. A perfect maze would give the fights no room and let a wall-follower walk to the gate; a braid would hide when a path is wrong.
- **On the critical path**, because the map is the maze; the rules below are met with room to spare.

Difficulty levers (doom-maze), and this map's setting for each:

- **Footprint**: squarish, three districts side by side and the walk a disc 2048 across.
- **Solutions**: one way through the Old Walls and the Undercroft (their loops sit off the solution, except the Old Walls' north loop, which the solution runs through: either side of it leads on, two cells apart, a loop for the fight there); in the walk, two ways round the court to the gate, 19 and about 22 cells from the step up, so the walk's choice is never wrong, only long.
- **Angles**: the Old Walls are square on purpose (the first district teaches the rule); the Undercroft is skewed 2:1 and the walk curved, so the sense of direction learned in the first district fails in the next two.
- **Wall-following**: defeated in the walk. Its loop runs right round the court (it closes at r2:2-r2:3), so the court's walls, and the court gate in them, are an island: a player who follows one wall from the labyrinth's entrance never reaches the court gate.
- **Spirals and roundabout passages**: the Old Walls' way on is a serpentine that goes north to the map's edge and back south past the plaza; the rings bend out of sight every cell.
- **Unintuitive choices**: the plaza's east opening points at the goal and is a 2-cell stub; the way on leaves north, away from the goal, then doubles back south; the Undercroft's way on goes west and south first, away from the walk.
- **Repetition**: inside each district every corridor is alike (one material, one width, one light); the districts differ from each other in everything.
- **Deviation**: long: the south quarter 15 (with a 10-cell loop in it), the Undercroft east 10, the walk's outer arcs 8 and 7, the Undercroft loop 7, the north row 6.

### Rules that make the walls a maze

- **Every maze wall is a solid face to the sky or ceiling**, 128 to 288 high: the same rule in all three districts, told by three materials. There is no ledge, railing, pit or liquid anywhere in the maze. The only height changes in it are steps a player takes without noticing: the arch down (16, 16), the step up (16, 16), and the walk's 8-unit steps between rings, each at a radial opening.
- **No gaps, no corners, no block tops.** Walls are void, so there is no gap to jump and no top to reach (doom-maze's walkway and block-top rules don't arise). Where two corridors would touch only at a point, the void post between them is kept: the Old Walls and Undercroft are traced on 64-unit tiles with every post void, and the walk's radial walls are 3.75 degrees (33-67) of void between every pair of cells.
- **The windows are not ways.** Each is a sill 32 above the ring-1 floor (48) and a lintel at 144, with impassable bars (`MIDBARS3`) on its court-side line, and the court below is 64 down. Nothing in the court can climb to one.
- **No floor under the maze.** No pit, pool or liquid; the fountain is a 16-deep basin in the plaza.

### The graph

The Old Walls and the Undercroft, cells (x,y), x0-x15 west to east, y0-y12 south to north, drawn unsheared (the build shears the Undercroft's rows y0-y3: x' = x + (704 - y)/2). `|` and `----` are walls, a gap is an open passage, `=` a cell on the solution, `P` the plaza (its nine cells open into one 512x512 space), letters the payoffs below, `E` the gate from the yard, `L` and `G` the little and great wells, `X` the step up into the walk (from (11,3) north to r3:24). The seam from the Old Walls down to the Undercroft is the gap between (5,5) and (5,4). The walk's square is empty here.

```text
      x0   x1   x2   x3   x4   x5   x6   x7   x8   x9   x10  x11  x12  x13  x14  x15  
     +----+----+----+----+----+----+
 y12 | .    .    .    .    .    .  |
     +    +----+----+    +----+    +
 y11 | .    b  | =    =    =    =  |
     +----+----+    +----+----+    +
 y10 | =    =    =  | =    =    =  |
     +    +----+----+    +----+----+
 y9  | =    =    =  | =    =    =  |
     +    +----+    +----+----+    +
 y8  | .  | P    P    P  | .  | =  |
     +----+    +    +    +    +    +
 y7  E=E    P    P    P    .  | =  |
     +----+    +    +    +----+    +
 y6  | s1 | P    P    P  | .  | =  |
     +    +----+    +----+    +    +
 y5  | .    c  | .    .  | .    =  |
     +    +----+----+    +----+    +----+----+
 y4  | .    .    .    .  | =    =    .    .  |
     +----+    +----+----+    +----+----+----+----+----+----+----+----+----+----+----+
 y3  | .    .    .    .  | =  | f    .  | .    .  | =    =   =X    .    .    .  | d  |
     +    +----+----+    +    +----+    +    +    +    +----+----+    +----+    +    +
 y2  | .  | .    .    .  | =    =  | .    .  | .  | =  | .  | g    G  | .    .  | .  |
     +    +    +----+----+----+    +    +----+    +    +    +----+    +    +----+    +
 y1  | .    .  | .    .  | =    =  | .    .    =    =    .    .  | .    .  | .    .  |
     +    +----+    +    +    +----+----+----+    +----+    +    +----+----+    +    +
 y0  | .    .    .  | a  | =    =    =    =   =L  | e    .  | .    .    .    .  | s2 |
     +----+----+----+----+----+----+----+----+----+----+----+----+----+----+----+----+
```

The Bull's Walk, unrolled: each ring is a row, angle increasing left to right (counter-clockwise), starting at 247.5 degrees, in two halves. One character is 1.875 degrees. `|` is a radial wall between two cells of a ring; in the rows between rings, a gap is a radial opening (`"` on the solution) and `-` the ring wall. `=` is the solution, letters are payoffs, `IN` the cell the step up arrives in, `Sw`, `Ew`, `Ww` the cells with the south, east and west windows, `GT` the gate cell, `[clne]`, `[clnw]`, `[clsw]` and `[exit]` the four ring-1 slots that are court rooms (closets and the exit room), not maze; the court row marks what each ring-1 slot opens onto.

```text
angle              270                     315                     0                       45
ring3  ..........=IN=............||.................................................s3.||..............
       ----------""""--------------------    --------------------------------------------    ----------
ring2  |==============||==============================||..............||........=======================
       -""""--------------""""--------------------""""----------      ----------""""-------------------
ring1  ===========Sw================||##[exit]##||================Ew================||##[clne]##||=====
court  -----------win--------------------EXIT---------------------win--------------------door----------

angle              90                      135                     180                     225
ring3  ......k.||....................................................||..j.............................
       ----------    --------------------------------------------    ----------------------------------
ring2  =======||..............||...........h..||...i..................................................|
       -""""----      ----    --    --------------------------------------    --------------------    -
ring1  ===========GT====||..........||##[clnw]##||................Ww................||##[clsw]##||=====
court  ----------GATE--------------------door---------------------win--------------------door----------
```

The whole maze as one graph: 180 maze nodes (the 188 cells, with the plaza's nine as one node) plus the yard (entrance) and the court (goal).

- **182 nodes, 186 edges, 5 loops**: the north loop (3,11)-(3,12)-(4,12)-(5,12)-(5,11)-(4,11), on the solution; the south quarter's loop through (0,3)-(1,3), 10 cells; the Undercroft's loop round the block west of the 4-way, (8,1)-(8,2)-(8,3)-(7,3)-(7,2)-(6,2)-(6,1)-(7,1), 8 cells; the east vaults' loop through (12,1)-(12,2), 8 cells, round the great well; and the walk's loop round the court, closed at r2:2-r2:3.
- **30 junctions**: 26 three-way and 4 four-way (the plaza, the Undercroft's 4-way (8,1), (10,1) in the east vaults, and r3:24 where the step arrives), so **34 branches**.
- **26 terminations**: 24 dead ends (Old Walls 7, Undercroft 7, walk 10) plus the entrance and the goal.
- Check: terminations = branches + 2 - 2 × loops = 34 + 2 - 10 = 26.
- **Solution: 61 cells, about 12,000 map units.** Old Walls 24 cells (the plaza counted as the three you cross), about 4,400: (0,7), the plaza, north out of it at (2,9), west to (0,9), up to (0,10), east along y10 to (2,10), up to (2,11), east along y11 through the north loop to (5,11), down to (5,10), west to (3,10), down to (3,9), east to (5,9), and south down c5 to (5,5). Undercroft 18 cells, about 3,400: (5,4), west to (4,4), down c4 to (4,2), east to (5,2), down to (5,1), west to (4,1), down to (4,0), east along y0 to the little well (8,0), north to the 4-way (8,1), east to (9,1), north to (9,3), east to (11,3). Walk 19 cells, about 3,800: r3:24, up to r2:18, west to r2:17, up to r1:11, east along ring 1 past the south window to r1:13, down to r2:19, east along ring 2 to r2:22, up to r1:15, east past the east window to r1:1, down to r2:2, east round the loop to r2:5, up to r1:3, and east to the gate cell r1:4.
- **Longest deviation: 15 cells**, the south quarter, from the plaza's south opening to the super shotgun at (3,0), branches and its 10-cell loop included. The walk's other way round is 19 cells from r1:11 to the gate cell, but it is a second way to the goal, not a false path.

Cells to sectors (the sketch's names). Every Old Walls sector is 0/256 sky, every Undercroft sector -32/96; the walk's sectors are per ring (ring 3 0/288, ring 2 8/288, ring 1 16/288, all sky). A sector holds a run of cells, the junctions at its ends and the passage tiles between them.

| Cells | Sector | Floor/ceiling | On the solution |
|---|---|---|---|
| (0,7) | `walls01` | 0/256 sky | all |
| plaza: (1,6)-(3,8) | `plaza` | 0/320 sky | all |
| (2,9) (1,9) | `walls02` | 0/256 sky | all |
| (0,9) (0,10) (1,10) (2,10) (2,11) (3,11) | `walls03` | 0/256 sky | all |
| (4,11) | `walls04` | 0/256 sky | all |
| (5,11) (5,10) (4,10) (3,10) (3,9) (4,9) (5,9) (5,8) (5,7) (5,6) (5,5) | `walls05` | 0/256 sky | all |
| (0,0) (1,0) (2,0) (2,1) (3,1) (3,0) | `walls06` | 0/256 sky | no |
| (0,1) (1,1) (1,2) (2,2) (3,2) (3,3) (2,3) (1,3) | `walls07` | 0/256 sky | no |
| (1,11) (0,11) (0,12) (1,12) (2,12) (3,12) | `walls08` | 0/256 sky | no |
| (0,2) (0,3) | `walls09` | 0/256 sky | no |
| (0,4) (0,5) | `walls10` | 0/256 sky | no |
| (0,6) | `walls11` | 0/256 sky | no |
| (0,8) | `walls12` | 0/256 sky | no |
| (1,4) (2,4) (3,4) (3,5) (2,5) | `walls13` | 0/256 sky | no |
| (1,5) | `walls14` | 0/256 sky | no |
| (4,12) (5,12) | `walls15` | 0/256 sky | no |
| (4,5) (4,6) | `walls16` | 0/256 sky | no |
| (4,7) (4,8) | `walls17` | 0/256 sky | no |
| (5,4) (4,4) (4,3) (4,2) (5,2) (5,1) (4,1) (4,0) (5,0) (6,0) (7,0) | `vault01` | -32/96 | all |
| (8,0) | `well_little` | -32/320 sky | all |
| (8,1) (8,2) (8,3) (7,3) (7,2) (6,2) | `vault02` | -32/96 | 1 of 6 |
| (9,1) (9,2) (9,3) (10,3) (11,3) | `vault03` | -32/96 | all |
| (10,0) (9,0) | `vault04` | -32/96 | no |
| (10,1) (11,1) (11,0) (12,0) (13,0) (14,0) (14,1) (15,1) | `vault05` | -32/96 | no |
| (10,2) | `vault06` | -32/96 | no |
| (11,2) | `vault07` | -32/96 | no |
| (12,1) (13,1) (13,2) (14,2) (14,3) (13,3) (12,3) | `vault08` | -32/96 | no |
| (15,0) | `vault09` | -32/96 | no |
| (15,2) (15,3) | `vault10` | -32/96 | no |
| (5,3) (6,3) | `vault11` | -32/96 | no |
| (6,1) (7,1) | `vault12` | -32/96 | no |
| (6,4) (7,4) | `vault13` | -32/96 | no |
| (12,2) | `well_great` | -32/320 sky | no |
| r3:24 | `ring3_01` | 0/288 sky | all |
| r2:18 r2:17 | `ring2_01` | 8/288 sky | all |
| r1:11 r1:12 r1:13 | `ring1_01` | 16/288 sky | all |
| r2:19 r2:20 r2:21 | `ring2_02` | 8/288 sky | all |
| r2:22 | `ring2_03` | 8/288 sky | all |
| r1:15 r1:0 | `ring1_02` | 16/288 sky | all |
| r1:1 | `ring1_03` | 16/288 sky | all |
| r2:2 | `ring2_04` | 8/288 sky | all |
| r2:3 r2:4 r2:5 | `ring2_05` | 8/288 sky | all |
| r1:3 r1:4 | `ring1_04` | 16/288 sky | all |
| r1:5 | `ring1_05` | 16/288 sky | no |
| r1:7 r1:8 r1:9 | `ring1_06` | 16/288 sky | no |
| r2:0 r2:23 | `ring2_06` | 8/288 sky | no |
| r2:1 | `ring2_07` | 8/288 sky | no |
| r2:6 | `ring2_08` | 8/288 sky | no |
| r2:7 | `ring2_09` | 8/288 sky | no |
| r2:8 r2:9 | `ring2_10` | 8/288 sky | no |
| r2:10 r2:11 | `ring2_11` | 8/288 sky | no |
| r2:12 | `ring2_12` | 8/288 sky | no |
| r2:13 r2:14 r2:15 r2:16 | `ring2_13` | 8/288 sky | no |
| r3:28 r3:29 r3:30 r3:31 r3:0 r3:1 r3:2 r3:3 | `ring3_02` | 0/288 sky | no |
| r3:4 r3:5 r3:6 r3:7 | `ring3_03` | 0/288 sky | no |
| r3:16 r3:15 r3:14 r3:13 r3:12 r3:11 r3:10 r3:9 r3:8 | `ring3_04` | 0/288 sky | no |
| r3:17 r3:18 r3:19 r3:20 r3:21 r3:22 r3:23 | `ring3_05` | 0/288 sky | no |
| r3:25 r3:26 | `ring3_06` | 0/288 sky | no |
| r3:27 | `ring3_07` | 0/288 sky | no |
| seam O-U, the wall tile between (5,5) and (5,4) | `ou_arch` | -16/128 | all |
| seam U-walk, from (11,3) up to r3:24 | `uk_step` | -16/96 | all |

### Dead ends, payoffs and checkpoints

| at | dead end (cells from the solution) | payoff |
|---|---|---|
| a | (3,0), 15 (the south quarter, off the plaza's south opening) | **the super shotgun** and a box of shells, with a hell knight standing in front of them facing you as you come down (3,1): an ambush you see coming, and the weapon that changes every fight after it |
| s1 | (0,6), 8 (a branch of a) | a carved face (`MARBFAC4`) in the west wall: secret 1, backpack and green armor |
| c | (1,5), 8 (a branch of a) | a stimpack |
| b | (1,11), 6 (the north row, off the north loop) | **the chaingun** and a box of bullets; a shotgunner round the last bend |
| - | (4,8), 2 (the plaza's east stub) | a clip; seen as soon as you turn in |
| d | (15,3), 10 (the Undercroft east, off (9,1)) | **blue armor**, two spectres in the cell with it |
| s2 | (15,0), 9 (a branch of d) | a carved face in the south wall: secret 2, soulsphere |
| e | (9,0), 3 (a branch of d) | 4 shells |
| f | (5,3), 7 (the Undercroft loop, off the 4-way) | a medikit and 4 shells; an imp |
| g | (11,2), 3 (off (11,3), past the great well) | a box of shells and a medikit, in the great well's light; the home pad is in the well's east wall |
| h | r2:9, 5 (the walk's west half, the gate end) | a medikit and a box of shells |
| i | r2:10, 7 (the west half) | a hell knight standing in the lit end cell facing you (its sector `ring2_11` at 192), and 4 shells: an ambush you see coming |
| W | r1:7, 7 (the west half), past the west window at r1:8 | the west window: an overlook onto the bull's rump and the court; 4 shells |
| s3 | r3:3, 8 (the outer ring's north-east arc) | a carved face in the outer wall: secret 3, rocket launcher and a box of rockets |
| j | r3:17, 7 (the outer ring west of the step) | a box of bullets and a stimpack; a chaingunner round the bend before it |
| k | r3:7, 4 (the outer ring north) | a stimpack and armor bonuses |
| - | (4,6), (7,4), (10,2), (0,8), r3:26, r3:27, r2:23, r2:1, 1-2 cells | empty; short stubs, each seen from its mouth or one turn in |

The two windows not on a dead end are on the solution: the south window at r1:12 and the east window at r1:0.

**Checkpoints:** none. No keys or switches; the court gate opens by hand. The districts are solved in order because they are in a line.

### Wayfinding

- **Landmark: the bronze bull** in the court, shown only through three barred windows from the inner ring, each from a different side: head-on from the east (r1:0), the right flank from the south (r1:12, with the gate straight across), the rump from the west (r1:8). A window says which way you face and where on the circle you are, which MAP01's round obelisk couldn't. It is not visible over any wall: the court is closed by the walk's inner ring and its walls are one-sided. The court's light (208, sky) spills through each window into the ring-1 cell, so a window is found by its light.
- **District landmarks**: the plaza's fountain (home base, Old Walls); the two columns of daylight in the Undercroft (the little well at the end of the dark run, the great well beside the step up); the windows (walk).
- **Home base: the plaza**, a 512x512 sky court round a fountain, one cell in from the gate. Three of its four openings lead into the Old Walls; the east stub and the whole south quarter come back out through it, and the way on starts from it.
- **Districts: three**, each with its own grid, material, floor, ceiling and light (a row each in **Materials**): the Old Walls (square, grey `STONE`, 0, sky, 160), the Undercroft (skewed 2:1, brown `BSTONE2`, -32, a 128 ceiling, 112), the Bull's Walk (round, green `MARBLE1`, 0-16 rising inward, sky, 144-176 brightening inward). Inside each, sameness is the maze.
- **Junction marks**: in the Old Walls, a lamp pool (96x96, light 208, no height or flat change) at each of its 9 junctions. The Undercroft has none: it is the dark district. In the walk, the ring you are in is told by its floor flat, height and light.
- **Light as a tell**: the arches between districts are lit (176): "go to the light" finds the next district. Inside a district, no light tells the way on: that would solve the maze. The dead ends are at the district's light, except the lit ambush (i), an enticement on purpose. No light-amp visor.
- **The automap**: every wall draws (no `ML_DONTDRAW` in the maze), and a wall draws only once seen, because one-sided walls stop sight. No computer area map and no `ML_MAPPED`. The yard shows only the facade. Each window draws the court's ring of faces, its doors and the gate on the automap: earned information, from a window you had to find. A look across the court through a far window draws a sliver of the ring-1 cell behind it; nothing else draws ahead of the player.
- **Sound as a cue**: no switches. The teleport ambushes are heard arriving behind you (the Hunted effect); the court's gate is heard shutting.
- **A look before entering**: the labyrinth's facade from the yard (its extent, its gate, the horned face), and through the open gate the plaza and its fountain. Never the layout.

### Escape hatch, and crossing once

- **Escape**: the plaza is home, and from the Undercroft the home pad in the great well's niche (a `GATE4` pad in a lit niche, the set's code for "home") teleports you to the plaza. The lit arches lead back to the district you came from. Both lead back to ground already walked, never ahead.
- **Crossed once**: yard, Old Walls, Undercroft, walk, court, in a line. No key sends the player back. The home pad goes back, never forward, so it can't skip the maze.

### Monsters in the maze

Placed, mostly deaf, facing the way the player arrives, each on a passage where you meet it round a corner. UV; * marks HMP and UV only; easy keeps about 40% (21 of 53), and the baron is a hell knight on easy.

| where | monsters | role |
|---|---|---|
| plaza | 2 zombiemen (deaf, facing north and east, away from the gate) | the first shots, at range |
| (1,10) | imp (deaf, facing south toward (0,9)) | the serpentine's first corner |
| north loop (4,12), (5,12), (5,11) | 2 imps (deaf, facing west), shotgunner* (deaf, facing west) | the loop fight: circle the 6-cell loop |
| (4,9) | demon (deaf, facing west) | comes round the (3,9) bend at you |
| (5,7) | 2 zombiemen (one *, deaf, facing north) | fodder down the c5 run |
| (4,5) | chaingunner (deaf, facing east) | the debut: waits round the corner from (5,5), not down the run |
| south quarter (2,4), (1,2), (0,1) | imp (deaf), demon (deaf), imp* (deaf) | the false path's fights |
| (3,0) a | hell knight (deaf, facing north) | guards the super shotgun: an ambush seen coming |
| (0,11) | shotgunner (deaf, facing north) | guards the chaingun |
| (4,3), (4,1) | imp (deaf), shotgunner* (deaf) | the Undercroft's first corners |
| (8,0) little well | revenant (deaf, facing west down the y0 run) | the debut: seen in the light 768 away, with the corner at (4,1) as cover behind |
| (5,0) | demon*, spectre* (teleported in, awake) on W1 across (8,0)-(8,1) | the dread beat: something behind you in the dark |
| (8,2), (7,2) | 2 spectres (deaf) | the loop beside the 4-way |
| (9,2), (10,3) | shotgunner (deaf, facing south), imp (deaf, facing west) | before the step up |
| (12,2) great well | imp (awake) | bait in the light |
| (11,1), (13,0) | 2 demons (deaf) | the east vaults |
| (14,2) | cacodemon (awake) | drifts in the east vaults (it fits their 114-128 passages) |
| (15,3) d | 2 spectres (deaf, facing west) | guard the blue armor |
| (5,3) f | imp (deaf) | |
| r2:17 | imp (deaf, facing east) | the walk's first corner |
| r1:12, r1:13 | 2 imps (one *, deaf, facing the window) | player ambushes at the south window |
| r2:20 | hell knight (deaf, facing r2:19) | met round the east curve |
| r1:0 east window | revenant (deaf, facing r1:15) | at the window |
| r2:20 | revenant* (teleported in, awake) on W1 at r1:0 | behind you |
| r2:4, r2:5 | hell knight (deaf), chaingunner (deaf, facing r2:4) | the loop fight |
| r1:3 | shotgunner* (deaf, facing r2:5) | at the gate |
| west half r2:13, r2:10 i, r1:9, r2:15 | revenant (deaf), hell knight (deaf, in the lit end), 2 imps (deaf) | the other way round |
| r3:12 | cacodemon (awake) | drifts in the outer ring |
| r3:18 | chaingunner* (deaf, facing r3:19) | before j |
| r3:7 k | imp (deaf) | |
| court, north-west closet | 2 hell knights (one on easy) | the set piece |
| court, north-east closet | revenant, 2 imps (one *) | the set piece |
| court, south-west closet | baron of hell (hell knight on easy) | the Minotaur |

- **Width against the largest monster.** Old Walls passages 128 and plaza 512: demons go everywhere a player can. Undercroft passages 128 east-west and 114 square to the skewed walls: demons, spectres (92) and the cacodemon (94) fit. The walk's rings are 128 wide along their arcs; its ring-2 to ring-3 openings are 109-117 wide (cacodemons fit); seven of its ten ring-1 to ring-2 openings are 7.5 degrees, 84 wide at r640 and 92 at r704: imps, revenants, zombies, chaingunners and knights (80) pass, demons and cacodemons don't, so the cacodemon stays in the outer rings on purpose. The court's porches are 100-175 wide. No mancubus or arachnotron.
- **No pathfinding needed**: every placed monster is met where it stands, round the next corner. The two teleport ambushes arrive behind the player on a straight passage they just walked, so they reach the player without having to find the way.
- **Sight**: walls are one-sided, so no monster sees the player except down the passage they share. The court is empty until the gate (its monsters are in closed closets), so no monster sees the player through a window.
- **Sound zones**: `SOUND_BETWEEN` on both sides of the arch down (`walls05`/`ou_arch`/`vault01`) and the step up (`vault03`/`uk_step`/`ring3_01`); the gate (`d_gate`) and the court gate (`d_court`) are doors, shut. A shot in the Old Walls doesn't reach the Undercroft. The windows join the walk and the court, which is empty and whose closets are shut. Check with `scripts/tools/wake.py` from the plaza, (8,1) and r3:24.
- **Hitscan range**: the straight runs are short: the c5 run (5,9)-(5,5) is 896 end to end with no hitscanner at its end (the chaingunner is round the corner at (4,5)); the y0 run is 768 to the revenant, not a hitscanner; the walk's rings bend out of sight within two or three cells.
- **Health** is in the dead-end payoffs (c, f, g, h, j, k), on the solution at the plaza, the arch, (9,3), r3:24, r1:0 and r1:4, and the soulsphere in secret 2.

### Expected getting lost

- **The plaza, first choice**: three ways out. East is the 2-cell stub toward the goal (5 s). South is the south quarter: 25 cells with a 10-cell loop, 15 deep to the super shotgun; a player is lost here first, 60-150 s, and comes back out through the same opening. North is the way on.
- **The Old Walls serpentine**: north to the edge, round the north loop, the north row's false path to the chaingun (6 deep, 15-30 s), then back south down c5; the doubling back past the plaza's walls should cost 30-60 s and a first L press.
- **The Undercroft**: the dark run is no choice; the 4-way after the little well is. The east vaults (10 deep, two loops, the blue armor) are its main place to be lost, 60-120 s, with spectres you barely see; the loop beside the 4-way, 20-40 s. A second L press here: the skew bends the automap's lines away from the grid the player learned.
- **The walk**: 4 cells to the south window, then the choice east or west. Either way reaches the gate; the outer ring's arcs (j, k, s3) take 20-60 s each for a player who goes outward. 45-120 s in all.
- **Total first-play time in the maze: 6-10 minutes**, fights included; under 4 for a player who never takes a false path. Stalls outside the districts named here (in the yard, at the arch, at the step up, in the court) mean a cue is missing. A first play out in under 4 minutes with no L press means the maze is still too readable: see the top of doom-maze.

## Sketch

Drawn by `python3 scripts/tools/sketch.py levels/designs/bull_court.md`: no crossings; off-axis share of line length 0.49; 23 of 70 larger spaces axis-aligned (the Old Walls' 17 sectors and the plaza, the Undercroft's unsheared row `vault13`, the archive landing, the dais, the bull's body and secret 2's closet). The Old Walls and Undercroft are traced on 64-unit tiles from the graph in **Maze**, the Undercroft's then sheared (x' = x + (704 - y)/2 for y below 704, so every vertex stays whole); the walk is traced on polar tiles round (2240,1792), radii 512/640/704/832/896/1024, in 1.875-degree steps, so neighbouring sectors share every arc point. The court is `regular(2240, 1792, 448, 16)`; its eight porches run from its faces to the ring-1 cells' inner arcs.

**As built:** the block below is rewritten from `levels/bull_court.py` (`sketch.py --from-module`: off-axis share 0.47, 24 of 73 larger spaces axis-aligned) and drawn from it, so it is the map, no longer the plan as approved. The approved plan is in no commit (this doc was untracked when the build began); the changes from it are listed under **As built** at the end.

```sketch
# name        floor/ceil  tags        : outline (map units), generated from levels/bull_court.py
archive_back  80/192                   : -1216,1344 -1152,1344 -1152,1472 -1216,1472
arch_landing  64/192                   : -1152,1344 -960,1344 -960,1472 -1152,1472
stair1        16/192                   : -832,1344 -768,1344 -768,1472 -832,1472
stair2        32/192                   : -896,1344 -832,1344 -832,1472 -896,1472
stair3        48/192                   : -960,1344 -896,1344 -896,1472 -960,1472
yard          0/320       sky         : -128,640 -128,1312 -128,1344 -128,1472 -128,1504 -128,2176 -512,1920 -768,1536 -768,1472 -768,1344 -768,1280 -512,896
facade_hood   0/240                   : -128,1312 -120,1312 -120,1504 -128,1504
d_gate_alcove 0/112                   : -120,1344 -80,1344 -80,1472 -120,1472
d_gate        0/0         door        : -80,1344 -64,1344 -64,1472 -80,1472
d_gate_far    0/112                   : -64,1344 0,1344 0,1472 -64,1472
ou_arch       -16/128                   : 960,896 1088,896 1088,960 960,960
plaza         0/320       sky         : 192,1152 704,1152 704,1664 192,1664
ring1_01      16/288       sky         : 1970,1357 1984,1349 1999,1340 2014,1333 2029,1326 2044,1319 2060,1313 2075,1307 2091,1302 2107,1297 2124,1293 2140,1290 2157,1287 2173,1284 2190,1282 2207,1281 2223,1280 2240,1280 2257,1280 2273,1281 2290,1282 2307,1284 2323,1287 2340,1290 2356,1293 2373,1297 2389,1302 2405,1307 2420,1313 2436,1319 2451,1326 2466,1333 2481,1340 2496,1349 2510,1357 2578,1249 2560,1238 2542,1228 2523,1218 2504,1209 2485,1201 2465,1193 2488,1133 2466,1125 2444,1118 2422,1112 2400,1106 2385,1169 2365,1164 2344,1161 2324,1157 2303,1155 2282,1153 2261,1152 2240,1152 2219,1152 2198,1153 2177,1155 2156,1157 2136,1161 2115,1164 2095,1169 2080,1106 2058,1112 2036,1118 2014,1125 1992,1133 2015,1193 1995,1201 1976,1209 1949,1151 1929,1161 1908,1171 1888,1182 1868,1194 1902,1249
ring1_02      16/288       sky         : 2752,1792 2752,1809 2751,1825 2750,1842 2748,1859 2745,1875 2742,1892 2868,1917 2871,1896 2875,1876 2877,1855 2941,1861 2942,1838 2944,1815 2944,1792 2944,1769 2942,1746 2941,1723 2877,1729 2875,1708 2871,1688 2868,1667 2863,1647 2858,1626 2852,1606 2846,1586 2839,1567 2831,1547 2823,1528 2881,1501 2871,1481 2861,1460 2850,1440 2838,1420 2783,1454 2675,1522 2683,1536 2692,1551 2699,1566 2706,1581 2713,1596 2719,1612 2725,1627 2730,1643 2735,1659 2739,1676 2742,1692 2745,1709 2748,1725 2750,1742 2751,1759 2752,1775
ring1_03      16/288       sky         : 2742,1892 2739,1908 2735,1925 2730,1941 2725,1957 2719,1972 2713,1988 2706,2003 2699,2018 2692,2033 2683,2048 2675,2062 2783,2130 2838,2164 2850,2144 2861,2124 2871,2103 2881,2083 2823,2056 2831,2037 2839,2017 2846,1998 2852,1978 2858,1958 2863,1937 2868,1917
ring1_04      16/288       sky         : 2510,2227 2496,2235 2481,2244 2466,2251 2451,2258 2436,2265 2420,2271 2405,2277 2389,2282 2373,2287 2356,2291 2340,2294 2323,2297 2307,2300 2304,2300 2176,2300 2173,2300 2157,2297 2136,2423 2156,2427 2177,2429 2171,2493 2194,2494 2217,2496 2240,2496 2263,2496 2286,2494 2309,2493 2303,2429 2324,2427 2344,2423 2365,2420 2385,2415 2400,2478 2422,2472 2444,2466 2466,2459 2488,2451 2465,2391 2485,2383 2504,2375 2523,2366 2542,2356 2560,2346 2578,2335
ring1_05      16/288       sky         : 2124,2291 2107,2287 2091,2282 2075,2277 2060,2271 2044,2265 2029,2258 2014,2251 1999,2244 1984,2235 1970,2227 1902,2335 1868,2390 1888,2402 1908,2413 1929,2423 1949,2433 1976,2375 1995,2383 2015,2391 1992,2451 2014,2459 2036,2466 2058,2472 2080,2478 2095,2415
ring1_06      16/288       sky         : 1805,2062 1797,2048 1788,2033 1781,2018 1774,2003 1767,1988 1761,1972 1755,1957 1750,1941 1745,1925 1741,1908 1738,1892 1735,1875 1732,1859 1730,1842 1729,1825 1728,1809 1728,1792 1728,1775 1729,1759 1730,1742 1732,1725 1735,1709 1738,1692 1741,1676 1745,1659 1750,1643 1755,1627 1761,1612 1767,1596 1774,1581 1781,1566 1788,1551 1797,1536 1805,1522 1697,1454 1686,1472 1676,1490 1666,1509 1657,1528 1649,1547 1641,1567 1581,1544 1573,1566 1566,1588 1560,1610 1554,1632 1617,1647 1612,1667 1609,1688 1605,1708 1603,1729 1601,1750 1600,1771 1600,1792 1600,1813 1601,1834 1603,1855 1605,1876 1609,1896 1612,1917 1617,1937 1622,1958 1628,1978 1634,1998 1641,2017 1649,2037 1657,2056 1666,2075 1676,2094 1686,2112 1697,2130
ring2_01      8/288       sky         : 1992,1133 2014,1125 2036,1118 2058,1112 2080,1106 2103,1102 2125,1097 2148,1094 2171,1091 2194,1090 2217,1088 2240,1088 2263,1088 2286,1090 2309,1091 2322,964 2294,962 2299,898 2269,896 2240,896 2211,896 2181,898 2186,962 2158,964 2131,967 2104,971 2078,976 2051,982 2025,988 1998,996 1973,1004 1947,1013
ring2_02      8/288       sky         : 2355,1097 2377,1102 2400,1106 2422,1112 2444,1118 2466,1125 2488,1133 2509,1142 2531,1151 2551,1161 2572,1171 2592,1182 2612,1194 2631,1207 2650,1220 2669,1233 2687,1248 2704,1263 2721,1278 2738,1294 2754,1311 2769,1328 2784,1345 2799,1363 2900,1286 2883,1264 2866,1243 2914,1201 2894,1180 2874,1158 2852,1138 2831,1118 2789,1166 2768,1149 2746,1132 2725,1116 2702,1100 2679,1085 2656,1071 2632,1058 2608,1046 2583,1034 2558,1023 2533,1013 2507,1004 2482,996 2455,988 2429,982 2402,976 2376,971
ring2_03      8/288       sky         : 2799,1363 2812,1382 2825,1401 2838,1420 2850,1440 2861,1460 2871,1481 2881,1501 2998,1449 2986,1424 2974,1400 2961,1376 2947,1353 2932,1330 2916,1307 2900,1286
ring2_04      8/288       sky         : 2890,2061 2881,2083 2871,2103 2861,2124 2850,2144 2838,2164 2825,2183 2812,2202 2799,2221 2900,2298 2916,2277 2932,2254 2947,2231 2961,2208 2974,2184 2986,2160 2998,2135 3009,2110
ring2_05      8/288       sky         : 2799,2221 2784,2239 2769,2256 2754,2273 2738,2290 2721,2306 2704,2321 2687,2336 2669,2351 2650,2364 2631,2377 2612,2390 2592,2402 2572,2413 2551,2423 2531,2433 2509,2442 2488,2451 2466,2459 2444,2466 2422,2472 2400,2478 2377,2482 2355,2487 2376,2613 2402,2608 2429,2602 2455,2596 2482,2588 2507,2580 2533,2571 2558,2561 2583,2550 2608,2538 2632,2526 2656,2513 2679,2499 2702,2484 2725,2468 2746,2452 2768,2435 2789,2418 2831,2466 2852,2446 2874,2426 2894,2404 2914,2383 2866,2341 2883,2320 2900,2298
ring2_06      8/288       sky         : 2944,1792 2944,1815 2942,1838 2941,1861 3068,1874 3070,1846 3072,1819 3072,1792 3072,1765 3070,1738 3068,1710 3065,1683 3061,1656 3056,1630 3050,1603 3044,1577 3036,1550 3028,1525 3019,1499 2899,1544 2907,1566 2914,1588 2920,1610 2926,1632 2930,1655 2935,1677 2938,1700 2941,1723 2942,1746 2944,1769
ring2_07      8/288       sky         : 2935,1907 2930,1929 2926,1952 2920,1974 2914,1996 2907,2018 2899,2040 2890,2061 3009,2110 3019,2085 3028,2059 3036,2034 3044,2007 3050,1981 3056,1954 3061,1928
ring2_08      8/288       sky         : 2309,2493 2286,2494 2263,2496 2240,2496 2217,2496 2194,2494 2171,2493 2148,2490 2131,2617 2158,2620 2186,2622 2181,2686 2211,2688 2240,2688 2269,2688 2299,2686 2294,2622 2322,2620
ring2_09      8/288       sky         : 2148,2490 2125,2487 2103,2482 2080,2478 2058,2472 2036,2466 2014,2459 1992,2451 1947,2571 1973,2580 1998,2588 2025,2596 2051,2602 2078,2608 2104,2613 2131,2617
ring2_10      8/288       sky         : 1949,2433 1929,2423 1908,2413 1888,2402 1868,2390 1849,2377 1830,2364 1811,2351 1793,2336 1776,2321 1759,2306 1742,2290 1726,2273 1711,2256 1696,2239 1597,2320 1614,2341 1633,2361 1652,2380 1671,2399 1691,2418 1712,2435 1734,2452 1755,2468 1778,2484 1801,2499 1824,2513 1848,2526 1872,2538 1897,2550
ring2_11      8/288       sky         : 1668,2202 1655,2183 1642,2164 1630,2144 1619,2124 1609,2103 1599,2083 1590,2061 1581,2040 1573,2018 1566,1996 1560,1974 1554,1952 1550,1929 1545,1907 1542,1884 1415,1901 1419,1928 1424,1954 1430,1981 1436,2007 1444,2034 1452,2059 1461,2085 1471,2110 1482,2135 1494,2160 1506,2184 1519,2208 1533,2231 1548,2254 1564,2277
ring2_12      8/288       sky         : 1542,1884 1539,1861 1538,1838 1536,1815 1536,1792 1536,1769 1538,1746 1539,1723 1542,1700 1415,1683 1412,1710 1410,1738 1346,1733 1344,1763 1344,1792 1344,1821 1346,1851 1410,1846 1412,1874 1415,1901
ring2_13      8/288       sky         : 1542,1700 1545,1677 1550,1655 1554,1632 1560,1610 1566,1588 1573,1566 1581,1544 1590,1523 1599,1501 1609,1481 1619,1460 1630,1440 1642,1420 1655,1401 1668,1382 1681,1363 1696,1345 1711,1328 1726,1311 1742,1294 1759,1278 1776,1263 1793,1248 1811,1233 1830,1220 1849,1207 1868,1194 1888,1182 1908,1171 1929,1161 1949,1151 1897,1034 1872,1046 1848,1058 1824,1071 1801,1085 1778,1100 1755,1116 1734,1132 1712,1149 1691,1166 1671,1185 1652,1204 1633,1223 1614,1243 1597,1264 1580,1286 1564,1307 1548,1330 1533,1353 1519,1376 1506,1400 1494,1424 1482,1449 1471,1474 1461,1499 1452,1525 1444,1550 1436,1577 1430,1603 1424,1630 1419,1656 1415,1683
ring3_01      0/288       sky         : 2152,900 2181,898 2211,896 2240,896 2269,896 2299,898 2328,900 2340,773 2307,770 2274,769 2240,768 2206,769 2173,770 2140,773
ring3_02      0/288       sky         : 3136,1792 3136,1821 3134,1851 3132,1880 3128,1909 3124,1938 3119,1967 3113,1995 3105,2024 3097,2052 3088,2080 3079,2108 3068,2135 3056,2162 3044,2188 3030,2214 3016,2240 3001,2265 2985,2290 2968,2314 2951,2337 3052,2415 3072,2388 3091,2361 3110,2333 3127,2304 3143,2275 3158,2245 3173,2215 3186,2184 3198,2153 3210,2121 3220,2089 3229,2057 3237,2025 3244,1992 3250,1959 3255,1926 3259,1892 3262,1859 3263,1826 3264,1792 3263,1758 3262,1725 3259,1692 3255,1658 3250,1625 3244,1592 3237,1559 3229,1527 3220,1495 3210,1463 3198,1431 3186,1400 3173,1369 3158,1339 3143,1309 3127,1280 3110,1251 3091,1223 3072,1196 3052,1169 3032,1142 3010,1117 2987,1092 2964,1068 2940,1045 2915,1022 2890,1000 2808,1099 2831,1118 2852,1138 2874,1158 2894,1180 2914,1201 2933,1224 2951,1247 2968,1270 2985,1294 3001,1319 3016,1344 3030,1370 3044,1396 3056,1422 3068,1449 3079,1476 3088,1504 3097,1532 3105,1560 3113,1589 3119,1617 3124,1646 3128,1675 3132,1704 3134,1733 3136,1763
ring3_03      0/288       sky         : 2914,2383 2894,2404 2874,2426 2852,2446 2831,2466 2808,2485 2785,2503 2762,2520 2738,2537 2713,2553 2688,2568 2662,2582 2636,2596 2610,2608 2583,2620 2556,2631 2528,2640 2500,2649 2472,2657 2443,2665 2415,2671 2386,2676 2357,2680 2374,2807 2407,2802 2440,2796 2473,2789 2505,2781 2537,2772 2569,2762 2601,2750 2632,2738 2663,2725 2693,2710 2723,2695 2752,2679 2781,2662 2809,2643 2836,2624 2863,2604 2890,2584 2915,2562 2940,2539 2964,2516 2987,2492 3010,2467
ring3_04      0/288       sky         : 2299,2686 2269,2688 2240,2688 2211,2688 2181,2686 2152,2684 2123,2680 2094,2676 2065,2671 2037,2665 2008,2657 1980,2649 1952,2640 1924,2631 1897,2620 1870,2608 1844,2596 1818,2582 1792,2568 1767,2553 1742,2537 1718,2520 1695,2503 1672,2485 1649,2466 1628,2446 1606,2426 1586,2404 1566,2383 1547,2360 1529,2337 1512,2314 1495,2290 1479,2265 1464,2240 1450,2214 1436,2188 1424,2162 1412,2135 1401,2108 1392,2080 1383,2052 1375,2024 1367,1995 1361,1967 1356,1938 1352,1909 1348,1880 1346,1851 1344,1821 1344,1792 1344,1763 1346,1733 1218,1725 1217,1758 1216,1792 1217,1826 1218,1859 1221,1892 1225,1926 1230,1959 1236,1992 1243,2025 1251,2057 1260,2089 1270,2121 1282,2153 1294,2184 1307,2215 1322,2245 1337,2275 1353,2304 1370,2333 1389,2361 1408,2388 1428,2415 1448,2442 1470,2467 1493,2492 1516,2516 1540,2539 1565,2562 1590,2584 1617,2604 1644,2624 1671,2643 1699,2662 1728,2679 1757,2695 1787,2710 1817,2725 1848,2738 1879,2750 1911,2762 1943,2772 1975,2781 2007,2789 2040,2796 2073,2802 2106,2807 2140,2811 2173,2814 2206,2815 2240,2816 2274,2815 2307,2814
ring3_05      0/288       sky         : 1352,1675 1356,1646 1361,1617 1367,1589 1375,1560 1383,1532 1392,1504 1401,1476 1412,1449 1424,1422 1436,1396 1450,1370 1464,1344 1479,1319 1495,1294 1512,1270 1529,1247 1547,1224 1566,1201 1586,1180 1606,1158 1628,1138 1649,1118 1672,1099 1695,1081 1718,1064 1742,1047 1767,1031 1792,1016 1818,1002 1844,988 1870,976 1897,964 1924,953 1952,944 1980,935 2008,927 2037,919 2065,913 2094,908 2123,904 2152,900 2140,773 2106,777 2073,782 2040,788 2007,795 1975,803 1943,812 1911,822 1879,834 1848,846 1817,859 1787,874 1757,889 1728,905 1699,922 1671,941 1644,960 1617,980 1590,1000 1565,1022 1540,1045 1516,1068 1493,1092 1470,1117 1448,1142 1428,1169 1408,1196 1389,1223 1370,1251 1353,1280 1337,1309 1322,1339 1307,1369 1294,1400 1282,1431 1270,1463 1260,1495 1251,1527 1243,1559 1236,1592 1230,1625 1225,1658
ring3_06      0/288       sky         : 2328,900 2357,904 2386,908 2415,913 2443,919 2472,927 2500,935 2528,944 2556,953 2583,964 2610,976 2636,988 2693,874 2663,859 2632,846 2601,834 2569,822 2537,812 2505,803 2473,795 2440,788 2407,782 2374,777 2340,773
ring3_07      0/288       sky         : 2688,1016 2713,1031 2738,1047 2762,1064 2785,1081 2808,1099 2890,1000 2863,980 2836,960 2809,941 2781,922 2752,905
vault01       -32/96                    : 1120,0 1888,0 1824,128 1184,128 1152,192 1344,192 1184,512 992,512 896,704 896,768 1088,768 1088,896 768,896 768,704 928,384 1120,384 1152,320 960,320
vault02       -32/96                    : 1312,384 1632,384 1536,576 1600,576 1824,128 1952,128 1664,704 1344,704 1440,512 1248,512
vault03       -32/96                    : 1920,192 2176,192 2112,320 2048,320 1920,576 2368,576 2304,704 1728,704 1920,320 1856,320
vault04       -32/96                    : 2080,0 2400,0 2304,192 2176,192 2208,128 2016,128
vault05       -32/96                    : 2176,192 2368,192 2464,0 3168,0 3072,192 3264,192 3200,320 2880,320 2976,128 2528,128 2432,320 2112,320
vault06       -32/96                    : 2112,320 2240,320 2144,512 2016,512
vault07       -32/96                    : 2272,384 2464,384 2400,512 2208,512
vault08       -32/96                    : 2560,192 2880,192 2784,384 2976,384 2816,704 2304,704 2400,512 2528,512 2496,576 2752,576 2784,512 2592,512 2688,320 2624,320 2592,384 2464,384
vault09       -32/96                    : 3232,0 3360,0 3264,192 3136,192
vault10       -32/96                    : 3072,320 3200,320 3008,704 2880,704
vault11       -32/96                    : 1024,576 1216,576 1248,512 1376,512 1280,704 960,704
vault12       -32/96                    : 1408,192 1792,192 1728,320 1472,320 1440,384 1312,384
vault13       -32/96                    : 1088,768 1472,768 1472,896 1088,896
walls01       0/256       sky         : 0,1344 192,1344 192,1472 0,1472
walls02       0/256       sky         : 128,1728 384,1728 384,1664 512,1664 512,1856 128,1856
walls03       0/256       sky         : 0,1728 128,1728 128,1920 512,1920 512,2112 704,2112 704,2304 576,2304 576,2240 384,2240 384,2048 0,2048
walls04       0/256       sky         : 704,2112 960,2112 960,2240 704,2240
walls05       0/256       sky         : 576,1728 960,1728 960,960 1088,960 1088,1856 704,1856 704,1920 1088,1920 1088,2240 960,2240 960,2048 576,2048
walls06       0/256       sky         : 0,0 512,0 512,192 576,192 576,0 704,0 704,320 384,320 384,128 128,128 128,192 0,192
walls07       0/256       sky         : 0,192 320,192 320,384 704,384 704,704 192,704 192,576 576,576 576,512 192,512 192,320 0,320
walls08       0/256       sky         : 0,2112 320,2112 320,2240 128,2240 128,2304 704,2304 704,2432 0,2432
walls09       0/256       sky         : 0,320 128,320 128,576 192,576 192,704 0,704
walls10       0/256       sky         : 0,768 192,768 192,896 128,896 128,1088 0,1088
walls11       0/256       sky         : 0,1088 128,1088 128,1280 0,1280
walls12       0/256       sky         : 0,1536 128,1536 128,1728 0,1728
walls13       0/256       sky         : 192,704 320,704 320,768 704,768 704,1088 512,1088 512,1152 384,1152 384,960 576,960 576,896 192,896
walls14       0/256       sky         : 128,960 320,960 320,1088 128,1088
walls15       0/256       sky         : 704,2304 960,2304 960,2240 1088,2240 1088,2432 704,2432
walls16       0/256       sky         : 768,960 960,960 960,1088 896,1088 896,1280 768,1280
walls17       0/256       sky         : 704,1344 896,1344 896,1664 768,1664 768,1472 704,1472
well_great    -32/320       sky         : 2464,384 2592,384 2576,416 2544,480 2528,512 2400,512
well_little   -32/320       sky         : 1888,0 2016,0 1952,128 1824,128
lamp0_1       0/256       sky         : 16,208 112,208 112,304 16,304
lamp0_5       0/256       sky         : 16,976 112,976 112,1072 16,1072
lamp0_9       0/256       sky         : 16,1744 112,1744 112,1840 16,1840
lamp1_3       0/256       sky         : 208,592 304,592 304,688 208,688
lamp1_4       0/256       sky         : 208,784 304,784 304,880 208,880
lamp3_11      0/256       sky         : 592,2128 688,2128 688,2224 592,2224
lamp3_12      0/256       sky         : 592,2320 688,2320 688,2416 592,2416
lamp5_5       0/256       sky         : 976,976 1072,976 1072,1072 976,1072
lamp5_11      0/256       sky         : 976,2128 1072,2128 1072,2224 976,2224
fountain      -16/320       liquid sky  : 411,1319 485,1319 537,1371 537,1445 485,1497 411,1497 359,1445 359,1371
spout         96/320       sky         : 436,1378 460,1378 478,1396 478,1420 460,1438 436,1438 418,1420 418,1396
hood_o        0/128                   : -8,1168 0,1168 0,1264 -8,1264
d_sec_o       0/0         door        : -24,1184 -8,1184 -8,1248 -24,1248
sec_o         0/128       secret      : -120,1152 -24,1152 -24,1280 -120,1280
d_sec_u       -32/-32       door        : 3264,-16 3328,-16 3328,0 3264,0
sec_u         -32/96        secret      : 3232,-144 3360,-144 3360,-16 3232,-16
hood_k        0/128                   : 3127,2304 3110,2333 3091,2361 3072,2388 3052,2415 3059,2420 3079,2393 3098,2365 3116,2337 3134,2308
d_sec_k       0/0         door        : 3116,2337 3098,2365 3079,2393 3092,2402 3111,2374 3130,2345
sec_k         0/128       secret      : 3164,2286 3148,2316 3130,2345 3111,2374 3092,2402 3071,2430 3050,2457 3137,2528 3160,2498 3183,2468 3205,2436 3225,2405 3245,2372 3263,2339
home_pad      -24/64                    : 2576,416 2544,480 2592,480 2624,416
uk_step       -16/96                    : 2112,704 2240,704 2307,770 2274,769 2240,768 2206,769 2173,770
tube_u        312/320                   : 1920,-16 1984,-16 1984,0 1920,0
d_amb_u       312/312       door        : 1920,-32 1984,-32 1984,-16 1920,-16
amb_u         312/440                   : 1792,-352 2112,-352 2112,-32 1792,-32
tube_w        280/288                   : 3262,1725 3263,1758 3264,1792 3263,1826 3262,1859 3278,1860 3279,1826 3280,1792 3279,1758 3278,1724
d_amb_w       280/280       door        : 3278,1724 3279,1758 3280,1792 3279,1826 3278,1860 3294,1861 3295,1827 3296,1792 3295,1757 3294,1723
amb_w         280/408                   : 3240,1453 3251,1485 3260,1519 3268,1552 3276,1586 3282,1620 3287,1654 3291,1688 3294,1723 3295,1757 3296,1792 3295,1827 3294,1861 3291,1896 3287,1930 3282,1964 3276,1998 3268,2032 3260,2065 3251,2099 3240,2131 3528,2229 3541,2187 3554,2144 3564,2101 3574,2057 3582,2014 3588,1970 3593,1925 3597,1881 3599,1836 3600,1792 3599,1748 3597,1703 3593,1659 3588,1614 3582,1570 3574,1527 3564,1483 3554,1440 3541,1397 3528,1355
win_e         48/144                   : 2679,1705 2679,1879 2745,1875 2748,1859 2750,1842 2751,1825 2752,1809 2752,1792 2752,1775 2751,1759 2750,1742 2748,1725 2745,1709
win_s         48/144                   : 2153,1353 2327,1353 2323,1287 2307,1284 2290,1282 2273,1281 2257,1280 2240,1280 2223,1280 2207,1281 2190,1282 2173,1284 2157,1287
win_w         48/144                   : 1801,1879 1801,1705 1735,1709 1732,1725 1730,1742 1729,1759 1728,1775 1728,1792 1728,1809 1729,1825 1730,1842 1732,1859 1735,1875
d_cl_ne       -48/-48       door        : 2612,2041 2489,2164 2538,2208 2552,2198 2565,2188 2578,2177 2590,2166 2602,2154 2614,2142 2625,2130 2636,2117 2646,2104 2656,2090
closet_ne     -48/80                    : 2656,2090 2646,2104 2636,2117 2625,2130 2614,2142 2602,2154 2590,2166 2578,2177 2565,2188 2552,2198 2538,2208 2613,2312 2630,2300 2646,2287 2662,2273 2677,2259 2693,2245 2707,2229 2721,2214 2735,2198 2748,2182 2760,2165
d_cl_nw       -48/-48       door        : 1991,2164 1868,2041 1824,2090 1834,2104 1844,2117 1855,2130 1866,2142 1878,2154 1890,2166 1902,2177 1915,2188 1928,2198 1942,2208
closet_nw     -48/80                    : 1942,2208 1928,2198 1915,2188 1902,2177 1890,2166 1878,2154 1866,2142 1855,2130 1844,2117 1834,2104 1824,2090 1720,2165 1732,2182 1745,2198 1759,2214 1773,2229 1787,2245 1803,2259 1818,2273 1834,2287 1850,2300 1867,2312
d_cl_sw       -48/-48       door        : 1868,1543 1991,1420 1942,1376 1928,1386 1915,1396 1902,1407 1890,1418 1878,1430 1866,1442 1855,1454 1844,1467 1834,1480 1824,1494
closet_sw     -48/80                    : 1824,1494 1834,1480 1844,1467 1855,1454 1866,1442 1878,1430 1890,1418 1902,1407 1915,1396 1928,1386 1942,1376 1867,1272 1850,1284 1834,1297 1818,1311 1803,1325 1787,1339 1773,1355 1759,1370 1745,1386 1732,1402 1720,1419
gate_hood     16/256                   : 2176,2292 2304,2292 2304,2300 2176,2300
gate_out      16/128                   : 2176,2276 2304,2276 2304,2292 2176,2292
d_court       16/16        door        : 2176,2260 2304,2260 2304,2276 2176,2276
gate_in       16/128                   : 2176,2231 2304,2231 2304,2260 2176,2260
gstep1        0/384       sky         : 2176,2167 2304,2167 2304,2231 2176,2231
gstep2        -24/384       sky         : 2176,2103 2304,2103 2304,2167 2176,2167
ex_lintel     -40/104                   : 2505,1436 2595,1527 2607,1515 2584,1493 2539,1448 2516,1425
ex_alcove     -40/88                    : 2516,1425 2539,1448 2584,1493 2607,1515 2618,1504 2527,1414
d_exit        -40/-40       door        : 2527,1414 2618,1504 2629,1493 2539,1402
ex_far        -40/88                    : 2539,1402 2629,1493 2641,1482 2550,1391
exit_room     -40/104                   : 2533,1374 2550,1391 2641,1482 2657,1498 2765,1391 2737,1363 2725,1351 2680,1306 2669,1295 2641,1267
ex_niche      -40/88                    : 2680,1306 2725,1351 2737,1340 2691,1295
court         -48/384       sky         : 2153,1353 2327,1353 2489,1420 2505,1436 2595,1527 2612,1543 2679,1705 2679,1879 2612,2041 2489,2164 2327,2231 2304,2231 2304,2103 2176,2103 2176,2231 2153,2231 1991,2164 1868,2041 1801,1879 1801,1705 1868,1543 1991,1420
dais          -32/384       sky         : 2080,1696 2432,1696 2432,1888 2080,1888
bull_body     80/384       sky         : 2112,1744 2336,1744 2336,1840 2112,1840
bull_head     112/384       sky         : 2336,1752 2400,1752 2400,1832 2336,1832
horn_n        176/384       sky         : 2360,1832 2392,1832 2392,1864 2360,1864
horn_s        176/384       sky         : 2360,1720 2392,1720 2392,1752 2360,1752
* -1056,1408 start (facing east, down the archive stair)
* -640,1408 shotgun, 2 shells
* 448,1488 home base: the fountain; medikit
* 448,1984 4 shells
* 1024,1600 clip
* 1024,1216 box of shells
* 832,1024 chaingunner (round the corner)
* 640,64 a: super shotgun, box of shells, hell knight
* 256,2176 b: chaingun, box of bullets
* 256,1024 c: stimpack
* -8,1216 secret 1: carved face (backpack, green armor)
* 832,1600 clip (the east stub)
* 1024,928 4 shells, stimpack
* 1920,64 little well: revenant in the light; box of shells
* 1872,160 W1: demon + spectre teleport in behind (5,0)
* 1056,640 f: medikit, 4 shells
* 2112,64 e: 4 shells
* 2304,448 g: box of shells, medikit
* 2496,448 great well
* 2584,448 home pad (to the plaza)
* 2976,640 d: blue armor, 2 spectres
* 3296,-8 secret 2: carved face (soulsphere)
* 1824,640 medikit
* 2240,832 IN: the walk (medikit)
* 2240,1310 south window: the bull's flank, the gate beyond
* 2240,1216 box of shells
* 2720,1792 east window: the bull's head
* 2816,1792 W1: revenant teleports in behind (r2:20); medikit, 4 shells
* 1760,1792 west window: the bull's rump
* 2240,2368 box of shells, medikit
* 2240,2231 W1: closets open; W1 on the stair's step lines: gate shuts (opens again 30 s)
* 1697,2335 h: medikit, box of shells
* 1575,2176 i: hell knight in a lit end, 4 shells
* 1298,1605 j: box of bullets, stimpack
* 2427,2734 k: stimpack, armor bonuses
* 3098,2365 secret 3: carved face (rocket launcher, box of rockets)
* 2224,1792 the bull
* 2714,1317 exit switch (under EXITSIGN)
* 1952,-192 closet: demon + spectre, teleport to (5,0)
* 3448,1792 closet: revenant, teleport to r2:20
* 1833,1385 baron (the minotaur)
* 1833,2199 2 hell knights
* 2647,2199 revenant, 2 imps
* 2016,640 4 shells
```

## Materials

| Area | Walls | Trim | Flats (floor / ceiling) | Reason |
|---|---|---|---|---|
| Archive stair and landing | `BRICK7` | `SUPPORT3` at the landing's arch | `FLAT5_1` / `CEIL1_1` | MAP02's archive brick: where you came from. The bars on the landing are `MIDBARS3`. |
| Forecourt and gate | `STONE` (the facade and the yard's walls are the labyrinth's forecourt); the gate `BIGDOOR6` | `SUPPORT3` either side of the gate; `MARBFAC3` (the horned face) over it, framed in `SUPPORT3` | `FLOOR0_5` / `F_SKY1`; gate `FLOOR0_5` / `CEIL5_1` | The labyrinth's stone, seen whole once, from outside. The horned face marks every door into the bull's court. |
| Old Walls (district 1), plaza, lamp pools | `STONE` | `SUPPORT3` only at the arch down | `FLOOR0_5` / `F_SKY1`; lamp pools the same (light only) | Grey ashlar under the sky: the old maze, one material throughout; the plaza is the same place, told apart by its size and fountain. Most-used wall texture. |
| Fountain | basin rim `MARBLE1`; spout `MARBFAC2` (a face that spouts) | - | `FWATER1` / `F_SKY1`; spout top `FLOOR7_2` | The home base's one object, in the walk's marble: a hint of where the maze goes. |
| Arch down, step up | `SUPPORT3` jambs, the passage walls in the lower district's material | the jambs | `FLAT1_2` / `CEIL5_2` | A lit arch with trim is the code for a district's door. |
| Undercroft (district 2) | `BSTONE2` | - | `FLAT1_2` / `CEIL5_2` | Brown cobble vaults, low and dark, on the skew: nothing like the grey maze above. |
| Wells, home pad | `BSTONE2`; the pad niche `BSTONE3` (its sconce lights the pad) framed in `SUPPORT3` | `SUPPORT3` round the niche | wells `FLAT1_2` / `F_SKY1`; pad `GATE4` / `CEIL5_2` | Daylight in the dark; the pad's flat is the set's "home" mark. |
| Bull's Walk (district 3) | `MARBLE1` | `SUPPORT3` on the window and gate porches' jambs | ring 3 `FLOOR7_2`, ring 2 `DEM1_5`, ring 1 `DEM1_6` / `F_SKY1` | Green marble round the court; each ring has its own floor (and height, so rule 1 holds), so the floor says which ring you are in. |
| Windows | `MARBLE1` reveals; `MIDBARS3` bars on the court side | `SUPPORT3` jambs | sill `DEM1_6` / `CEIL5_1` | A view, never a way. |
| Court gate | porch `MARBLE1`; door `BIGDOOR6` under `MARBFAC3` | `SUPPORT3`; `DOORTRAK` on the door's sides | `DEM1_6` / `CEIL5_1` | The horned face again: the bull's door. |
| Court (set piece) | `MARBLE2` (marble with the skull frieze); the three closet doors `MARBLE2` too | `SUPPORT3` only at the gate and the exit door | `FLOOR7_2` / `F_SKY1`; gate stair `FLOOR7_2` | The court's own marble, a step up from the walk's. Its closets are walls that open: the code broken once. |
| The bull | body `BRONZE2`, head `BRONZE2` with `MARBFAC3` on its east face, horns `BRONZE1` | - | dais `GATE3` (glowing) / `F_SKY1`; body, head, horns tops `FLOOR7_2` | The landmark: the only metal in the labyrinth, the horned face on its head end so the head reads from the east window. |
| Closets | `MARBLE2` | - | `FLOOR7_2` / `CEIL5_1` | Rooms behind the court's walls. |
| Exit door and room | door `BIGDOOR7` under `EXITSIGN`; room `MARBLE1`; switch `SW1MARB` under `EXITSIGN` | `SUPPORT3` | `FLOOR7_2` / `CEIL5_1` | The way out of the labyrinth. |
| Secret closets | the district's material; the door `MARBFAC4` | `SUPPORT3` round the face | the district's flats | The carved face is the set's secret language. |

## Secrets

1. **The carved face in the Old Walls** (secret 1): the west wall of (0,6), the end of a branch of the south quarter, 8 cells off the route: a grey marble face (`MARBFAC4`) in the `STONE`, framed in `SUPPORT3`. Reward: backpack and green armor.
2. **The carved face in the Undercroft** (secret 2): the south wall of (15,0), its far south-east corner, 9 cells off the route. Reward: soulsphere.
3. **The carved face in the outer ring** (secret 3): the outer wall of r3:3, the end of the outer ring's north-east arc, 8 cells off the route. Reward: rocket launcher and a box of rockets, for the court.

## Targets

| Target | Plan | Where it comes from |
|---|---|---|
| Distinct floor heights ≥ 15 [23] | 15 | Court and closets -48; exit room -40; Undercroft, wells and dais -32; gate stair's lower step and home pad -24; arches, step up and fountain -16; Old Walls, plaza, yard, ring 3 and gate stair's upper step 0; ring 2 8; ring 1 and the gate porch 16; the archive stair 16, 32, 48 (and the window sills 48); its landing 64; the bull's body 80, the spout 96, its head 112 and horns 176. Every one is a step, a stair, a view or the statue. |
| Secrets ≥ 2 [4] | 3 | The three carved faces. |
| Light-effect sectors ≥ 3 [9] | 4 | The little well (flicker), the great well (glow), the dais (glow), the exit room (blink). |
| Deaf share (UV) ≥ 0.2 [0.42] | about 0.77 | 41 of 53: every placed monster in the maze. Awake: the three teleported in, the two cacodemons, the great well's bait imp, and the court's six. |
| Most-used wall texture 0.2–0.45 [0.3] | about 0.41 | Estimated from the sketch (line length times wall height): `MARBLE1` about 0.41 (the walk), `STONE` about 0.39 (the Old Walls and the yard), `BSTONE2` about 0.14, `MARBLE2` about 0.04. If the build puts `MARBLE1` above 0.45, face the outer ring's outer wall in `MARBLE3` (same family); if `STONE`, line the yard's side walls in `BRICK7` (the palace) and keep `STONE` for the facade. |
| Rule-2 seams with a border ≥ 0.5 [0.31] | most | Materials change only at the arch down and the step up (`SUPPORT3` jambs), the gate and court gate (`SUPPORT3`, `DOORTRAK`), the windows (`SUPPORT3`), the pad niche and the secret faces (`SUPPORT3`); each district is one material. |
| Off-axis share ≥ 0.11 [0.23] | 0.49 (sketch) | The walk's rings and the court (a centre), the Undercroft's skew (a second grid), the yard's angled walls. The Old Walls are square on purpose. |
| Axis-aligned share of rooms ≥ 128×128 ≤ 0.5 [0.39] | 0.33 (23/70, sketch) | The Old Walls' sectors and the plaza (the square district, on purpose), one Undercroft row, the archive landing, the dais and body, one secret closet. |
| Lowest ammo ratio near the route (UV) ≥ 1.2 [0.65] | about 1.4 on the route with the shotgun alone, 2.0 with the super shotgun; about 2.1 for the whole map | Route ammo: pistol 50 bullets, the shotgun and 8 shells in the yard, 4 shells, a clip and a box of shells in the Old Walls (before about 500 HP of Old Walls monsters); 4 shells at the arch, a box in the little well, 4 shells at (10,3) (before about 1,100 HP); a box at r1:12, 4 at r1:0, a box at r1:4 (before about 1,900 HP in the walk and the court's 2,400). About 112 shells and 60 bullets on the route against about 5,900 HP; about 190 shells, 190 bullets and 7 rockets in all against about 9,300 HP. |
| Health | about 26 per 1,000 HP [40], 37 with the soulsphere | Medikits at the plaza, (9,3), r3:24, r1:0, r1:4, f, g, h; stimpacks at the arch, c, j, k; green armor (secret 1), blue armor (d). Tighter than MAP02, on purpose: the bots ended MAP02 with lots to spare. |
| Excursion share [0.21] | about 0.25-0.35 | The maze's false paths (see **Excursions**). |

**As built** (`python3 -m levels bull_court`, no `ERROR` lines and no warnings): distinct floor heights 17 (met; the two ambush closets' floors at 312 and 280, which no player reaches, are two of them, so 15 that a player stands on); secrets 3; light-effect sectors 4; deaf share (UV) 0.77; most-used wall texture 0.40 (`MARBLE1`); rule-2 seams with a border 0.88 (no unbordered seam listed); off-axis share 0.48; axis-aligned share of rooms 0.32; excursion share 0.30, four excursions of 2%+ (the south quarter 10%, the walk's west half 6%, the Undercroft's east vaults 4%, the outer ring's north-east arc to secret 3 2%; the north row and the Undercroft loop are under 512 walking units off the route). Easy keeps 23 of 53 monsters (0.43), not 21.

- **Lowest ammo ratio near the route (UV): 1.25 on the detour curve, 2.35 taking everything** (met, after a change). The plan's 1.4 counted only the route's monsters (about 5,900 HP); the build's curve engages all 53 (9,260 HP), because in a connected maze every monster can walk to the route, and the first build came out at 1.04. A box of shells at (3,9), 4 shells at (9,1) and 4 at r2:2, all on the route, bring it to 1.25. Health the route affords: 29 per 1,000 HP (37 with everything); the curve's health column ends at 100. No static warning: no leg short, no long-range hitscan, no start under fire, and both traps (the closets, 2,420 HP; the r1:0 revenant, 300) release less than the 4,700 ammo damage carried.
- **4 shells at (1,3)**, beside the doc's pickups: on two fight seeds of three the bot came to the knight at (3,0) with 14 shells against the south quarter's 770 HP. It still died there on those seeds (see **Playtest**), fighting, not starved.

## Build risks

- **Generate the maze, don't copy it.** Three tracers: 64-unit tiles for the Old Walls; the same tiles sheared (x' = x + (704 - y)/2 below y 704) for the Undercroft; polar tiles round (2240,1792) for the walk (radii 512, 640, 704, 832, 896, 1024; steps of 1.875 degrees; points rounded the way `levels/model.py`'s `arc()` rounds them). The module should hold the graph in **Maze** and trace it; the sketch's outlines are the reference to compare with, tile by tile.
- **Sheared walls.** The Undercroft's north-south walls run 2:1; doors aren't on them, but `STONE`-style horizontal alignment on `BSTONE2` must stay continuous along the slants (rule 3). The secret door and the home pad niche are on an axis-aligned wall and a slanted wall respectively: hand-build the niche.
- **Polar walls.** The rings' arcs are chords every 1.875 degrees (about 17-34 long): many short lines, all `MARBLE1`; check the x-offsets run on round each arc. The radial walls between cells are 3.75 degrees of void: 33 thick at r512, 67 at r1024.
- **Doors on angled faces.** The court gate, the three closet doors and the exit door sit on 16-gon faces (porches 73 deep, 100 wide at the ring and 175 at the court): hand-built with `door()`. A door picture must fill its wall: put a 128-wide door in the porch's middle with `MARBLE1` jambs, as MAP02's exit door was built in its face's frame. Secret 3's door is on an arc: hand-built.
- **Narrow radial links.** Seven ring-1 to ring-2 openings are 84 wide at their inner end. A player passes; check the walk doesn't catch on their corners (doom-fps snags), and widen ring 1's cells (or narrow its radial walls) if it does. They also keep demons and cacodemons out of ring 1; keep that.
- **The court gate shuts for the fight**: W1 door close on the court's north face line, opening again 30 s later (`W1_DOOR_CLOSE_30`, as MAP02's grille), and the same crossing opens the three closets (a second line just inside, since one line holds one action).
- **Teleport ambushes**: two closets outside the map (`ML_DONTDRAW` on their lines) with teleport destinations at (5,0) and r2:20, fired by W1 lines across (8,0)-(8,1) and at r1:0. Check they arrive behind the player, not in front.
- **The home pad**: a WR teleport line across the niche's mouth, destination in the plaza facing east. Monsters can use it too; the niche is off the well's passage, so few will.
- **Wall-following**: the walk's loop round the court is what keeps the court gate off a wall-follower's wall; check in the engine that a right-hand and a left-hand follower from the labyrinth's entrance never enter the gate cell's porch.
- **Automap**: check in a port that a full turn in each window draws the court and nothing beyond its far windows but slivers, and that nothing else draws ahead of the player.
- **Light**: MAP01 and MAP02 both had to raise the doc's lights by 32 to read in the engine. The Old Walls (160) and the walk (144-176) are sky-lit and should read; the Undercroft (112) should be dark but its walls visible; raise it to 128 if the walls vanish, never by giving it junction lights.
- **Sound zones** as in **Maze**: check with `wake.py`.
- **The explorer can measure this maze.** Its sight stops at one-sided walls, so in a wall maze its times and stalls mean something, unlike MAP02's. Compare them with **Expected getting lost**; the user's play is still the real test.

## As built

What `levels/bull_court.py` does differently from the plan above, and why; then what the engine said about the maze's claims, and the playtest.

- **The maze is generated from the doc's graphs**, as **Build risks** asks: the module holds the Old Walls and Undercroft graph, the walk's unrolled rings and the cells-to-sectors table verbatim, and traces them (64-unit tiles, the Undercroft's sheared 2:1 below y 704; polar tiles round (2240,1792) on `point(r, k)`, every arc point shared). Measured from the parsed graph: 182 nodes, 186 edges, 5 loops, 26 three-way and 4 four-way junctions, 24 dead ends, a 59-node solution (61 cells with the plaza counted as three), the walk's part 19 cells: the doc's numbers. Compared tile by tile with the planned sketch, two kinds of tile differ, neither changing a wall: a passage tile between two sectors goes to the one with fewer cells (the wells and the plaza take none), where the sketch had picked six of them the other way; and the walk's sectors follow the cells (11.25, 15, 22.5 degrees), so a few 1.875-degree slivers moved between neighbouring sectors (`ring3_01` is all of r3:24, six steps, not four).
- **The Undercroft is lit 128, not 112.** At 112 the vaults seen through the arch from the Old Walls were black and the dark run's walls vanished two cells on (the screenshots). It is still the darkest district, with no junction lights.
- **The court gate opens fast from the ring side and stays open (`D1_DOOR_FAST`), with no action on its court side, and the W1 close-and-reopen lines are the gate stair's step lines, not the face line.** As planned (a `DR` door and a `W1_DOOR_CLOSE_30` on the face line) the close did nothing in the engine: the DR door's own open-wait-close thinker was still running when the player crossed the line, vanilla ignores a door action on a sector that is moving, and the DR door then shut by itself 4 s later, never to reopen, and re-openable from inside by hand: no lock-in. Now the closets open on the face line (`gate_in`/`gstep1`) and the gate shuts from three lines (`gstep1`/`gstep2`, `gstep1`/`court`, `gstep2`/`court`), so a player who steps off the top step sideways, or outruns the opening door past the first, still shuts it. Run in the engine (walking in calmly and rushing straight through after pressing use) it is shut 2 s after the step and open again at 33 s. Two vanilla door behaviours stay: a door that meets a thing while closing goes back up and stays open (on fight seed 1 of the build before the last, the gate stood open 4 s after the step), and walking back out over an unused step line shuts the gate behind you for 30 s.
- **The court gate's porch** is a 128-wide doorway in the middle of the north face, not the whole face: from the ring, a lintel 8 deep with the horned face (`MARBFAC3`, 128 tall, between 128 and 256) and `SUPPORT3` sides, a recess, the door (`BIGDOOR6`), a recess on the court side, then the gate stair notched into the court's outline. `BIGDOOR6` is 112 tall, not 128, so the recesses are 112 high (16/128). The ring-1 cell's arc between 82.5 and 97.5 degrees is the chord y 2300, where the porch meets it.
- **The yard gate is the same shape**: a lintel 8 into the facade carrying the horned face at 112-240, `SUPPORT3` either side and in the recess, recesses 0/112 (the doc's 0/160 arch can't hold the 112-tall door picture).
- **The exit is built in its face's own frame** (s along the south-east face, d out from it, the frame's middle moved an eighth of a unit at a time off the face's midpoint until every picture's line rounds to its width): a lintel with `EXITSIGN` over the door, `SUPPORT3` either side, a recess, the 128-wide `BIGDOOR7`, a recess, then the exit room, a 176x152 room in the same frame (-40/104) with the switch (`SW1MARB`) in a 64-wide niche under a second `EXITSIGN`, `SUPPORT3` either side. On the face's exact 45-degree line no whole-unit door is 128 long (90 and 91 steps make 127 and 129), and a ring-1 slot at -40/80 has no room for a sign over a 128-tall switch. The exit room is not the ring-1 slot the doc names; it sits in it.
- **The windows** are as planned (sill 48, lintel 144, `MIDBARS3` on the court side, light 208). The sill is 96 above the court floor (-48), not 64, and it is 73 deep: from the ring you see the bull's body and head over it, its dais and feet hidden below the sill's edge (south window: the flank and the head to the right, the gate's horned face beyond; east window: the head's face and horns head-on). The bars, 72 tall, stand on the sill and leave 24 open below the lintel; they are impassable all the same.
- **The dais is 352 wide (2080-2432), not 320**, and the horns stand 8 back from the head's face: flush, the head and horns touched the dais's edge, so the bull couldn't be cut from it, and the horns' bronze and the head's face met in one plane.
- **The teleport ambushes' closets** (not specified beyond "outside the map"): behind the little well's south wall (demon and spectre, HMP and UV) and outside the outer ring at 0 degrees (the second revenant). Each is closed by a door its W1 line opens (across (8,0)-(8,1); across ring 1 at the east window); the door opens 4 units onto a slot that reaches the top of a sky wall (the well's, 312-320; the outer ring's, 280-288), so the next shot is heard inside, and the closet's monsters walk onto monster-only teleport lines (`WR_MONSTER_TELEPORT`) that ring them 80 units in from its walls. The slot lines are `ML_DONTDRAW`; the closets are never seen. A first build ran the lines 16 in from the walls, where a spectre's middle couldn't reach them: they woke and paced the closet.
- **The secret faces** in the Old Walls and the outer ring sit on a lintel 8 deep at 128, `SUPPORT3` either side (a 256- or 288-high wall would tile the 128-tall face twice); the Undercroft's fills its 128-high wall, `SUPPORT3` either side. Inside each closet the door's back is the closet's wall.
- **Pickups**: as the doc, plus a box of shells at (3,9), 4 shells at (9,1) and r2:2 (the ammo target, see **Targets**) and 4 shells at (1,3) (the south quarter's knight). The plaza's medikit is at (448,1560), off the basin. Easy keeps 23 of 53 monsters.
- **Smaller changes**: the bottom stair step's riser in the yard's wall is `SUPPORT3` (a rule-2 seam with the yard's `STONE`); a step up behind the landing's bars (`archive_back`, 80) gives the bars something to close.

### What in the plan was wrong in the engine

- A `DR` door with a W1 door action on it (the court gate) doesn't lock anything in vanilla: see the gate above. MAP02's grille worked because it was its own tagged sector.
- `BIGDOOR6` is 112 tall; the plan sized its recesses and the yard arch for 128.
- The exit door can't be 128 long on the 45-degree face with whole-unit points; the porches are about 167 wide at the ring (18.75 degrees of r512), not 100.
- "You look down 64 into the court" from a window: the court is 96 below the sill and the sill hides the court's floor and the dais.
- The ammo plan counted the route's monsters only; in a connected maze the build counts every monster as engaged.
- A dais flush with the bull's head can't hold the bull as its hole.

### The maze's claims in the engine

Each was run in ViZDoom with the runner's strict Doom compatibility (throwaway harnesses, not committed).

- **No way between cells the graph doesn't join.** From every one of the 188 cells, 16 headings, run, straferun 50+40 and 50+50 both ways, 45 tics each: 15,040 runs, each tic's movement checked against the generated tiles (every point of it on open floor, through openings only): 0 violations. The only exits from the maze's tiles were the step up, the court gate's porch, and the home pad (32 runs teleported to the plaza).
- **Windows show the bull but can't be passed.** 30 runs straight and slanting at each window from the ring stopped at the sill (closest 528 from the centre, the arc at 512; the floor stays 16). Put on the sill itself, the player stops 16 short of the bars (455; the face is at 439). With the closets open and the gate shut, no court monster reached a ring-1 maze cell in 25 s.
- **The gate, closets and ambushes**: the gate shuts behind you and opens again (above); the closets open from the face line (wiring run). The little well's W1 then a shot: the demon and spectre teleported to (5,0) within 2 s and came east along y0 to the player at (8,1), behind him. The r1:0 W1 then a shot: the revenant teleported to r2:20 within 2 s, behind the player. The home pad sends the player to the plaza.
- **Monsters travel the passages.** Seen and shot at, then left behind round corners: the demon at (4,9) followed through (5,9), (4,9), (3,9), (3,10), (4,10), (5,10), (5,11) to the player; the knight at (3,0) through (3,1), (2,1), (2,0), (1,0); the knight at r2:20 through the 84-wide link from r2:19 to ring 1; the cacodemon drifted from r3:12 along the outer ring to r3:16. Deaf monsters that heard a shot but never saw the player stayed put, as planned. No monster stood anywhere but open floor.
- **Wall-following** (checked on the cell graph with each cell's exits in their real directions, not in the engine): a right-hand and a left-hand follower from the yard each make 284 moves and come back out to the yard, passing through the gate cell r1:4 (between r1:3 and r2:6) but never into its porch: the porch lies on the court's island.
- **Automap**: a full turn at the south window maps the court's ring of faces, its four doors, the gate porch and slivers at the east and west windows, and the ring cells beside the player; a full turn in the plaza maps the plaza and one cell or one turn past each opening (and the yard and facade, seen from the start). Nothing else.
- **Sound zones** (`wake.py`): a shot in the plaza moved one plaza zombieman; at the 4-way (8,1), five Undercroft monsters (the revenant, a spectre of the loop, the demon down the y1 line of sight, the great well's imp, the cacodemon); at r3:24, the walk's cacodemon. No shot reached another district.
- **Harder than MAP02, survivable**: 53 monsters and 9,260 HP on UV against MAP02's 30 and about 3,000; lowest detour ratio 1.25 against MAP02's 3.88. The fight bot finished every seed (below) with 52-56 shells and 199-239 bullets left.

### Playtest

- **Wiring**: 31 checks, 0 fails (`levels/playtests/bull_court.playtest`; the home pad's teleport is checked in the engine run above, since a scripted walk can't follow the player through it).
- **Fights** (UV, seeds 1-3, on the final map): kills 50, 49, 50 of 53; deaths 15, 7, 9; ammo left 54, 52, 56 shells. The calls:
  - *South quarter, the knight at (3,0)*: 3 and 4 deaths on seeds 1 and 3 (stuck and combat, a loop skipped on seed 3, which then never had the super shotgun); none on seed 2, which took no damage there. **Bot**: it fired 10-11 shells and had more, and dies in the corridor in melee, not retreating round the corners a person would use. The added 4 shells don't change the bot's result; the knight stays the doc's ambush seen coming.
  - *The little well's pincer* (the revenant ahead, the teleported pair behind): 1 death on seeds 1 and 3. **Bot** against the planned dread beat: it doesn't back out of a crossfire.
  - *Ring 2 east, the knight at r2:20*: 3 stuck deaths and a loop on seed 1 only. **Bot.**
  - *The west half, the r2:2-r2:5 loop and back round the south*: 4, 2 and 1 deaths against the knights and the revenants. **Bot.**
  - *The court*: 4, 5 and 3 deaths, combat, stuck in the gate stair's notch corners and by the closets, unseen once (missiles from behind). Ammo was not short. **Map by design and bot**: the court is the doc's peak (2,420 HP from three closets at once, no health inside, the gate shut 30 s), and the bot neither retreats nor uses the bull as cover. Left as planned; it is the place for a person to judge.
  - Skipped steps: the loops above, and on seed 2 the last walk, stuck at 6:05 on the ring side of the shut gate (2288,2292) after the bot had gone back out of the court; a step line crossed on the way out would shut it for 30 s (unverified: the run skips the step).
- **Explore** (seeds 1-3, final map; the explorer's sight stops at one-sided walls, so here its times mean something): exits at 2:57, 4:31 and 2:33, walking 2.5x, 5.0x and 2.1x the critical path (11,464), seeing 83%, 99% and 77% of the map. It reached the court gate's cell at 2:20, 1:44 and 2:01. From its recording, before it first stood in the gate's porch:
  - *The plaza's first choice*: 36 and 37 s in the south quarter (seeds 1 and 3), 0 on seed 2, which went north at once. Expected 60-150 s.
  - *The Old Walls serpentine*: 19-22 s from the plaza to the c5 run's end, the north row 2 s. Expected 30-60 s plus 15-30 s in the north row: no stall here on any seed.
  - *The Undercroft*: the east vaults 16 s on seeds 1 and 2, none on seed 3; the loop by the 4-way 0-1 s. Expected 60-120 s plus 20-40 s.
  - *The walk*: the south window's fork is the one stall on every seed, 26-28 s (in the west half off r1:11, and round the gate cell's stub r2:6-r2:7), then the gate. Expected 45-120 s for the walk: 31-33 s from the step up to the gate cell.
  - The whole run's stretch (no keys or switches, so one stretch) spends the most in `vault01` on every seed (5-7%), `walls05` and `walls06` on two, `vault05` on two: the largest sectors on the route and the south quarter.
  - *After the gate (bot only)*: on seed 2 the explorer opened the gate at 1:45, saw the court and turned away, took the home pad back to the plaza (2:25), went out to the yard and walked the whole maze again to exit at 4:31; on the build before this one (the gate's horned face on its court side) all three seeds took the home pad the same way once they had found the walk. **Bot**: it counts a teleporter pad as somewhere to go and a court it has seen through an open gate as explored; a person who sees the court, the bull and `EXITSIGN` from the porch goes down. Whether the lit pad lures a person back to the plaza is for the designer.
  - Against **Expected getting lost**: the explorer, with no fights and at a run, solved the maze to the gate in 1:44-2:20 and spent less in every planned place than the doc expects; only the south window's fork and the south quarter stalled it on more than one seed. The doc's 6-10 minutes are for a person with fights, which the explorer doesn't measure, but its short stalls suggest the false paths are found and left quickly. Whether the user gets lost is the step left: **their blind play** (`uv run --with vizdoom scripts/tools/playtest.py bull_court --play --buddha`, then `compare.py`), not yet run.

## Blind play

The user's first play (UV, buddha, 2026-12-02): exited at 5:48, walked 6.9x the critical path, saw 80% of the map, never pressed L. Health hit 1 twice: at 3:33 by the walk's west ambush and at 4:27 in the walk. The court gate shut at 4:58 and the closets opened; the exit came 50 s later. The explore seeds exited at 2:57, 4:31 and 2:33, and `compare.py` matched the user's one stretch on all three. Against the predicted 6-10 minutes: a little short. Verdict: read as a maze, and fun, but never lost. What worked: the layout stayed hidden and had to be walked, the three districts felt different, the harder fights and ambushes, the court and the Minotaur. What didn't: the corridors felt samey, it looked off in places (the bronze bull reads like wood planks), and it was still too easy to navigate. The `doom-maze` skill took from this play that hiding the layout makes a maze but doesn't get the player lost: three districts in a line play as three small mazes, so districts should join in more than one place, and passages inside a district need something to remember them by.
