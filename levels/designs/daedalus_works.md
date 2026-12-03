# The Works of Daedalus (`daedalus_works`)

## Concept

**Daedalus's workshop: three wings (the Foundry, the Joinery and the Waterworks), each a wall maze on its own 60-degree grain, fitted together like the three faces of a cube round the sealed court where he built the wings. Each wing hides the key to a door in another, and every key you lift slams the gate behind you and opens an iron one beside you.**

- Plan: `multi-loop` ("a dense knot where most rooms have two or three exits, so the route keeps returning from new doors"). The three wings meet each other along three seams that run out from the court like the edges of a cube seen corner-on. The route crosses every seam twice, by different doorways, and comes back into the Waterworks three times, each time into a part it hasn't walked.
- Theme: the workshop of the man who built the labyrinth, under the palace of MAP01-03. You come out of the bull's court (MAP03's exit) into Daedalus's drafting hall. The Foundry is sooty brick under a low roof, the Joinery is planked timber, the Waterworks is mossy stone open to the sky. The precinct round the court is cracked tan stone. The tower in the court has six different faces.
- Kind: **gate maze** (doom-maze's table: "doors, lowering walls and rising floors change which passages are open; the player learns it twice, and a return trip is a new route"), new to the set. It is built like MAP03, with corridors between one-sided void walls, but what changes the maze is its 9 gates, 3 keyed doors and 4 posterns: every key changes which passages are open, and 76 of the maze's 180 nodes are reachable at the start. Step 2 of **Maze** argues the kind.
- Difficulty: hard for a MAP04, pistol start. 78 monsters on UV, about 11,400 HP (MAP03 had 53 and 9,300): the set's first arch-vile and mancubus (both in the court), 7 hell knights, 5 revenants and 2 cacodemons, with spectres in the dark Waterworks. Shotgun in the hall; chaingun, super shotgun and rocket launcher (secret) are false-path payoffs. Three keys.
- Slot: MAP04 of `LABRYNTH.WAD` (`levels/sets/labrynth.py`, after `bull_court`).

### The five pitches

All five are keyed-wing mazes, each on its own plan, and none uses the WAD's `ring-around-core` (MAP01), `linear` (MAP02) or `maze` (MAP03). None is a walkway or see-over maze: MAP01 and MAP02 showed that those show their layout.

1. **The Works of Daedalus** (`multi-loop`, gate maze). This map. Moves: three rhombic wings pinwheeled round a centre so that each borders the other two (the interlock pinwheel in `community__zone300__ZONE300_MAP32` room_358, room_364, room_365 round room_366), each wing a whole district skewed onto its own grain (`doom__E1M3` room_131's district on a skew, taken to 60 degrees), and walls that are doors (`community__hellbnd__HELLBND_MAP23` room_247 with door_557, door_558). Route: drafting hall, the Waterworks' outer quarter, the Foundry (blue door seen, blue key found), the Joinery (red and yellow doors seen, yellow key found), the inner Waterworks (red key found), then one lap of the precinct round the court through all three wings, and into the court. Gates: three keys, each opening a door in another wing. Each key also opens a gated shortcut beside it and shuts the way it was reached. Set piece: the court round Daedalus's tower. The tower is seen from six windows on the lap, a different face from each, and when you step in, something arrives at every face. Optional: the false paths, each with a payoff, and four posterns that lead back into wings already walked.
2. **The Tribute Barracks** (`tree`, cell maze). A colonnade trunk where the fourteen tributes waited, with three barrack blocks off it. Each block is a grid of 192-square rooms that open onto rooms through doors that close behind you, so you never see two rooms at once. Each block's key opens the far door of another block, so every block is entered twice from opposite ends and the trunk is only crossed. Moves: bays off a hall (`tnt__MAP04` room_361-381), a rigid cell grid (`community__btsx_e1__BTSX_E1A_MAP31` room_361), and a funnel into the games' arena. Set piece: the arena. Optional: none.
3. **The Pitch Kilns** (`crossing`, hazard maze). A sunken field of dry causeways between channels of molten pitch, with three kiln houses on its banks. Each house's key lowers a bridge-gate across the field into another house. Radsuits ration the wading. Moves: branching hazard rivers (`community__hellbnd__HELLBND_MAP23` lava_477), a bridge, terraced banks. Set piece: the great kiln.
4. **The Drowned Galleries** (`descent`, wall maze). Three flooded catacomb galleries at three depths. Each one's key drains the water out of a door in the gallery below, so you go down through all three and come back up the far side of each by a stair the draining uncovered. Moves: stepped channels (`community__btsx_e1__BTSX_E1A_MAP32` room_709), a curved stair down, a sump arena.
5. **The Terraced Gardens** (`ascent`, block maze). Three hedge terraces climbing a hillside, with hedges to the ceiling of a vine trellis. Each terrace's key opens the gate of a terrace in another wing of the garden, so you climb by switching between them. Moves: terraces (`plutonia__MAP28` room_166-169), a pillar field of hedge blocks, a stair wrapped round a fountain.

**Why the Works.** MAP04's job is to get a player lost who never pressed L in MAP01-03, and to stay fun. MAP03 hid its layout and read as a maze, but its three districts lay in a line, each entered once and left by the next arch, so it played as three small mazes with a known goal. Here the wings join each other along all three seams. The goal of each part (a key) is unknown until found, and the door it opens was passed long before, somewhere else. The map changes behind you: each key slams the way it was reached and opens a new one. Doors you open from the far side lead back into wings you have already walked, so a doorway may lead on or back. No wing's grid is square, and no two wings share a grid (each pair shares one wall direction and differs in the other), so the sense of direction learned in one fails in the next. The tower, the one landmark, is only seen through windows, and from a different side in each. Against the others: the Tribute Barracks' doors that close behind you hide too much (the automap barely helps, the complaint about E3M5's teleporters) and its trunk resets every trip; the Pitch Kilns' layout shows across a hazard floor, and channels get jumped (MAP01); the Drowned Galleries is a wall maze again (MAP03's kind), and descents make wrong turns cheap; the Terraced Gardens is a block maze (MAP02's kind), and a climb shows the terraces below.

## Exemplars

| Map | Move and sectors | What it borrows, and what changes |
|---|---|---|
| `community__hellbnd__HELLBND_MAP23` | maze of door-walls: room_247 (94 vertices, 11 holes, at -8) whose walls are closed door sectors door_557, door_558 laid out as a winding grid of 64-wide strips; "a room whose layout changes as its door-walls open, so you learn it twice" | Walls that are doors. Here the gates are few (9) and each is tied to a key: an iron panel (`METAL2`, `DOORTRAK` sides) in a void wall, never hidden. They open shortcuts across a wing, or shut the way you came, rather than reshaping one room. |
| `community__zone300__ZONE300_MAP32` | interlock: room_358, room_364, room_365, secret_363, four L-shaped 256-wide corridors pinwheeled round the octagon room_366, "each L's arm running past the next L's elbow" | Wings turned round a centre so that each borders the next. Here there are three, each a rhombus (60 and 120 degree corners) on its own grain, and each is a whole maze. Three rhombi make a hexagon, so every wing borders both others along a seam 1,550-1,830 long. |
| `doom__E3M3` | multi-loop round polygon-room room_5, room_31, room_32: a chamfered octagon with a teleport pillar "you keep crossing" | A knot of halls that keeps returning to its centre from new sides. Here the centre (the court and its tower) is never crossed until the end. It is seen from six windows, one onto each face of the tower, and the windows are what you return to. |
| `doom__E1M3` | skewed-room: room_131, a 1000-unit square turned 45 degrees with a spiral of walls inside on the same diagonal | A district whose maze is on its own diagonal. Here all three districts are skewed, to 60 and 120 degrees: the Foundry's walls run east-west and at 120 degrees, the Waterworks' east-west and at 60 degrees, and the Joinery's at 60 and 120 degrees, so none is square. |

Mazes looked at (doom-maze step 1), from the atlas images and entries:

| Maze | Kind | How a player knows where they are | What sits at its dead ends |
|---|---|---|---|
| `doom__E2M6` (notched halls room_100, room_113, room_137; octagon room_6) | wall (halls with 45-degree notched outlines) | Barely: the halls look alike; the octagon room_6, with a corridor on every face, is the one node you recognise | Doors to further halls, a few items; the oppressive feeling is the point |
| `doom__E2M2` (crate maze room_168, room_169, room_216 and the hall room_84) | block (crate stacks on a 64-128 grid under a 128 ceiling) | The tall four-pillared hall room_84 the maze drains into, and the crate stacks' heights | Crate pockets with items; a secret (room_205) at the west edge |
| `community__hellbnd__HELLBND_MAP23` (room_247, door_557, door_558) | gate (walls that are door sectors) | Only by the fortress halls round it: the maze is a boxed rectangle off a known corridor | Closed door-walls: a dead end is a door that opens later |
| `community__squadron__SQUADRON_MAP18` (room_109-121) | cell (a 2x2 lattice of octagons, each with four exits) | The cross corridor that leaves it east and west, and the lift pit beyond | Square nub cells capping the outer spokes, each a door out |
| `community__btsx_e1__BTSX_E1A_MAP31` (room_361, room_541, room_363 and about 20 more) | cell (near-identical rooms on a strict grid, strips of doors and bars between them) | The lake lifts at its two ends; inside, the cells are alike on purpose | Closed cells behind bars and doors that monsters come out of |

Also looked at for the plan: `community__zone300__ZONE300_MAP32` and `doom__E3M3` (above). The WAD's maps in a phrase: MAP01 `cistern_rings`, causeway rings over water round a lit plinth, seen whole from a gallery (`ring-around-core`, walkway maze); MAP02 `archive_stacks`, two halls of bookcases on two grids meeting at a lantern tower (`linear`, block maze); MAP03 `bull_court`, three districts on three grids in a line, winding in to a sunken court with a bronze bull (`maze`, wall maze).

## Route

The court and tower are centred on (0,0). Each wing is a lattice on two of three tile vectors, a' = (72,0) (east), b' = (-36,62) (120 degrees) and c' = (-36,-62) (240 degrees): the Foundry on a' and b' (north), the Joinery on b' and c' (west), the Waterworks on a' and c' (south). Cells are named F(i,j), J(j,k), W(i,k): i counts along a', j along b', k along c', from the court outward (**Maze** has the grids). A cell is 2 tiles square, a parallelogram 144 by 124 with passages 124 wide square to their walls, and walls are 1 tile (62-72) of void, so cells sit about 216 apart. Heights are floor/ceiling.

1. **The drafting hall** (start, home base; `hall`). Beyond the maze's east corner, 648 across: a hexagon with a third bitten out, because the maze's corner pushes into it. 0/192, light 192, pale brick (`BRICK12`). Start at (2124,186) facing west. In front of you two maze walls meet at a 120-degree corner like the edge of a cube. The left wall has a wooden door (`d_hall`) with a barred window beside it: through the bars, the first Waterworks cell, a wet stone passage running away at an angle under the sky. The right wall is blank: it holds the Foundry's postern, which opens from the far side later. Pickups: shotgun, 8 shells, a medikit. No monsters, and nothing can see the start.
2. **W-out, the Waterworks' outer quarter** (24 cells, `wo01`-`wo07`, `wo_leat`, `sluice`; 0/256 sky, `STONE2`, light 160, a lamp pool at each of its four junctions: the easy first part). The way on (10 cells): W(8,1) along the outer wall through **the leat** at W(8,3) (`wo_leat`, a cell of ankle-deep water at -8, glowing), to (8,4), back west through (7,4), (7,3) and into **the sluice house** (`sluice`, a 2x2 room round a water run `sluice_run` at -8), and out at W(6,0) through the lit arch FW-1, up a step into the Foundry. Encounter: 2 zombiemen in the leat facing you; 2 imps and a shotgunner in the sluice house, across the run. Pickups: 4 shells in the leat, a box of shells in the sluice house. False path: the far leat (11 cells, one loop) to (a), the chaingun.
3. **F-out, the Foundry** (60 cells, `fo01`-`fo13`, `fo_slag`, `fo_chimney`, `anvil`, `furnace`; 24/176 roofed, `BIGBRIK2`, light 128, no junction marks). The way on (23 cells to the key): from F(6,0) up to (6,1), (5,1) and into **the anvil hall** (`anvil`, a 2x2 room round a 40-high iron block `anvil_block`, a loop for its fight), then due west along row j3, five cells straight. At the far end, **the slag step** F(0,3) (`fo_slag`, +16). Up the seam column (0,4), (0,5) to F(0,6): in its seam wall, lit and framed, **the blue door**, locked. On east along row j6, into **the furnace** (`furnace`, a 2x2 room round a glowing hearth `hearth`, 72 high, flickering), through (5,6) to **the chimney** F(5,7) (`fo_chimney`, a cell open to the sky, the only daylight in the Foundry, +8), and west to F(3,7): the **blue key** on a lit plinth at a dead end, 10 cells past the door. Taking it slams the gate behind you (x, F(3,7)|F(4,7)) and opens the two in front (g): the pocket F(2,7), F(1,7), F(0,7) (`fp`, two imps waiting in it) runs west along the outer wall and lets you out at F(0,6), beside the blue door. Encounter: 2 zombiemen at the arch; 2 imps and a demon round the anvil; a shotgunner round the corner at (0,4), not down the row; an imp on the slag step; an imp and a zombieman at the blue door; a chaingunner behind the hearth with 2 imps; a demon in the chimney; the pocket's 2 imps. Pickups: box of shells (anvil hall), 4 shells (slag step), clip (blue door), box of shells and a medikit (furnace), 4 shells (chimney), box of shells and a stimpack (pocket). False paths: **the east works**, 29 cells with two loops (deviation 15) off the furnace and the chimney, holding the super shotgun (b), secret 1 (s1) and the postern home (c).
4. **The blue door** (`d_blue`, F\|J seam, doorway 1): from F(0,6) up a step (36) into J(6,0) (48). `BIGDOOR6` between `DOORBLU2` jambs, light 176.
5. **J-out, the Joinery** (54 cells, `jo01`-`jo12`, `jo_glue`, `jo_planks`, `sawpit`, `loft`; 48/224 roofed, `WOOD1`, light 144). The way on (24 cells to the key): J(6,0), (5,0), and through **the saw pit** (`sawpit`, a 2x2 room round a pit `saw_pit` one step down). Off the saw pit's south corner is a nook, J(2,0) (`jo06`). At its end a barred window shows **the tower** for the first time: its exit face, the door under `EXITSIGN`. In the nook's left wall is **the red door**, locked; in its right wall, an iron gate. Then up through (3,2), (3,3) and along row k3 to **the glue kitchen** J(0,3) (`jo_glue`, a step down 16), up the seam column to J(0,5): in its seam wall, **the yellow door**, locked. On through (1,5), (1,4), (2,4) into **the feather loft** (`loft`, a 2x2 room open to the sky round a 96-high stack of timber `timber`), out over **the plank bridge** J(5,6) (`jo_planks`, +16), round (4,6), (4,7), (3,7) to **the wing frames** J(2,7), and down to J(2,6): the **yellow key**, 13 cells past the door. Taking it slams the gate behind (x, J(2,6)\|J(2,7)) and opens the pocket J(1,6), J(0,6) (`jp`, two imps), which lets you out at J(0,5), beside the yellow door. Encounter: 2 shotgunners and a zombieman at the landing; 2 demons and an imp in the saw pit; a chaingunner round the corner at (2,3); 2 imps in the glue kitchen; a shotgunner at the yellow door; a revenant behind the timber stack with 2 imps; a hell knight on the plank bridge; a shotgunner among the wing frames; the pocket's 2 imps. Pickups: box of shells (landing), 4 shells and a medikit (saw pit), box of bullets (glue kitchen), box of shells and a stimpack (loft), 4 shells (planks), box of shells and a medikit (pocket). False path: **the west timber yard**, 16 cells (deviation 13) off the landing and the saw pit to the Joinery's far corner, holding blue armor and secret 2 (e) and the postern back into the Foundry (f).
6. **The yellow door** (`d_yellow`, J\|W seam, doorway 1): from J(0,5) down three steps (48, 24, 0) into W(0,5) (-16). `BIGDOOR6` between `DOORYEL2` jambs, light 176.
7. **W-main, the inner Waterworks** (40 cells, `wm01`-`wm10`, `wm_outfall`, `wm_culvert`, `wm_spill`, `wheel`; -16/256 sky, `STONE3`, light 128: the tower's shadow, and the dark district). The way on (19 cells) leads away from the key and doubles back. W(0,5), down into **the outfall** W(0,6) (`wm_outfall`, wading water at -32), (1,6), (1,7), (2,7), through **the culvert** W(3,7) (`wm_culvert`, a roofed cell 96 high, black), (3,6), (4,6), (4,7), (5,7), down **the spillway** W(5,6) (`wm_spill`, -32), (5,5), (4,5), (3,5), through **the mill wheel** (`wheel`, a 2x2 room round a pool `mill_pool` at -32), (1,4), (0,4), (0,3), and to W(1,3): the **red key**, two cells from the yellow door's landing through a wall. Taking it slams the gate behind (x, W(1,3)\|W(0,3)) and opens two: the one beside you (g, W(1,3)\|W(1,2)) into the precinct, and one far off in the Joinery (g, J(2,1)\|J(2,0)), heard as a distant grind. Encounter: 2 spectres at the landing; a cacodemon over the outfall (awake); 2 imps at (2,7); a chaingunner in the culvert, facing out east; a hell knight at the foot of the spillway; an imp at (4,5); a revenant and an imp round the mill pool; 2 shotgunners at (0,4) and (0,3). Pickups: box of shells (outfall), 4 shells and a stimpack (culvert), box of bullets (spillway), box of shells and a medikit (mill wheel). False paths: **the cisterns**, 15 cells (deviation 6) off the mill wheel, between the court and W-out, holding secret 3 (h), payoffs (i) and (k), and the postern into the Foundry; and (j), 3 cells off (5,5).
8. **The precinct lap** (13 cells, `wra`, `jr`, `jo06`, `fr`, `wrb`; -24/288 sky, `STONE6`, light 176). One lap round the court through all three wings, past a window onto each of the tower's six faces. W(1,2), W(0,2) (window 270: the waterfall face), the open arch JW-2 into J(0,2), J(1,2) (window 210: the lit lancet), J(2,2), J(2,1), the gate the red key opened, J(2,0) (the nook from step 5, window 150: the exit face), **the red door** (`d_red`, F\|J seam, doorway 2, down two steps into the Foundry's precinct), F(0,2), F(1,2) (window 90: the horned face), F(2,2), F(2,1), F(2,0) (window 30: the furnace mouth), the open arch FW-2 into W(2,0) (window 330: the gargoyle), and W(2,1), the court gate. Encounter: 2 imps in the Joinery's ring facing the windows; a hell knight and a chaingunner in the Foundry's ring; a shotgunner at the court gate. Pickups: box of shells and a medikit at F(2,2), box of shells and a medikit at W(2,1).
9. **The court gate** (`d_court`): from W(2,1), down a step (-40) and another into the court. `BIGDOOR6` under the horned face (`MARBFAC3`, the bull's mark from MAP03), light 176. Opening it is **the reveal**: the whole court, the tower in the middle, and across it the exit face you saw from the saw-pit nook.
10. **The court** (the set piece; `court`, `tower`). A hexagon 864 across, -56/512 sky, light 208, walls `STONE6`. In the middle Daedalus's tower (`MARBGRAY`), a hexagon 288 across rising to 448, each face different: the furnace mouth (30, `FIREWALL` in a recess, glowing), the horned face (90), the exit door (150, `BIGDOOR7` under `EXITSIGN`), the lit lancet (210, `LITE5` slit), the waterfall (270, `SFALL1` falling into a basin), the gargoyle (330, `GSTGARG`). Gate: crossing the step lines shuts the court gate behind you for 30 s (MAP02 and MAP03's lock-in) and teleports something to every face: an arch-vile at the waterfall, 2 revenants, a mancubus at the lancet, 2 hell knights and 4 imps. The fight circles the tower in a ring 288 wide. The exit door is on the far side, and it never locks. No pickups in the court; they were in the gate cell.
11. **The exit room** (`exit_room`, `d_exit`): inside the tower, a hexagon 144 across, -40/64, light 192 blinking. The exit switch (`SW1MARB` under `EXITSIGN`) is on its wall, and Icarus's wings (a decoration) hang above it.

## Excursions

**Choice: none outside the maze. The optional space is the maze's own false paths, and the posterns that join them back to wings already walked.** The map is the maze, and finding the way is the play, as in MAP03. doom-maze asks every false path longer than two cells to pay at its far end, which is the job an excursion does. The court is the open space beside the maze. Long false paths are what make a maze hard, and here the four long ones each do an excursion's job:

| Excursion | Job | Leaves the route at, and what you see first | Opens | Inside | Reward | Way back |
|---|---|---|---|---|---|---|
| **The east works** (F(2,5) to F(8,7): `fo07`-`fo13`, 29 cells, two loops, deviation 15) | changes how the route plays (the super shotgun) and gives a way home | the furnace's east side and the chimney: more brick passages, nothing to tell them from the way on | always open | spectres among loops in the dark; a hell knight standing in front of the super shotgun at F(8,7), facing you as you come up (an ambush you see coming); a shotgunner at F(8,1) | super shotgun and a box of shells (b); secret 1 (s1); medikit (c) | the way in, or the postern at F(8,0) into the drafting hall (home) |
| **The west timber yard** (`jo01`'s west half, `jo11`, `jo12`, 16 cells, deviation 13) | changes how the set piece plays (the rocket launcher) | J(5,1), beside the landing, and the saw pit's far side: a timber passage running away from the court | always open | a hell knight, a revenant round the last bend, 2 spectres | blue armor at the Joinery's far corner, J(7,7), and secret 2 behind the carved face there (rocket launcher, a box of rockets) (e) | the way in, or the postern at J(7,0) (f) into the Foundry's blue pocket, beside the blue door |
| **The far leat** (`wo02`'s far end, `wo05`, `wo06`, 11 cells, one loop, deviation 5) | changes how the route plays (the chaingun) | W(8,4), the top of the leat: a stone passage turning back west | always open | a shotgunner at the chaingun | chaingun and a box of bullets (a) | the way in |
| **The cisterns** (`wm06`, `wm08`, `wm10` and part of `wm04`, 15 cells, deviation 6) | carries the theme (cisterns under the tower's shadow) and gives a way back | the mill wheel's south side: dark stone passages | always open | a demon, a spectre, an imp, a cacodemon drifting in the open sky above | medikit and 4 shells (i), box of shells and a stimpack (k), secret 3's soulsphere (h) | the way in, or the postern at W(4,0) into the Foundry's anvil hall |

Expected excursion share: about 0.25-0.35. The build counts optional floor 512+ walking units off the critical path, which is all four of these.

## Maze

### Job, kind, scale, structure

- **Job: the puzzle the map is about.** The user's brief for MAP04 is to get lost at last, and enjoy it. The maze is the whole map and finding the way is the play. Dread is its second note: the gates slam behind you, and the Waterworks is dark, with spectres and a revenant.
- **Kind: gate maze**, the third kind of closed maze in doom-maze's table, unused in the set (MAP01 walkway, MAP02 block, MAP03 wall). Its corridors are built as MAP03's were, between one-sided walls of void, so the layout stays hidden: nothing is seen over a wall, and the automap draws a wall only once seen. What makes it a gate maze is that the passable maze changes four times. At the start the hall, W-out and F-out (76 nodes) are reachable. The blue key joins the Foundry to the Joinery and opens the blue pocket. The yellow key joins the Joinery to the inner Waterworks and opens the yellow pocket. The red key opens the precinct ring across all three wings. And each key shuts the way it was reached (the x-gates). Four posterns, doors that open only from the newer side, join each later wing back to an earlier one once used. doom-maze says the gate kind teaches the maze twice and makes a return trip a new route, which is the keyed-wing rule's need: every crossing back is by a door or gate into ground not walked. Why not a cell maze: rooms opening onto rooms give fights, not a lost player, and doors that close behind you hide too much. Why not hazard: a hazard floor shows its layout from anywhere on it (MAP01).
- **Scale: the whole map, bigger than MAP03.** 196 cells: the Foundry 68, the Joinery 60, the Waterworks 68 (each wing's lattice less the 4 cells the court takes). Footprint about 3,800x3,100 (4,250x3,100 with the hall). Cells about 216 apart, passages 124 wide square to their walls, walls 62-72 of void. **Solution: 100 moves over 97 cells, about 22,500 map units** (MAP03: 61 cells, 12,000), counted as the six legs in **The key order**. Long false paths of 15, 13, 6, 6 and 5 cells, and the court. Hunted's size isn't in the atlas. The doc expects 10-15 minutes (see **Expected getting lost**), about the ceiling a single maze should run.
- **Structure: partial braid.** 16 loops: 9 carved inside the wings, 3 made by the key pockets and the precinct, and 4 by the posterns, which join wings across their seams. 20 dead ends, and every false path longer than two cells pays at its far end. A perfect maze would give the fights no room and a lost player no way back; a braid would hide when a path is wrong.
- **On the critical path**, because the map is the maze; the rules below are met with room to spare.

Difficulty levers (doom-maze), and this map's setting for each:

- **Footprint**: squarish, a hexagon 3,800x3,100, with every part of it within a few cells of two others across a seam.
- **Solutions**: one route through each wing (the carved loops sit off it, except the anvil hall's and the furnace's, which are on it for their fights). The precinct lap has no choice.
- **Angles**: no wing has a square grid, and no two share one. The Foundry's walls run east-west and at 120 degrees, the Waterworks' east-west and at 60 degrees, the Joinery's at 60 and 120 degrees. Every corner in the maze is 60 or 120 degrees. A player who learns "the long walls run east-west" in the Foundry finds them diagonal in the Joinery.
- **Wall-following**: works, slowly, and in the hand most people don't use. Every key is at a dead end, so a player who follows one wall from a wing's door finds it. Counted on the graph from each wing's entrance to its key: following the left wall takes 26, 30 and 21 moves (the solution's 23, 24, 19); following the right wall takes 60, 64 and 45, through the east works, the west timber yard and the cisterns. People favour turning right (Pullen), so the solution keeps left. The court is not an island: the precinct is a U round it, ending at the court gate, but it has no choice in it, so it needs none.
- **Spirals and roundabout passages**: the inner Waterworks' way on leaves the yellow door's landing, goes round the whole south and comes back to a cell two from where it started. The Foundry's runs double back past the blue door.
- **Unintuitive choices**: the red key is two cells through a wall from where you come in and 19 by the way on. Each key is found by walking away from the door it opens, then the pocket brings you back. The way out of W-out leaves at its far end.
- **Repetition**: inside each wing every passage has one material, width and light. What differs is something to remember every three to five cells on the route (see **Wayfinding**). The wings differ from each other in everything.
- **Deviation**: long. The east works 15, the west timber yard 13, the cisterns 6, the far leat 5, and 6 to 7 to each of the east works' far dead ends.

### Rules that make the gates a maze

- **Every maze wall is a solid face to the sky or the ceiling**: 152 high in the Foundry, 176 in the Joinery, 256-272 in the Waterworks and 312 in the precinct. There is no ledge, railing or gap in the maze. The height changes in it are steps a player takes without noticing (16-24, at the seams, the slag step, the glue kitchen, the plank bridge, the spillway) and the wading cells (8-16 deep, each with a floor 24 or less below the passage beside it).
- **A gate is an iron panel.** Every gate in the map is `METAL2` with `DOORTRAK` sides, flush with the void wall, in every wing, and never anything else. A player learns the rule early: the first iron panel they see is in the blue pocket's end wall beside the blue door (g, F(0,7)\|F(0,6)). Gates open only when a key is lifted, and you hear them. The x-gates are open until then, and slam behind you as you lift the key. A wall that isn't iron never moves.
- **A locked door is a lit, framed door with its key's colour**, always in a seam wall between two wings. You see each one before its key: the blue door 10 moves before its key, the red and yellow doors in the Joinery 44 and 13 moves before theirs.
- **A postern opens only from the newer side.** From the old side it is the wing's own wall (its face is the wing's texture, with `ML_SECRET` so the automap draws it as wall). From the new side it is a plain wooden door (`BIGDOOR5`) that opens and stays open (`D1`). It leads back, never ahead.
- **The windows are not ways.** Each is a sill 32 above the precinct floor (lintel at 96), with the court 64 below on the far side. Nothing can climb into or out of one.
- **No gaps, no corners, no block tops.** Walls are void, so doom-maze's walkway and block-top rules don't arise. Every wall post is void, so no two passages touch at a point. The traced outlines have no pinch vertices.

### The graph

Each wing is drawn unsheared, as its own grid: i (or j) to the right, the second index up, (0,0) at the court. `|` and `----` are walls, a gap is an open passage. `=` is a cell on the solution. `##` is the court. `g` is a gate that a key opens and `x` a gate that a key slams shut. `w` is a window onto the court and `C` the court gate. On the grid's outer edges, `B`, `Y`, `R` are the locked doors, `p` a postern, `H` the hall door, and a gap in the bottom or left edge is an open seam arch. Payoffs: `a`-`k`, `s1`. Keys: `kb`, `ky`, `kr`. `=p`/`pk` is a key pocket. Two letters name a feature cell or a 2x2 room (each room is one node): `lt` leat, `Sl` sluice house, `An` anvil hall, `sg` slag step, `Fu` furnace, `ch` chimney, `Sp` saw pit, `gl` glue kitchen, `Lo` feather loft, `pl` plank bridge, `of` outfall, `cu` culvert, `sp` spillway, `Mw` mill wheel.

How the grids meet. The Foundry's left edge (i = 0) is the Joinery's bottom edge (k = 0): F(0,j) faces J(j,0) across the F\|J seam. The Foundry's bottom edge (j = 0) is the Waterworks' bottom edge: F(i,0) faces W(i,0) across the F\|W seam. The Joinery's left edge (j = 0) is the Waterworks' left edge: J(0,k) faces W(0,k) across the J\|W seam. The drafting hall is beyond the right ends of the Foundry's row 0 (the postern p) and the Waterworks' row 1 (the hall door H).

**The Foundry** (F(i,j): i along a' = east, j along b' = 120 degrees):

```text
      i0   i1   i2   i3   i4   i5   i6   i7   i8   
     +----+----+----+----+----+----+----+----+----+
 j7  p =p   =p   =p g kb x =    ch   .  | s1 | b  |
     +-gg-+----+----+----+----+    +    +    +    +
 j6  B =    =    =    =    =  | =  | .  | .    .  |
     +    +----+    +----+    +    +    +    +    +
 j5  | =  | .  | .    .  | Fu   Fu | .    .  | .  |
     +    +    +----+    +    +    +----+----+    +
 j4  | =  | .  | .  | .    Fu   Fu   .  | .    .  |
     +    +    +    +----+----+    +----+    +    +
 j3  | sg   =    =    =    =  | .  | .    .  | .  |
     +----+----+----+----+    +    +    +----+    +
 j2  R =    =    =  | An   An | .    .  | .    .  |
     +----+-ww-+    +    +    +----+----+    +----+
 j1  | ## # ## | =  | An   An   =    =  | .  | c  |
     +####+####+    +    +----+    +    +    +    +
 j0  | ## # ## w =  | .    .    .  | =  | .    .  p
     +----+----+    +----+-pp-+----+    +----+----+
```

**The Joinery** (J(j,k): j along b' = 120 degrees, k along c' = 240 degrees):

```text
      i0   i1   i2   i3   i4   i5   i6   i7   
     +----+----+----+----+----+----+----+----+
 j7  p .    .    =    =    =    .  | .    e  |
     +----+----+-xx-+----+    +----+    +----+
 j6  | =p   =p g ky | .  | =    pl | .    .  |
     +-gg-+----+----+    +----+    +----+    +
 j5  Y =    =  | .    Lo   Lo   =    .  | .  |
     +    +    +----+    +    +----+----+    +
 j4  | =  | =    =    Lo   Lo   .  | .    .  |
     +    +----+----+----+    +----+    +----+
 j3  | gl   =    =    =  | .    d  | .    .  |
     +----+----+----+    +----+----+----+    +
 j2    =    =    =  | =    .  | .    .    .  |
     +----+-ww-+    +    +    +    +----+    +
 j1  | ## # ## | =  | Sp   Sp   .    .    .  |
     +####+####+-gg-+    +    +    +----+    +
 j0  | ## # ## w =    Sp   Sp   =    =  | f  |
     +----+----+-RR-+----+----+----+-BB-+-pp-+
```

**The Waterworks** (W(i,k): i along a' = east, k along c' = 240 degrees):

```text
      i0   i1   i2   i3   i4   i5   i6   i7   i8   
     +----+----+----+----+----+----+----+----+----+
 j7  p .    =    =    cu | =    =  | .    .    .  |
     +----+    +----+    +    +    +    +----+    +
 j6  | of   =  | .  | =    =  | sp | .    .  | .  |
     +    +----+    +----+----+    +----+    +    +
 j5  Y =  | Mw   Mw   =    =    =  | .    .    .  |
     +----+    +    +----+    +    +    +----+    +
 j4  | =    Mw   Mw   .    .  | .  | .  | =    =  |
     +    +----+----+----+    +    +    +    +    +
 j3  | =  x kr | .    .    .  | .  | a  | =  | lt |
     +----+-gg-+    +    +    +    +----+    +    +
 j2    =    =  | i  | .  | .  | j  | Sl   Sl | =  |
     +-ww-+----+----+    +    +----+    +    +    +
 j1  | ## # ## C =  | .  | .    k  | Sl   Sl | =  H
     +####+####+    +    +    +----+    +    +----+
 j0  | ## # ## w =  | .    .    h  | =  | .    .  |
     +----+----+    +----+-pp-+----+    +----+----+
```

The whole maze as one graph, in its final state (all keys, all posterns opened): each 2x2 room counted as one node, plus the drafting hall (entrance) and the court (goal).

- **180 nodes, 195 edges, 16 loops**: 9 carved in the wings (W-out 1: W(7,5)-W(8,5); F-out 3: F(6,5)-F(7,5) through the east works, F(5,0)-F(5,1) round the anvil hall, and the furnace's two openings onto the east works; J-out 3: J(6,1)-J(7,1), J(3,2)-J(4,2), and the loft's two openings onto (4,3)-(5,3); W-main 2: W(3,3)-W(4,3), W(4,4)-W(4,5)), 3 made by the gates (the blue pocket, the yellow pocket, and the precinct ring back through the Joinery), and 4 by the posterns (J(7,0) to F(0,7), W(0,7) to J(0,7), W(4,0) to F(4,0), F(8,0) to the hall).
- **39 junctions**: 31 three-way, 5 four-way, 2 five-way (the saw pit, the furnace) and 1 six-way (the feather loft), so **51 branches**.
- **21 terminations**: 20 dead ends (W-out 2, F-out 6, J-out 7, W-main 5) and the goal. The entrance is not a termination: in the final state the hall has two links, the hall door and the Foundry's postern.
- Check: terminations = branches + 2 - 2 x loops = 51 + 2 - 32 = 21.
- At the start (no keys, posterns shut): 76 nodes reachable, the hall, W-out and F-out.
- **Solution: 100 moves over 97 cells, about 22,500 map units** (90 moves with each room as one node). The legs are in **The key order**.
- **Longest deviation: 15 cells**, the east works, from the furnace to F(8,1), loops included. Then the west timber yard, 13 to J(7,7). Deviation is counted from the nearest cell on the solution.

### The key order

Which wing holds each key, which wing its door is in, and the cells walked between them. Moves are counted from the hall.

```text
 HALL --hall door--> W-out (Waterworks, outer) --10 cells--> arch FW-1 W(6,0)|F(6,0)
   F-out (Foundry) --13 cells--> passes BLUE DOOR F(0,6)|J(6,0) [move 23, locked]
         --10 cells on--> BLUE KEY F(3,7) [move 33]   x slams F(3,7)|F(4,7)
         --g--> pocket F(2,7) F(1,7) F(0,7) (new) --g--> F(0,6) (re-walked) --BLUE DOOR, F|J seam 1--> [move 38]
   J-out (Joinery) J(6,0) --3 cells--> saw pit; nook J(2,0): window on the tower, RED DOOR J(2,0)|F(0,2) [locked]
         --8 cells--> passes YELLOW DOOR J(0,5)|W(0,5) [move 49, locked]
         --13 cells on--> YELLOW KEY J(2,6) [move 62]   x slams J(2,6)|J(2,7)
         --g--> pocket J(1,6) J(0,6) (new) --g--> J(0,5) (re-walked) --YELLOW DOOR, J|W seam 1--> [move 66]
   W-main (Waterworks, inner) W(0,5) --round the south, 19 cells--> RED KEY W(1,3) [move 85]   x slams W(1,3)|W(0,3)
         --g--> precinct W(1,2) W(0,2) --arch JW-2, J|W seam 2--> J(0,2) J(1,2) J(2,2) J(2,1)  (all new)
         --g (opened by the red key)--> J(2,0) (the nook, re-walked) --RED DOOR, F|J seam 2--> [move 93]
   F precinct F(0,2) F(1,2) F(2,2) F(2,1) F(2,0) --arch FW-2, F|W seam 2--> W(2,0) W(2,1) --court gate--> COURT [move 100]
```

| Key | Held by | Its door | Door's wing (opens into) | Door first seen | Key taken | Key to door | Re-walked |
|---|---|---|---|---|---|---|---|
| blue | the Foundry, F(3,7), 10 cells past the door at a dead end | F(0,6)\|J(6,0), F\|J seam | the Joinery | move 23 | move 33 | 5 moves: 3 pocket cells, then F(0,6) | 1 of 5 (the door's own cell) |
| yellow | the Joinery, J(2,6), 13 cells past the door at a dead end | J(0,5)\|W(0,5), J\|W seam | the inner Waterworks | move 49 | move 62 | 4 moves: 2 pocket cells, then J(0,5) | 1 of 4 |
| red | the Waterworks, W(1,3), 19 cells into W-main | J(2,0)\|F(0,2), F\|J seam | the Foundry's precinct | about move 41 (the saw-pit nook, 1 cell off the route) | move 85 | 8 moves: 6 precinct cells, then J(2,0) | 1 of 8 |

Seams crossed by the route, each twice by different doorways: **F\|W** at arch FW-1 (move 11, W-out into F-out) and arch FW-2 (move 98, the Foundry's precinct into the Waterworks'). **F\|J** at the blue door (move 38) and the red door (move 93). **J\|W** at the yellow door (move 66) and arch JW-2 (move 88). The Waterworks is entered three times (W-out, W-main, the precinct), the Foundry twice and the Joinery twice, and never into a part already walked, except a door's own cell.

Cells to sectors (the sketch's names). Heights by sector: `wo*` 0/256 sky; `fo*`, `fo_key`, `fp` 24/176; `jo*`, `jo_key`, `jp` 48/224; `wm*`, `wm_key` -16/256 sky; the precinct (`fr`, `jr`, `wra`, `wrb`) -24/288 sky; features and rooms as in **Route**. A sector holds a run of cells with no loop in it (doom-maze: cut every loop), plus the passage tiles between them. Each key cell is a sector of its own, because its x-gate takes its one passage.

| Cells | Sector | On the solution |
|---|---|---|
| W(8,3) | `wo_leat` | 1/1 |
| F(5,7) | `fo_chimney` | 1/1 |
| F(0,3) | `fo_slag` | 1/1 |
| J(5,6) | `jo_planks` | 1/1 |
| J(0,3) | `jo_glue` | 1/1 |
| W(0,6) | `wm_outfall` | 1/1 |
| W(5,6) | `wm_spill` | 1/1 |
| W(3,7) | `wm_culvert` | 1/1 |
| F(3,7) | `fo_key` | 1/1 |
| J(2,6) | `jo_key` | 1/1 |
| W(1,3) | `wm_key` | 1/1 |
| F(4,4) F(5,4) F(4,5) F(5,5) | `furnace` | 2/4 |
| F(3,1) F(4,1) F(3,2) F(4,2) | `anvil` | 2/4 |
| J(3,4) J(4,4) J(3,5) J(4,5) | `loft` | 3/4 |
| J(3,0) J(4,0) J(3,1) J(4,1) | `sawpit` | 3/4 |
| W(1,4) W(2,4) W(1,5) W(2,5) | `wheel` | 3/4 |
| W(6,1) W(7,1) W(6,2) W(7,2) | `sluice` | 3/4 |
| F(0,2) F(1,2) F(2,2) F(2,1) F(2,0) | `fr` | 5/5 |
| J(0,2) J(1,2) J(2,2) J(2,1) | `jr` | 4/4 |
| W(1,2) W(0,2) | `wra` | 2/2 |
| W(2,0) W(2,1) | `wrb` | 2/2 |
| F(2,7) F(1,7) F(0,7) | `fp` | 3/3 |
| J(1,6) J(0,6) | `jp` | 2/2 |
| W(8,1) W(8,2) | `wo01` | 2/2 |
| W(8,4) W(7,4) W(8,5) W(7,5) W(8,6) W(8,7) W(7,7) | `wo02` | 2/7 |
| W(7,3) | `wo03` | 1/1 |
| W(6,0) | `wo04` | 1/1 |
| W(6,3) W(6,4) W(6,5) | `wo05` | 0/3 |
| W(6,6) W(6,7) W(7,6) | `wo06` | 0/3 |
| W(7,0) W(8,0) | `wo07` | 0/2 |
| F(6,0) F(6,1) F(5,1) F(5,0) F(4,0) F(3,0) | `fo01` | 3/6 |
| F(4,3) F(3,3) F(2,3) F(1,3) F(2,4) F(1,4) F(1,5) | `fo02` | 4/7 |
| F(0,4) F(0,5) F(0,6) F(1,6) F(2,6) F(2,5) F(3,6) | `fo03` | 6/7 |
| F(4,6) | `fo04` | 1/1 |
| F(5,6) | `fo05` | 1/1 |
| F(4,7) | `fo06` | 1/1 |
| F(3,4) F(3,5) | `fo07` | 0/2 |
| F(5,2) F(5,3) F(6,2) F(6,3) F(7,3) F(7,4) F(8,4) | `fo08` | 0/7 |
| F(6,4) | `fo09` | 0/1 |
| F(6,5) F(6,6) F(7,5) F(7,6) F(7,7) F(8,6) F(8,5) | `fo10` | 0/7 |
| F(6,7) | `fo11` | 0/1 |
| F(7,0) F(7,1) F(8,0) F(8,1) F(7,2) F(8,2) F(8,3) | `fo12` | 0/7 |
| F(8,7) | `fo13` | 0/1 |
| J(6,0) J(5,0) J(5,1) J(5,2) J(6,1) J(7,1) J(7,0) | `jo01` | 2/7 |
| J(3,2) J(3,3) J(4,2) J(2,3) J(1,3) | `jo02` | 4/5 |
| J(0,4) J(0,5) J(1,5) J(1,4) J(2,4) | `jo03` | 5/5 |
| J(5,5) J(6,5) | `jo04` | 1/2 |
| J(4,6) J(4,7) J(3,7) J(5,7) J(2,7) J(1,7) J(0,7) | `jo05` | 4/7 |
| J(2,0) | `jo06` | 1/1 |
| J(2,5) | `jo07` | 0/1 |
| J(3,6) | `jo08` | 0/1 |
| J(4,3) J(5,3) | `jo09` | 0/2 |
| J(5,4) | `jo10` | 0/1 |
| J(6,2) J(7,2) J(7,3) J(6,3) J(6,4) J(7,4) J(7,5) | `jo11` | 0/7 |
| J(6,6) J(6,7) J(7,6) J(7,7) | `jo12` | 0/4 |
| W(0,5) | `wm01` | 1/1 |
| W(1,6) W(1,7) W(0,7) W(2,7) | `wm02` | 3/4 |
| W(3,6) W(4,6) W(4,7) W(5,7) | `wm03` | 4/4 |
| W(5,5) W(4,5) W(5,4) W(5,3) W(5,2) W(3,5) W(4,4) | `wm04` | 3/7 |
| W(0,4) W(0,3) | `wm05` | 2/2 |
| W(2,2) W(2,3) W(3,3) W(3,2) W(4,3) W(4,2) W(4,1) | `wm06` | 0/7 |
| W(2,6) | `wm07` | 0/1 |
| W(3,0) W(3,1) W(4,0) W(5,0) | `wm08` | 0/4 |
| W(3,4) | `wm09` | 0/1 |
| W(5,1) | `wm10` | 0/1 |

Seam and door sectors: the arches `a_fw1` and `a_fw1_b` (W(6,0)\|F(6,0), a step at 8 and 16); `a_fw2` (F(2,0)\|W(2,0)) and `a_jw` (J(0,2)\|W(0,2)), whose tiles belong to the precinct sectors on each side; the doors `d_blue` (with `d_blue_step`), `d_yellow` (`d_yellow_step`), `d_red` (`d_red_step`), `d_hall`, `d_court`, `d_exit`; the posterns `p_jf` (J(7,0) to F(0,7)), `p_wj` (W(0,7) to J(0,7)), `p_wf` (W(4,0) to F(4,0)), each with its `_step`, and `p_fh` (F(8,0) to the hall); the gates `g_b0`, `g_y0`, `g_r0` (the x-gates) and `g_b1`, `g_b2`, `g_y1`, `g_y2`, `g_r1`, `g_r2`; the windows `win_30`, `win_90`, `win_150`, `win_210`, `win_270`, `win_330`.

### Dead ends, payoffs and checkpoints

Deviation is cells from the nearest cell on the solution, in the state the player meets it.

| At | Dead end (deviation) | Payoff |
|---|---|---|
| a | W(6,3), 5 (the far leat) | **the chaingun** and a box of bullets, with a shotgunner in the cell |
| - | W(8,0), 3 (behind the sluice house) | a stimpack and 4 shells, beside the hall's wall |
| b | F(8,7), 7 (the east works' north-east corner) | **the super shotgun** and a box of shells, with a hell knight in front of them facing you as you come up from (8,6): an ambush you see coming, and the weapon that changes every fight after it |
| s1 | F(7,7), 6 (the east works) | a carved face (`MARBFAC4`) in the outer wall: secret 1, green armor and a backpack; a stimpack in the cell |
| c | F(8,1), 15 (the east works' far end) | a medikit; the postern home is in the cell before it, F(8,0) |
| - | F(6,4), 2; F(2,4), 1; F(1,5), 2 | 4 shells at F(6,4); the others empty, seen from their mouths |
| e | J(7,7), 13 (the west timber yard, the Joinery's far corner) | **blue armor**, a revenant round the last bend, and a carved face: secret 2, the **rocket launcher** and a box of rockets |
| f | J(7,0), 4 (a branch of e) | a stimpack and the postern back into the Foundry's blue pocket |
| d | J(5,3), 3 (off the feather loft) | a box of shells and a medikit |
| - | J(2,5), J(3,6), J(5,4), J(5,7), J(6,5), 1 each; J(0,7), 2 (the Waterworks' postern lands here) | empty; each seen from its mouth or one turn in |
| h | W(5,0), 6 (the cisterns) | a carved face: secret 3, a **soulsphere**; a medikit in the cell; the postern into the Foundry is in the cell beside it, W(4,0) |
| i | W(2,2), 5 (the cisterns, against the precinct's wall) | a medikit and 4 shells |
| k | W(5,1), 5 (the cisterns) | a box of shells and a stimpack |
| j | W(5,2), 3 (off (5,5)) | 4 shells and a stimpack |
| - | W(2,6), 1; W(0,7), 1 (the postern to the Joinery) | empty |

**Checkpoints:** the three keys, in order blue, yellow, red. Each key is at the dead end of a branch that leaves the route beyond its door's cell, so you find it by walking away from the door. Each key's W1 line slams its x-gate, opens its g-gates, and is heard.

### Wayfinding

- **Landmark: Daedalus's tower**, seen only through six barred windows round the court, each onto a different face. From the saw-pit nook (the first view, step 5) you see the exit face; on the precinct lap, the waterfall, the lancet, the exit face again, the horned face, the furnace mouth and the gargoyle, in that order. So a window says which face you are looking at, and so where on the circle you are, which MAP01's round obelisk couldn't. The court's light (208, sky) spills through each window into its cell, so a window is found by its light. No wall in the maze is lower than its ceiling, so nothing is seen over one.
- **District landmarks**, one or two per wing, each a shaped room or a column of light: the sluice house (W-out), the furnace's glowing hearth and the chimney's daylight (the Foundry), the feather loft open to the sky (the Joinery), the mill wheel (the Waterworks).
- **Home base: the drafting hall**, a shaped room at the maze's east corner. It is the start, and the east works' postern brings a lost player back to it.
- **Districts: five**, each with its own material, floor, ceiling and light, and a row each in **Materials**: W-out (`STONE2`, 0, sky, 160), the Foundry (`BIGBRIK2`, 24, a roof 152 up, 128), the Joinery (`WOOD1`, 48, a roof 176 up, 144), W-main (`STONE3`, -16, sky, 128), the precinct (`STONE6`, -24, sky, 176). The two Waterworks districts are one family on purpose: same wing, never joined.
- **Something to remember every three to five cells**, against MAP03's samey corridors. Each is a feature cell or a room with its own floor, so its flat can change (rule 1). On the solution in the Foundry: the arch (move 11), the anvil hall (14), the slag step (20), the blue door (23), the furnace (28), the chimney (31), the key and its slamming gate (33). In the Joinery: the landing (38), the saw pit and its nook (41), the glue kitchen (47), the yellow door (49), the loft (53), the plank bridge (57), the wing frames (61), the key (62). In W-main: the outfall (67), the culvert (71), the spillway (76), the mill wheel (80), the key (85). These are things that happen, in the same material. The passages between them are alike.
- **Junction marks**: only in W-out, the easy first part (lamp pools 96 across, light 208, light only). None in the Foundry, the Joinery or W-main.
- **Light as a tell**: the seam doorways on the route (arch FW-1, the three locked doors, the court gate) are lit 176 and framed in `SUPPORT3`, so "go to the light" finds the next wing. Posterns are dark plain doors. Inside a wing, no light tells the way on. No light-amp visor.
- **The automap**: every wall draws (no `ML_DONTDRAW` in the maze), and only once seen. No computer area map and no `ML_MAPPED`: this map's job is to get the player lost, and a map in their pocket would undo it. The posterns' old-side faces carry `ML_SECRET`, so they draw as wall. Each window maps the court's ring of faces and a sliver of the precinct cell across the court. The hall's barred window maps one cell of W-out.
- **Sound**: each key's gates are heard slamming and grinding open. The red key also opens a gate far off in the Joinery, and the player hears it. The court gate is heard shutting.
- **A look before entering**: from the hall, the maze's corner (two walls meeting at 120 degrees: the cube's edge) and one cell of the Waterworks through bars. Never the layout.

### Escape hatch, and crossing once

- **Escape hatches**: the posterns. Each leads from a wing's long false path back into a wing already walked: F(8,0) (the end of the east works) to the drafting hall; J(7,0) (the west timber yard) to the Foundry's blue pocket, beside the blue door; W(4,0) (the cisterns) to the Foundry's anvil hall; W(0,7) (beside the outfall) to the Joinery's wing frames. None leads ahead, and each opens only from the newer side, so none can skip a key. They are also the loops that cross the seams: once opened, a doorway may lead on or back, and the player has to know which.
- **What changes on the way back**: the route never re-walks a stretch of maze. Each key's pocket is new ground that lets the player out at the door's own cell; the precinct lap is new ground all round; and the x-gates shut the long key branches behind the player. Re-walked cells on the whole solution: the blue door's cell, the yellow door's cell, and the saw-pit nook (3 of 100 moves).

### Monsters in the maze

Placed, mostly deaf, each on a passage where you meet it round a corner, facing the way you arrive. UV; * marks HMP and UV only; easy keeps about 40%.

| Where | Monsters | Role |
|---|---|---|
| W-out: the leat W(8,3) | 2 zombiemen (deaf, facing W(8,2)) | the first shots |
| W-out: the sluice house | 2 imps (deaf), shotgunner (deaf, across the run) | the first room fight: round the run |
| W-out: (a) W(6,3) | shotgunner (deaf) | guards the chaingun |
| F-out: F(6,1), F(5,1) | 2 zombiemen (one *, deaf) | at the arch |
| F-out: the anvil hall | 2 imps (deaf), demon (deaf) | a loop fight round the anvil block |
| F-out: F(0,4) | shotgunner (deaf, facing south) | round the corner at the end of the j3 run, not down it |
| F-out: the slag step, the blue door F(1,6) | imp; imp and zombieman* (deaf) | |
| F-out: the furnace | chaingunner (deaf, behind the hearth), 2 imps (deaf) | round the hearth |
| F-out: the chimney | demon (deaf) | in the daylight |
| F-out: the blue pocket F(1,7) | 2 imps (awake) | the gate opens on them |
| F-out: the east works | hell knight at (b) (deaf, facing south), 2 spectres at F(7,3) and F(8,4) (deaf), imp* at F(7,1), shotgunner at F(8,1) | the false path's fights; the knight is an ambush you see coming |
| J-out: the landing J(6,0)-J(5,0) | 2 shotgunners (one *), zombieman (deaf, facing the door) | waiting behind the blue door |
| J-out: the saw pit | 2 demons (deaf), imp | round the pit |
| J-out: J(2,3) | chaingunner (deaf, facing east) | round the corner |
| J-out: the glue kitchen, the yellow door | 2 imps (one *); shotgunner (deaf) | |
| J-out: the feather loft | revenant (deaf, behind the timber stack), 2 imps (deaf) | the loft's fight, under the sky |
| J-out: the plank bridge | hell knight (deaf, facing J(5,5)) | met on the step |
| J-out: the wing frames J(2,7) | shotgunner (deaf) | |
| J-out: the yellow pocket J(1,6) | 2 imps (awake) | the gate opens on them |
| J-out: the west timber yard | hell knight J(7,4), revenant J(7,6) (deaf, round the last bend), 2 spectres J(6,2), J(7,2) (deaf) | the false path's fights |
| W-main: the landing W(0,5) | 2 spectres (deaf) | in the dark, the first thing behind the yellow door |
| W-main: the outfall | cacodemon (awake) | drifts over the water and the south passages |
| W-main: W(2,7) | 2 imps (one *, deaf) | |
| W-main: the culvert | chaingunner (deaf, facing east out of it) | the dark cell |
| W-main: the spillway | hell knight (deaf, facing up the step) | |
| W-main: W(4,5); the mill wheel | imp; revenant and imp (deaf) | a loop fight round the pool |
| W-main: W(0,4), W(0,3) | 2 shotgunners (one *, deaf) | before the key |
| W-main: the cisterns | demon W(4,2), spectre W(3,1), imp W(5,1) (deaf), cacodemon (awake, over W(3,3)) | the false path's fights |
| precinct: J(1,2), J(2,2) | 2 imps (deaf, facing the windows) | met on the lap |
| precinct: F(2,2), F(2,0) | hell knight (deaf), chaingunner (deaf, facing F(2,1)) | the lap's real fight |
| precinct: W(2,1) | shotgunner* (deaf) | at the court gate |
| the court (teleported in, awake) | arch-vile, 2 revenants, mancubus, 2 hell knights, 4 imps | the set piece |

78 monsters, about 11,400 HP: W-out 6 (220), F-out 20 (1,830), J-out 21 (2,830), W-main 16 (2,630), precinct 5 (720), court 10 (3,140). Heavies (7 knights, 5 revenants, 2 cacodemons, the arch-vile and the mancubus) are 16 of 78. The set's first arch-vile and mancubus are both in the court.

- **Width against the largest monster.** Passages are 124 wide square to their walls, the seam doorways 124, the rooms about 300. Demons (92), spectres, cacodemons (94), knights (80), revenants and the arch-vile (72) go everywhere a player can. The mancubus (128) is only in the court, whose ring round the tower is 288 wide. No arachnotron.
- **No pathfinding needed.** Every placed monster is met where it stands. The pocket imps are released by the gate the player opens. The court's monsters arrive in front of the faces, in the fight's ring.
- **Sight**: walls are one-sided, so no monster sees the player except down the passage they share. The court is empty until the step lines, so no monster sees the player through a window on the lap.
- **Sound zones**: every seam doorway, door, postern and gate line blocks sound (`SOUND_BETWEEN`), so each district is its own zone: W-out, F-out, J-out, W-main, the precinct, the court. The blue and yellow pockets are their own zones until their gates open. Check with `scripts/tools/wake.py` from the sluice house, the anvil hall, the saw pit, the mill wheel and W(2,1).
- **Hitscan range**: the longest straight runs are five cells (about 1,080): row j3 in the Foundry (its shotgunner is round the corner at (0,4)), and the W-out outer wall W(8,1)-(8,5) (its zombiemen are 2 cells in). No hitscanner stands at the end of a run longer than three cells.
- **Health** is in the payoffs (c, d, h, i, j, k, s1), on the route at the hall, the furnace, the pockets, the saw pit, the loft, the culvert, the mill wheel and the precinct, and in secret 3's soulsphere.

### Expected getting lost

- **W-out** (the easy part): 30-60 s. The lamp pools and the sky make it readable. The far leat (11 cells, a loop, the chaingun) is the first false path, 20-40 s.
- **The Foundry**: the first real maze, under a roof, with no junction marks. The blue door is reached about 1:30-2:30 in. From it the way on is east, back past the furnace, so a player who has seen the furnace once can't tell whether they're going on or round. **The east works** (29 cells, two loops, deviation 15) are where a player is first truly lost. They look like the way on from the furnace and the chimney, and their loops never end in a wall that says "wrong". 1-3 minutes, and the **first L press**. The postern home at its far end is the way out for a player who gives up.
- **The Joinery**: a new grain (no wall on the axes) and a new height. The saw-pit nook's window shows the tower and the red door at once (orientation, and a promise). The yellow door is reached about 1 minute in. The way to the key doubles back past the loft. **The west timber yard** (deviation 13) is the second place to be lost, 1-2 minutes, with the **second L press**. The automap's walls now lean the other way from the Foundry's.
- **W-main**: dark, the red key two cells through the wall from the landing, and the way on runs the other way, round the wing's whole outer half. A player who reads the automap sees how close the key is and can't get to it. 2-4 minutes including the cisterns, and the **third L press**.
- **The precinct lap and the court**: no choice; 1-2 minutes of fights and windows.
- **Total first play: 10-15 minutes**, fights included; under 5 for a player who never takes a false path. Predictions have run long (MAP02: 3-5 predicted, 1:38 played; MAP03: 6-10 predicted, 5:48 played, never lost). This one should be slower because its solution is 1.6x MAP03's. Each part's goal (the key) is unknown until found, and the door it opens was passed somewhere else. The three grains make the automap hard to read across wings. The gates change the map behind the player, and the posterns open doorways that lead back. A first play under 7 minutes with no L press means the maze is still too readable: see the top of doom-maze. Stalls in the hall, at a locked door with its key already in hand, or in the precinct mean a cue is missing.

## Sketch

Generated from the graphs above: every cell and passage is two 2x2 or 1x2 tiles of the wing's lattice, traced into one outline per sector. Neighbouring sectors share every vertex along their common edges, and the court, tower, room centres and exit are islands drawn over the space they stand in.

**This drawing is the map as built** (rewritten from `levels/daedalus_works.py` by `scripts/tools/sketch.py --from-module`), no longer the plan as approved. The approved plan's sketch was this doc's sketch block before the build; the doc was not yet committed, so no commit holds it. The differences are listed in **As built**.

```sketch
# name        floor/ceil  tags        : outline (map units), generated from levels/daedalus_works.py
a_fw1         16/152                   : 1368,0 1440,0 1512,0 1476,62 1404,62 1332,62
a_fw1_b       8/152                   : 1368,0 1440,0 1512,0 1476,-62 1404,-62 1332,-62
anvil         24/176                   : 576,248 648,248 720,248 792,248 864,248 936,248 900,310 864,372 828,434 792,496 756,558 684,558 612,558 540,558 468,558 396,558 432,496 468,434 504,372 540,310
anvil_block   64/176                   : 648,372 720,372 684,434 612,434
fo01          24/176                   : 1044,62 1116,62 1188,62 1260,62 1224,124 1188,186 1152,248 1224,248 1260,186 1296,124 1332,62 1404,62 1476,62 1440,124 1404,186 1368,248 1332,310 1296,372 1224,372 1152,372 1080,372 1008,372 936,372 864,372 900,310 936,248 1008,248 1044,186 972,186 900,186 828,186 756,186 720,248 648,248 576,248 612,186 648,124 684,62 756,62 828,62 900,62 908,62 1036,62
fo02          24/176                   : -144,620 -72,620 0,620 72,620 144,620 216,620 288,620 360,620 432,620 504,620 576,620 612,558 684,558 756,558 720,620 684,682 648,744 576,744 504,744 432,744 360,744 288,744 216,744 180,806 144,868 108,930 36,930 -36,930 0,868 36,806 72,744 0,744 -36,806 -72,868 -108,930 -144,992 -180,1054 -216,1116 -288,1116 -360,1116 -324,1054 -288,992 -252,930 -216,868 -180,806 -144,744 -216,744 -180,682
fo03          24/176                   : -612,1178 -576,1116 -540,1054 -504,992 -468,930 -432,868 -396,806 -360,744 -288,744 -216,744 -252,806 -288,868 -324,930 -360,992 -396,1054 -432,1116 -468,1178 -396,1178 -324,1178 -252,1178 -180,1178 -144,1116 -108,1054 -72,992 0,992 72,992 144,992 108,1054 72,1116 0,1116 -36,1178 36,1178 108,1178 180,1178 252,1178 216,1240 180,1302 108,1302 36,1302 -36,1302 -108,1302 -180,1302 -252,1302 -324,1302 -396,1302 -468,1302 -532,1302 -540,1302 -612,1302 -684,1302 -680,1296 -616,1185
fo04          24/176                   : 288,1116 360,1116 432,1116 396,1178 360,1240 324,1302 252,1302 180,1302 216,1240 252,1178
fo05          24/176                   : 504,1116 576,1116 648,1116 612,1178 576,1240 540,1302 504,1364 432,1364 360,1364 396,1302 432,1240 468,1178
fo06          24/176                   : 144,1364 216,1364 288,1364 360,1364 324,1426 288,1488 216,1488 144,1488 72,1488 108,1426
fo07          24/176                   : 252,806 324,806 396,806 468,806 432,868 396,930 324,930 288,992 252,1054 216,1116 144,1116 72,1116 108,1054 144,992 180,930 216,868
fo08          24/176                   : 900,434 972,434 1044,434 1116,434 1188,434 1260,434 1224,496 1188,558 1152,620 1224,620 1296,620 1368,620 1332,682 1296,744 1260,806 1332,806 1404,806 1476,806 1440,868 1404,930 1332,930 1260,930 1188,930 1116,930 1044,930 1080,868 1116,806 1152,744 1080,744 1008,744 936,744 972,682 1008,620 1044,558 972,558 936,620 900,682 864,744 828,806 756,806 684,806 720,744 756,682 792,620 828,558 864,496
fo09          24/176                   : 828,806 900,806 972,806 1044,806 1008,868 972,930 900,930 828,930 756,930 792,868
fo10          24/176                   : 720,1488 756,1426 792,1364 828,1302 864,1240 900,1178 936,1116 864,1116 828,1178 792,1240 756,1302 720,1364 648,1364 576,1364 612,1302 648,1240 684,1178 720,1116 756,1054 792,992 864,992 936,992 1008,992 1080,992 1152,992 1116,1054 1080,1116 1044,1178 1116,1178 1152,1116 1188,1054 1224,992 1260,930 1332,930 1404,930 1368,992 1332,1054 1296,1116 1260,1178 1224,1240 1188,1302 1152,1364 1080,1364 1008,1364 1044,1302 972,1302 936,1364 900,1426 864,1488 840,1488 824,1488 760,1488 744,1488
fo11          24/176                   : 504,1364 576,1364 648,1364 720,1364 684,1426 648,1488 576,1488 504,1488 432,1488 468,1426
fo12          24/176                   : 1836,186 1800,248 1764,310 1728,372 1656,372 1584,372 1620,310 1656,248 1692,186 1620,186 1584,248 1548,310 1512,372 1476,434 1548,434 1620,434 1692,434 1656,496 1620,558 1584,620 1548,682 1512,744 1476,806 1404,806 1332,806 1368,744 1404,682 1440,620 1476,558 1404,558 1332,558 1260,558 1296,496 1332,434 1368,372 1404,310 1440,248 1476,186 1512,124 1548,62 1620,62 1692,62 1764,62 1836,62 1908,62 1904,69 1840,179
fo13          24/176                   : 1008,1364 1080,1364 1152,1364 1116,1426 1080,1488 1008,1488 936,1488 972,1426
fo_chimney    32/320       sky         : 360,1364 432,1364 504,1364 468,1426 432,1488 360,1488 288,1488 324,1426
fo_key        24/176                   : -72,1364 0,1364 36,1364 72,1364 36,1426 0,1488 -36,1488 -72,1488 -144,1488 -108,1426
fo_slag       40/176                   : -288,620 -216,620 -144,620 -180,682 -216,744 -288,744 -360,744 -324,682
fp            24/176                   : -720,1364 -648,1364 -576,1364 -568,1364 -504,1364 -432,1364 -360,1364 -288,1364 -216,1364 -144,1364 -180,1426 -216,1488 -288,1488 -360,1488 -432,1488 -504,1488 -576,1488 -648,1488 -720,1488 -792,1488 -788,1481 -724,1371
fr            -24/288       sky         : -180,434 -108,434 -36,434 36,434 108,434 180,434 252,434 288,372 324,310 360,248 396,186 432,124 468,62 504,0 576,0 648,0 612,62 576,124 540,186 504,248 468,310 432,372 396,434 360,496 324,558 252,558 180,558 108,558 36,558 -36,558 -108,558 -180,558 -252,558 -248,552 -184,441
furnace       24/232                   : 468,806 540,806 612,806 684,806 756,806 828,806 792,868 756,930 720,992 684,1054 648,1116 576,1116 504,1116 432,1116 360,1116 288,1116 324,1054 360,992 396,930 432,868
hall_win      32/128                   : 1908,-62 1980,-62 1944,-124 1908,-186 1836,-186 1872,-124
hearth        96/232       liquid      : 540,930 612,930 576,992 504,992
jo01          48/224                   : -900,1426 -936,1364 -972,1302 -1008,1240 -1044,1178 -1080,1116 -1044,1054 -1008,992 -972,930 -936,868 -900,806 -864,744 -900,682 -936,620 -972,558 -936,496 -900,434 -864,496 -828,558 -792,620 -756,558 -720,620 -684,682 -720,744 -684,806 -648,744 -612,806 -576,868 -612,930 -648,992 -684,1054 -720,1116 -724,1123 -788,1234 -792,1240 -828,1178 -864,1116 -828,1054 -792,992 -756,930 -792,868 -828,930 -864,992 -900,1054 -936,1116 -900,1178 -864,1240 -828,1302 -832,1309 -896,1419
jo02          48/224                   : -468,-434 -504,-372 -540,-310 -576,-248 -612,-186 -648,-124 -684,-62 -720,0 -684,62 -648,124 -612,186 -576,248 -612,310 -648,372 -684,310 -720,372 -684,434 -720,496 -756,558 -792,496 -828,434 -864,372 -828,310 -792,248 -756,186 -792,124 -828,62 -864,0 -828,-62 -792,-124 -756,-186 -720,-248 -684,-310 -648,-372 -612,-434 -576,-496 -540,-558 -504,-496
jo03          48/224                   : -612,-930 -576,-868 -540,-806 -504,-744 -468,-682 -504,-620 -540,-558 -576,-620 -612,-682 -648,-744 -684,-806 -720,-744 -684,-682 -648,-620 -612,-558 -648,-496 -684,-434 -720,-372 -756,-310 -792,-248 -828,-186 -864,-248 -900,-310 -864,-372 -828,-434 -792,-496 -756,-558 -792,-620 -828,-682 -864,-744 -828,-806 -792,-868 -760,-923 -756,-930 -720,-992 -684,-1054 -680,-1048 -616,-937
jo04          48/224                   : -1116,-62 -1152,0 -1188,62 -1224,124 -1260,186 -1296,248 -1332,310 -1368,248 -1404,186 -1368,124 -1332,62 -1296,0 -1332,-62 -1296,-124 -1260,-186 -1224,-124 -1188,-186 -1152,-124
jo05          48/224                   : -828,-1302 -864,-1240 -900,-1178 -936,-1116 -972,-1054 -1008,-992 -1040,-937 -1044,-930 -1080,-868 -1116,-806 -1120,-799 -1152,-744 -1188,-682 -1224,-620 -1260,-558 -1224,-496 -1188,-434 -1152,-372 -1188,-310 -1224,-248 -1260,-186 -1296,-248 -1332,-310 -1296,-372 -1332,-434 -1368,-372 -1404,-310 -1440,-248 -1476,-310 -1512,-372 -1476,-434 -1440,-496 -1404,-558 -1368,-620 -1332,-682 -1296,-744 -1260,-806 -1224,-868 -1188,-930 -1152,-992 -1116,-1054 -1080,-1116 -1044,-1178 -1008,-1240 -972,-1302 -936,-1364 -900,-1426 -896,-1420 -832,-1309
jo06          48/224                   : -360,496 -396,558 -432,496 -468,434 -436,379 -432,372 -396,310 -360,248 -324,310 -288,372 -292,379 -356,490
jo07          48/224                   : -828,-558 -864,-496 -900,-434 -936,-372 -972,-434 -1008,-496 -972,-558 -936,-620 -900,-682 -864,-620
jo08          48/224                   : -1008,-496 -1044,-434 -1080,-372 -1116,-434 -1152,-496 -1188,-558 -1152,-620 -1116,-682 -1080,-620 -1044,-558
jo09          48/224                   : -828,186 -864,248 -900,310 -936,372 -972,434 -1008,496 -1044,434 -1080,372 -1044,310 -1008,248 -972,186 -1008,124 -972,62 -936,0 -900,62 -864,124
jo10          48/224                   : -1008,124 -1044,186 -1080,248 -1116,310 -1152,248 -1188,186 -1152,124 -1116,62 -1080,0 -1044,62
jo11          48/224                   : -900,682 -936,744 -972,806 -1008,868 -1044,930 -1008,992 -1044,1054 -1080,1116 -1116,1054 -1152,992 -1188,930 -1224,868 -1260,806 -1296,744 -1260,682 -1224,620 -1188,558 -1224,496 -1260,558 -1296,620 -1332,682 -1368,620 -1404,558 -1440,496 -1476,434 -1512,372 -1548,310 -1512,248 -1476,186 -1440,248 -1404,310 -1368,372 -1332,434 -1296,372 -1260,310 -1224,248 -1188,310 -1152,372 -1116,434 -1080,496 -1044,558 -1080,620 -1116,682 -1152,744 -1116,806 -1080,744 -1044,682 -1008,620 -972,558 -936,620
jo12          48/224                   : -1656,-124 -1620,-186 -1584,-248 -1548,-310 -1512,-248 -1476,-186 -1440,-124 -1404,-62 -1368,0 -1404,62 -1440,124 -1476,186 -1512,248 -1548,310 -1584,248 -1620,186 -1584,124 -1548,62 -1512,0 -1548,-62 -1584,0 -1620,62 -1656,124 -1692,62 -1728,0 -1716,-20 -1708,-34 -1676,-90 -1668,-104
jo_glue       32/224                   : -396,-558 -432,-496 -468,-434 -504,-496 -540,-558 -504,-620 -468,-682 -432,-620
jo_key        48/224                   : -936,-744 -972,-682 -1008,-620 -1044,-682 -1062,-713 -1080,-744 -1044,-806 -1008,-868 -990,-837 -972,-806
jo_planks     64/224                   : -1260,-186 -1296,-124 -1332,-62 -1368,-124 -1404,-186 -1368,-248 -1332,-310 -1296,-248
jp            48/224                   : -720,-1116 -756,-1054 -792,-992 -796,-985 -828,-930 -864,-868 -900,-806 -936,-868 -972,-930 -936,-992 -900,-1054 -864,-1116 -828,-1178 -792,-1240 -756,-1178
jr            -24/288       sky         : -252,-434 -288,-372 -324,-310 -360,-248 -396,-186 -432,-124 -468,-62 -504,0 -468,62 -432,124 -468,186 -504,248 -540,186 -576,124 -612,62 -648,0 -612,-62 -576,-124 -540,-186 -504,-248 -468,-310 -432,-372 -396,-434 -360,-496 -324,-558 -288,-496
jr_step       0/288       sky         : -396,186 -432,248 -468,310 -504,248 -468,186 -432,124
loft          48/320       sky         : -828,-186 -864,-124 -900,-62 -936,0 -972,62 -1008,124 -1044,62 -1080,0 -1116,-62 -1152,-124 -1188,-186 -1152,-248 -1116,-310 -1080,-372 -1044,-434 -1008,-496 -972,-434 -936,-372 -900,-310 -864,-248
mill_pool     -32/256       liquid sky  : -108,-930 -36,-930 -72,-992 -144,-992
saw_pit       24/224                   : -540,558 -576,620 -612,558 -576,496
sawpit        48/224                   : -396,558 -432,620 -468,682 -504,744 -540,806 -576,868 -612,806 -648,744 -684,682 -720,620 -756,558 -720,496 -684,434 -648,372 -612,310 -576,248 -540,310 -504,372 -468,434 -432,496
sluice        0/256       sky         : 1224,-248 1296,-248 1368,-248 1440,-248 1512,-248 1584,-248 1548,-310 1512,-372 1476,-434 1440,-496 1404,-558 1332,-558 1260,-558 1188,-558 1116,-558 1044,-558 1080,-496 1116,-434 1152,-372 1188,-310
sluice_run    -8/256       liquid sky  : 1296,-372 1368,-372 1332,-434 1260,-434
timber        144/320       sky         : -972,-186 -1008,-124 -1044,-186 -1008,-248
wheel         -16/256       sky         : -180,-806 -108,-806 -36,-806 36,-806 108,-806 180,-806 144,-868 108,-930 72,-992 36,-1054 0,-1116 -72,-1116 -144,-1116 -216,-1116 -288,-1116 -360,-1116 -324,-1054 -288,-992 -252,-930 -216,-868
win_150       80/144                   : -252,310 -288,372 -324,310 -360,248 -324,186 -288,248
win_210       8/72                    : -360,-124 -396,-62 -432,0 -468,-62 -432,-124 -396,-186
win_270       8/72                    : -144,-372 -72,-372 0,-372 -36,-434 -108,-434 -180,-434
win_30        8/72                    : 396,62 468,62 432,124 396,186 324,186 360,124
win_330       8/72                    : 396,-62 468,-62 432,-124 396,-186 324,-186 360,-124
win_90        8/72                    : 72,372 144,372 216,372 180,434 108,434 36,434
wm01          -16/256       sky         : -504,-992 -432,-992 -360,-992 -396,-1054 -432,-1116 -468,-1178 -540,-1178 -612,-1178 -576,-1116 -572,-1110 -508,-999
wm02          -16/256       sky         : -360,-1488 -432,-1488 -504,-1488 -576,-1488 -648,-1488 -720,-1488 -792,-1488 -788,-1482 -724,-1371 -720,-1364 -648,-1364 -576,-1364 -504,-1364 -468,-1302 -540,-1302 -504,-1240 -468,-1178 -396,-1178 -324,-1178 -252,-1178 -288,-1240 -324,-1302 -360,-1364 -288,-1364 -216,-1364 -144,-1364 -72,-1364 -108,-1426 -144,-1488 -216,-1488 -272,-1488 -304,-1488
wm03          -16/256       sky         : 36,-1178 108,-1178 180,-1178 252,-1178 324,-1178 396,-1178 360,-1240 324,-1302 288,-1364 360,-1364 396,-1302 468,-1302 540,-1302 504,-1364 468,-1426 432,-1488 360,-1488 288,-1488 216,-1488 144,-1488 72,-1488 108,-1426 144,-1364 180,-1302 108,-1302 72,-1364 0,-1364 -72,-1364 -36,-1302 0,-1240
wm04          -16/256       sky         : 72,-992 144,-992 216,-992 288,-992 360,-992 396,-930 324,-930 360,-868 396,-806 468,-806 540,-806 612,-806 576,-868 540,-930 504,-992 576,-992 612,-930 648,-868 684,-806 720,-744 756,-682 792,-620 828,-558 864,-496 900,-434 972,-434 1044,-434 1008,-496 972,-558 936,-620 900,-682 864,-744 828,-806 792,-868 756,-930 720,-992 684,-1054 648,-1116 612,-1178 540,-1178 468,-1178 504,-1116 432,-1116 360,-1116 288,-1116 216,-1116 144,-1116 72,-1116 0,-1116 36,-1054
wm05          -16/256       sky         : -288,-620 -216,-620 -144,-620 -180,-682 -216,-744 -220,-751 -252,-806 -180,-806 -216,-868 -252,-930 -324,-930 -396,-930 -468,-930 -432,-868 -396,-806 -360,-744 -324,-682
wm06          -16/256       sky         : 252,-434 324,-434 396,-434 360,-496 324,-558 288,-620 360,-620 396,-558 432,-496 468,-434 504,-372 576,-372 648,-372 612,-434 576,-496 540,-558 504,-620 576,-620 612,-558 648,-496 684,-434 720,-372 756,-310 792,-248 828,-186 900,-186 972,-186 936,-248 1008,-248 972,-310 936,-372 864,-372 828,-434 792,-496 756,-558 720,-620 684,-682 648,-744 612,-806 540,-806 468,-806 504,-744 432,-744 360,-744 288,-744 216,-744 144,-744 72,-744 108,-682 144,-620 180,-558 216,-496
wm07          -16/256       sky         : -144,-1116 -72,-1116 0,-1116 -36,-1178 -72,-1240 -108,-1302 -180,-1302 -252,-1302 -216,-1240 -180,-1178
wm08          -16/256       sky         : 1260,-62 1224,-124 1188,-186 1116,-186 1044,-186 972,-186 900,-186 828,-186 756,-186 720,-248 684,-310 648,-372 576,-372 504,-372 540,-310 576,-248 612,-186 648,-124 684,-62 756,-62 828,-62 900,-62 908,-62 1036,-62 1044,-62 1116,-62 1140,-62 1156,-62 1220,-62 1236,-62
wm09          -16/256       sky         : 180,-806 252,-806 324,-806 396,-806 360,-868 324,-930 252,-930 180,-930 108,-930 144,-868
wm10          -16/256       sky         : 1008,-248 1080,-248 1152,-248 1116,-310 1080,-372 1008,-372 936,-372 972,-310
wm_culvert    -16/80                    : -72,-1364 0,-1364 72,-1364 36,-1426 0,-1488 -72,-1488 -144,-1488 -108,-1426
wm_key        -16/256       sky         : -72,-620 -36,-620 0,-620 72,-620 36,-682 0,-744 -72,-744 -108,-744 -144,-744 -108,-682
wm_outfall    -32/256       liquid sky  : -612,-1178 -540,-1178 -468,-1178 -504,-1240 -540,-1302 -612,-1302 -684,-1302 -648,-1240
wm_spill      -32/256       sky         : 468,-1178 540,-1178 612,-1178 576,-1240 540,-1302 468,-1302 396,-1302 432,-1240
wo01          0/256       sky         : 1728,-372 1692,-434 1656,-496 1620,-558 1584,-620 1512,-620 1440,-620 1476,-558 1512,-496 1548,-434 1584,-372 1620,-310 1656,-248 1728,-248 1800,-248 1796,-254 1732,-365
wo02          0/256       sky         : 720,-1488 648,-1488 684,-1426 720,-1364 792,-1364 864,-1364 936,-1364 1008,-1364 1044,-1302 1080,-1240 1116,-1178 1152,-1116 1080,-1116 1044,-1178 972,-1178 900,-1178 936,-1116 864,-1116 900,-1054 936,-992 1008,-992 1080,-992 1152,-992 1224,-992 1260,-930 1188,-930 1116,-930 1044,-930 1080,-868 1116,-806 1152,-744 1224,-744 1296,-744 1260,-806 1332,-806 1368,-744 1440,-744 1512,-744 1476,-806 1440,-868 1404,-930 1368,-992 1332,-1054 1296,-1116 1260,-1178 1224,-1240 1188,-1302 1152,-1364 1116,-1426 1080,-1488 1008,-1488 936,-1488 864,-1488 808,-1488 776,-1488
wo03          0/256       sky         : 1260,-558 1332,-558 1404,-558 1368,-620 1332,-682 1296,-744 1224,-744 1152,-744 1188,-682 1224,-620
wo04          0/256       sky         : 1332,-62 1404,-62 1476,-62 1440,-124 1404,-186 1368,-248 1296,-248 1224,-248 1260,-186 1296,-124
wo05          0/256       sky         : 1008,-620 1080,-620 1152,-620 1116,-682 1080,-744 1044,-806 1008,-868 972,-930 936,-992 900,-1054 864,-1116 792,-1116 720,-1116 756,-1054 792,-992 828,-930 864,-868 900,-806 936,-744 972,-682
wo06          0/256       sky         : 684,-1178 756,-1178 828,-1178 900,-1178 972,-1178 1044,-1178 1008,-1240 972,-1302 900,-1302 828,-1302 756,-1302 720,-1364 684,-1426 648,-1488 576,-1488 504,-1488 540,-1426 576,-1364 612,-1302 648,-1240
wo07          0/256       sky         : 1548,-62 1620,-62 1692,-62 1764,-62 1836,-62 1908,-62 1872,-124 1836,-186 1764,-186 1692,-186 1620,-186 1584,-248 1512,-248 1440,-248 1476,-186 1512,-124
wo_leat       -8/256       liquid sky  : 1440,-620 1512,-620 1584,-620 1548,-682 1512,-744 1440,-744 1368,-744 1404,-682
wra           -24/288       sky         : -252,-434 -180,-434 -108,-434 -36,-434 36,-434 108,-434 180,-434 144,-496 108,-558 36,-558 -36,-558 -44,-558 -108,-558 -180,-558 -252,-558 -324,-558 -288,-496
wrb           -24/288       sky         : 360,-248 396,-186 432,-124 468,-62 504,0 576,0 648,0 612,-62 576,-124 540,-186 504,-248 468,-310 432,-372 360,-372 288,-372 292,-365 356,-254
g_b0          24/160       door        : 72,1364 144,1364 108,1426 72,1488 0,1488 36,1426
g_b1          24/24        door        : -144,1364 -72,1364 -108,1426 -144,1488 -216,1488 -180,1426
g_b2          24/24        door        : -684,1302 -612,1302 -540,1302 -576,1364 -648,1364 -720,1364
g_r0          -16/240       door        : -144,-620 -72,-620 -108,-682 -144,-744 -216,-744 -180,-682
g_r1          -16/-16       door        : -36,-558 36,-558 108,-558 72,-620 0,-620 -72,-620
g_r2          24/24        door        : -360,248 -396,310 -432,372 -468,310 -432,248 -396,186
g_y0          48/208       door        : -1008,-868 -1044,-806 -1080,-744 -1116,-806 -1080,-868 -1044,-930
g_y1          48/48        door        : -900,-806 -936,-744 -972,-806 -1008,-868 -972,-930 -936,-868
g_y2          48/48        door        : -684,-1054 -720,-992 -756,-930 -792,-992 -756,-1054 -720,-1116
d_blue_step   36/148                   : -616,1185 -680,1296 -743,1296 -679,1185
d_blue        36/36        door        : -679,1185 -743,1296 -752,1296 -757,1288 -693,1177 -688,1185
d_blue_far    48/148                   : -693,1177 -757,1288 -788,1234 -724,1123
d_yellow_step 24/112                   : -616,-937 -680,-1048 -649,-1102 -585,-991
d_yellow      0/0         door        : -585,-991 -649,-1102 -644,-1110 -635,-1110 -571,-999 -580,-999
d_yellow_far  -16/112                   : -571,-999 -635,-1110 -572,-1110 -508,-999
d_red_step    24/112                   : -292,379 -356,490 -325,544 -261,433
d_red         0/0         door        : -261,433 -325,544 -320,552 -311,552 -247,441 -256,441
d_red_far     -24/112                   : -247,441 -311,552 -248,552 -184,441
p_jf_step     40/160                   : -832,1309 -896,1419 -865,1473 -800,1363
p_jf          32/32        door        : -800,1363 -865,1473 -860,1481 -788,1481 -724,1371 -796,1371
p_wj_step     8/160                   : -724,-1371 -788,-1482 -851,-1482 -787,-1371
p_wj          32/32        door        : -787,-1371 -851,-1482 -860,-1482 -896,-1420 -832,-1309 -796,-1371
p_wf_step     0/144                   : 908,-62 1036,-62 1067,-8 939,-8
p_wf          16/16        door        : 939,-8 1067,-8 1072,0 1036,62 908,62 944,0
p_fh_step     24/144                   : 1904,69 1840,179 1893,179 1958,69
p_fh          16/16        door        : 1958,69 1893,179 1912,179 1976,69
d_hall_step   0/112                   : 1796,-254 1732,-365 1759,-365 1823,-254
d_hall        0/0         door        : 1823,-254 1759,-365 1778,-365 1842,-254
d_hall_far    0/112                   : 1842,-254 1778,-365 1804,-365 1868,-254
gate_hood     -24/216                   : 356,-254 292,-365 283,-365 347,-254
gate_out      -24/88                    : 347,-254 283,-365 265,-365 329,-254
d_court       -24/-24       door        : 329,-254 265,-365 246,-365 310,-254
gate_in       -24/88                    : 310,-254 246,-365 220,-365 284,-254
gstep         -40/448       sky         : 284,-254 230,-254 166,-365 220,-365
hall          0/192                   : 1800,-372 1872,-372 1944,-372 2016,-372 2088,-372 2160,-372 2232,-372 2268,-310 2304,-248 2340,-186 2376,-124 2412,-62 2448,0 2412,62 2376,124 2340,186 2304,248 2268,310 2232,372 2160,372 2088,372 2016,372 1944,372 1872,372 1800,372 1836,310 1872,248 1908,186 1912,179 1976,69 1980,62 2016,0 1980,-62 1944,-124 1908,-186 1872,-248 1868,-254 1804,-365
lamp75        0/256       sky         : 1026,-1023 1098,-1023 1062,-1085 990,-1085
lamp84        0/256       sky         : 1350,-837 1422,-837 1386,-899 1314,-899
lamp85        0/256       sky         : 1242,-1023 1314,-1023 1278,-1085 1206,-1085
plinth_b      32/176                   : -91,1412 -75,1412 -67,1426 -75,1440 -91,1440 -99,1426
plinth_y      56/224                   : -991,-715 -975,-715 -967,-701 -975,-687 -991,-687 -999,-701
plinth_r      -8/256       sky         : 3,-696 19,-696 27,-682 19,-668 3,-668 -5,-682
hood_sec1     24/152                   : 760,1488 824,1488 824,1496 760,1496
d_sec1        24/24        door        : 760,1496 824,1496 824,1512 760,1512
sec1          24/152       secret      : 728,1512 760,1512 824,1512 856,1512 856,1624 728,1624
hood_sec2     48/176                   : -1676,-90 -1708,-34 -1715,-38 -1683,-94
d_sec2        48/48        door        : -1683,-94 -1715,-38 -1729,-46 -1697,-102
sec2          48/176       secret      : -1681,-129 -1697,-102 -1729,-46 -1745,-19 -1842,-75 -1777,-186
hood_sec3     -16/112                   : 1156,-62 1220,-62 1220,-54 1156,-54
d_sec3        -16/-16       door        : 1156,-54 1220,-54 1220,-38 1156,-38
sec3          -16/112       secret      : 1140,-38 1156,-38 1220,-38 1236,-38 1236,46 1140,46
court         -56/448       sky         : 288,-248 324,-186 360,-124 396,-62 432,0 396,62 360,124 324,186 288,248 252,310 216,372 144,372 72,372 0,372 -72,372 -144,372 -216,372 -252,310 -288,248 -324,186 -360,124 -396,62 -432,0 -396,-62 -360,-124 -324,-186 -288,-248 -252,-310 -216,-372 -144,-372 -72,-372 0,-372 72,-372 144,-372 216,-372 220,-365 166,-365 230,-254 284,-254
furnace_mouth -40/72                    : 140,6 76,117 62,109 126,-2
horned_face   0/128                   : 64,124 -64,124 -64,116 64,116
lancet        8/136                   : -112,-55 -104,-69 -97,-65 -105,-51
waterfall     -64/64        liquid      : -32,-124 32,-124 32,-108 -32,-108
gargoyle      0/128                   : 92,-90 124,-34 117,-30 85,-86
ex_lintel     -40/104                   : -76,118 -140,7 -126,-1 -110,27 -78,82 -62,110
ex_alcove     -40/88                    : -62,110 -78,82 -110,27 -126,-1 -112,-9 -48,102
d_exit        -40/-40       door        : -48,102 -112,-9 -99,-17 -34,93
ex_far        -40/88                    : -34,93 -99,-17 -85,-25 -21,85
exit_room     -40/104                   : -12,99 -21,85 -85,-25 -93,-39 18,-103 34,-76 42,-62 74,-6 82,7 98,35
ex_niche      -40/88                    : 74,-6 42,-62 56,-70 88,-15
pad0          -56/448       sky         : -16,-236 16,-236 16,-204 -16,-204
pad1          -56/448       sky         : -207,-126 -175,-126 -175,-94 -207,-94
pad2          -56/448       sky         : 195,59 227,59 227,91 195,91
pad3          -56/448       sky         : 155,128 187,128 187,160 155,160
pad4          -56/448       sky         : 24,204 56,204 56,236 24,236
pad5          -56/448       sky         : -56,204 -24,204 -24,236 -56,236
pad6          -56/448       sky         : -187,128 -155,128 -155,160 -187,160
pad7          -56/448       sky         : -227,59 -195,59 -195,91 -227,91
pad8          -56/448       sky         : 155,-160 187,-160 187,-128 155,-128
pad9          -56/448       sky         : 195,-91 227,-91 227,-59 195,-59
closet        120/256                   : -480,-2400 1000,-2400 1000,-2900 -480,-2900
slot_w        248/256       sky         : 776,-1488 808,-1488 808,-2400 776,-2400
slot_m        248/256       sky         : -304,-1488 -272,-1488 -272,-2400 -304,-2400
plat0         152/256                   : -420,-2690 -340,-2690 -340,-2610 -420,-2610
plat1         152/256                   : -304,-2714 -176,-2714 -176,-2586 -304,-2586
plat2         152/256                   : -140,-2690 -60,-2690 -60,-2610 -140,-2610
plat3         152/256                   : 0,-2690 80,-2690 80,-2610 0,-2610
plat4         152/256                   : 140,-2690 220,-2690 220,-2610 140,-2610
plat5         152/256                   : 280,-2690 360,-2690 360,-2610 280,-2610
plat6         152/256                   : 420,-2690 500,-2690 500,-2610 420,-2610
plat7         152/256                   : 560,-2690 640,-2690 640,-2610 560,-2610
plat8         152/256                   : 700,-2690 780,-2690 780,-2610 700,-2610
plat9         152/256                   : 840,-2690 920,-2690 920,-2610 840,-2610
* 2124,186 start (drafting hall)
* -83,1426 blue key
* -983,-701 yellow key
* 11,-682 red key
* -720,1240 blue door
* -612,-1054 yellow door
* -288,496 red door
* 0,0 the tower
* 288,-310 court gate
* 72,-42 exit switch
* 1044,-682 a chaingun
* 1044,1426 b super shotgun
* 792,1488 secret 1 face
* 1692,310 c medikit
* -1656,0 e blue armor
* -1692,-62 secret 2 face
* -828,1426 f postern to F
* -1008,372 d shells
* 1188,-62 h secret 3 face
* 288,-496 i medikit
* 936,-496 j
* 1044,-310 k
* -828,-1426 postern to J
* 1008,0 postern to F
* 1872,124 postern home
* 558,961 furnace
* 666,403 anvil
* -1008,-186 loft
* -576,558 sawpit
* -90,-961 wheel
* 1314,-403 sluice
```

## Materials

| Area | Walls | Trim | Flats (floor / ceiling) | Reason |
|---|---|---|---|---|
| Drafting hall (`hall`) | `BRICK12` | `SUPPORT3` round the hall door and its barred window | `FLOOR4_8` / `CEIL1_1` | Pale brick and a wooden ceiling: a room for drawing, the home base, unlike any wing. |
| W-out (`wo*`), the leat, the sluice house | `STONE2` | `SUPPORT3` only at the arch FW-1 | `GRNROCK` / `F_SKY1`; the leat and the run `FWATER1` | Grey stone open to the sky, the readable first part. Lamp pools are light only. |
| F-out (`fo*`, `fo_key`, `fp`), the anvil hall | `BIGBRIK2` | - | `FLOOR6_2` / `CEIL5_1` | Sooty brick under a low black roof: the Foundry. One material throughout. |
| The furnace and hearth (`furnace`, `hearth`) | `BIGBRIK2`; hearth faces `FIREWALL` (glowing) | `METAL` round the hearth's faces | `FLOOR6_2` / `CEIL5_1`; hearth top `LAVA1` | The district landmark: fire seen down the passages. |
| The anvil block (`anvil_block`) | `METAL1` (dark plates) | - | `FLOOR4_8` top | Iron in a brick hall, darker than the gate iron (`METAL2`). |
| The chimney (`fo_chimney`), the slag step (`fo_slag`) | `BIGBRIK2` | - | chimney `FLOOR6_2` / `F_SKY1`; slag `FLAT5_7` | The Foundry's only daylight; a step of dark slag. |
| J-out (`jo*`, `jo_key`, `jp`), the saw pit, the glue kitchen, the plank bridge, the wing frames | `WOOD1` | - | `FLAT5_2` / `CEIL1_1`; saw pit `FLAT5_1`; glue kitchen `FLOOR7_1`; plank bridge `FLAT5_1` | Planked timber, the Joinery, one material throughout; each feature its own floor at its own height. |
| The feather loft and timber stack (`loft`, `timber`) | `WOOD1`; the stack `WOOD3` | - | `FLAT5_2` / `F_SKY1`; stack top `CEIL1_1` | The Joinery's landmark: its roof off, a stack of boards in the middle. |
| W-main (`wm*`, `wm_key`), the outfall, the culvert, the spillway | `STONE3` | - | `GRNROCK` / `F_SKY1`; outfall `FWATER2`; culvert `CEIL5_2` ceiling; spillway `FLOOR0_6` | The same wing as W-out, mossier and in shadow: a variant of its family, never joined to it. |
| The mill wheel (`wheel`, `mill_pool`) | `STONE3` | - | `GRNROCK` / `F_SKY1`; pool `FWATER1` | The Waterworks' landmark: a pool in the middle of a room. |
| The precinct (`fr`, `jr`, `wra`, `wrb`) | `STONE6` | `SUPPORT3` at every window and at the precinct's doorways (arches FW-2 and JW-2, the red door, the gates into it) | `FLOOR5_3` / `F_SKY1` | Cracked tan stone round the court in all three wings: one area, the tower's precinct, so its material crosses the seams. |
| Windows (`win_*`) | `STONE6` reveals | `SUPPORT3` jambs | `FLOOR5_3` sill / `CEIL5_1` | A view of the tower, never a way. |
| The court (`court`) | `STONE6` | `SUPPORT3` at the court gate | `FLOOR5_3` / `F_SKY1` | The precinct's stone, the set piece's open space. |
| The tower (`tower`) | `MARBGRAY`; faces: `FIREWALL` recess (30), `MARBFAC3` (90), `BIGDOOR7` under `EXITSIGN` (150), `LITE5` slit (210), `SFALL1` (270), `GSTGARG` (330) | `SUPPORT3` round each face's feature | `FLOOR7_2` top / `F_SKY1` | The landmark: one material, six faces that each differ, so each window tells facing. |
| The exit room (`exit_room`, `d_exit`) | `MARBGRAY`; switch `SW1MARB` under `EXITSIGN` | `SUPPORT3` | `FLOOR7_2` / `CEIL5_1` | Inside the tower. |
| Locked doors (`d_blue`, `d_yellow`, `d_red`), the court gate, the hall door | `BIGDOOR6`; the court gate under `MARBFAC3` | `DOORBLU2`, `DOORYEL2`, `DOORRED2` jambs on the keyed doors; `SUPPORT3` on the others; `DOORTRAK` sides | the step sectors take the higher side's floor | Key colours where the keys matter; the horned face marks the court (MAP03's bull court's code). |
| Gates (`g_*`) | `METAL2` | `DOORTRAK` sides | the wing's flats | The gate code: an iron panel is a wall that moves, the only one. |
| Posterns (`p_*`) | new side `BIGDOOR5`; old side the wing's wall texture | `SUPPORT3` on the new side only | the steps' flats as the wing below | A door from one side, a wall from the other. |
| Seam arches (`a_fw1`, `a_fw1_b`) | the wing's material on each side | `SUPPORT3` jambs | the wing's flats, stepped | A material changes only at a trimmed doorway between wings. |
| Secret closets | the wing's material; the door `MARBFAC4` | `SUPPORT3` round the face | the wing's flats | The carved face is the set's secret language (MAP01-03). |

## Secrets

1. **The carved face in the east works** (secret 1): the outer wall of F(7,7), 6 cells off the route beside the super shotgun's corner, a grey carved face (`MARBFAC4`) in the brick, framed in `SUPPORT3`. Reward: green armor and a backpack.
2. **The carved face in the west timber yard** (secret 2): the outer wall of J(7,7), the Joinery's far corner, 13 cells off the route behind the blue armor. Reward: the rocket launcher and a box of rockets, for the court.
3. **The carved face in the cisterns** (secret 3): the seam-side wall of W(5,0), 6 cells off the route. Reward: a soulsphere.

## Targets

| Target | Plan | Where it comes from |
|---|---|---|
| Distinct floor heights ≥ 15 [23] | 18 | Court -56; court gate step and exit room -40; outfall, spillway and mill pool -32; precinct -24; W-main -16; leat and sluice run -8; hall and W-out 0; window sills and a postern step 8; postern steps 16; the Foundry 24; the chimney and a postern step 32; the blue door's step 36; the slag step 40; the Joinery 48; the plank bridge and the anvil 64; the hearth 96; the timber stack 144; the tower 448. Every one is a step, a pool, a block or the tower. |
| Secrets ≥ 2 [4] | 3 | The three carved faces. |
| Light-effect sectors ≥ 3 [9] | 4 | The furnace (flicker), the hearth (glow), the leat (glow), the exit room (blink). |
| Deaf share (UV) ≥ 0.2 [0.42] | about 0.79 | 62 of 78: every placed monster but the two cacodemons and the four pocket imps; the court's ten are teleported in awake. |
| Most-used wall texture 0.2–0.45 [0.3] | about 0.27 | Estimated from the sketch (line length times wall height): `STONE3` about 0.27 (W-main's 256-272 walls), `WOOD1` 0.24, `BIGBRIK2` 0.23, `STONE2` 0.15, `STONE6` 0.08. Three wings of about equal weight hold the map together. |
| Rule-2 seams with a border ≥ 0.5 [0.31] | most | Materials change only at seam doorways (`SUPPORT3` jambs), locked doors (key-coloured jambs), gates (`DOORTRAK`), posterns (`SUPPORT3`), windows, the hearth (`METAL`) and the secret faces (`SUPPORT3`). Each wing is one material. |
| Off-axis share ≥ 0.11 [0.23] | 0.68 (sketch) | The three 60-degree lattices: every wall along b' or c' is off-axis; only the Foundry's and the Waterworks' walls along a' lie on the axis. |
| Axis-aligned share of rooms ≥ 128×128 ≤ 0.5 [0.39] | 0.0 (0/68, sketch) | Every space is a parallelogram, a hexagon or a chevron. |
| Lowest ammo ratio near the route (UV) ≥ 1.2 [0.65] | about 1.6 with the shotgun alone | On the route: the shotgun and 8 shells in the hall, then 244 more shells and 110 bullets in the pickups listed in **Route** (boxes in every district and pocket, the last two in the precinct before the court), plus the pistol's 50: about 252 shells and 160 bullets, roughly 19,000 damage against about 11,400 HP. The build's curve counts every monster engaged in a connected maze, as MAP03 found; if it comes out under 1.2, add 4-shell pickups on the route, not in false paths. |
| Health | about 20 per 1,000 HP on the route [40], about 32 with the payoffs | Medikits at the hall, the furnace, the saw pit, the yellow pocket, the mill wheel, F(2,2) and W(2,1); stimpacks in the blue pocket, the loft and the culvert; blue armor (e), green armor (s1), the soulsphere (s3). Tighter than MAP03 (26 with everything), on purpose. |
| Excursion share [0.21] | about 0.25-0.35 | The four long false paths (see **Excursions**). |

**As built** (`python3 -m levels daedalus_works`, no `ERROR` lines and no warnings; the one rule-1 slip is the hall door's threshold, `FLOOR4_8` on the hall's side and `GRNROCK` on W-out's): distinct floor heights 22 (met); secrets 3; light-effect sectors 8 (the plan's four, plus the hearth's and the plinths' glow, the furnace mouth's glow and the leat's); deaf share (UV) 0.76; most-used wall texture 0.25; rule-2 seams with a border 0.97 (none listed); off-axis share 0.61; axis-aligned share of rooms 0.03 (the closet and its two slots outside the map, and one platform); lowest ammo ratio near the route 2.17 on the detour curve (leg 3, the red key), 2.83 taking everything; health the route affords 28.8 per 1,000 HP (40 with everything); easy keeps 30 of 78 monsters (0.38). No static warning: no leg short, no start under fire (nearest monster 470), long-range hitscan 20/s at its peak (the exit leg), and the two key traps (the pockets' imps, 230 and 120 HP) release far less than the ammo carried.

- **Excursion share 0.17, not 0.25-0.35 (missed, on purpose).** The build lists two excursions: the east works (9%, 1,435 deep, the super shotgun, secret 1) and the west timber yard (4%, 1,857 deep, the blue armor and the rocket launcher). The far leat and the cisterns are the planned length (11 and 15 cells), but the measure leaves out floor in sectors the route crosses, and both are mostly in sectors the route walks through (`wo02`, `wm04`) or under 2% once they're left out. The maze is the map; the false paths are as long as planned.
- **The court's ten aren't on the curve's last leg.** They wait outside the map (see **As built**) and the reach model engages them earlier on the route (their 3,140 HP are in leg 3's 5,890). The curve's totals still count all 78.

## Build risks

- **Generate the maze, don't copy it.** The module should hold the three grids from **The graph** and trace them on the lattices: a' = (72,0), b' = (-36,62), c' = (-36,-62), cells at tiles (3i+1..3i+2, 3j+1..3j+2), walls on multiples of 3, the court the tiles under 6 in each wing, and the hall the tiles 28-33 beyond the east corner. Every vertex is whole. The sketch's outlines are the reference, tile by tile. Two cells' sectors that meet at a seam share the seam's lattice points, so the build must put both wings' points on the same ray (O + n·a', O + n·b', O + n·c').
- **Pinch vertices.** A sector made of several cells must not touch itself at a wall post. The sketch's partition avoids it (each sector's cells are a tree, and a passage tile between two sectors goes to one of them). Check again if the build re-partitions.
- **Doors on angled walls.** The blue and red doors (F\|J seam, 120 degrees), the yellow door and the postern to the Joinery (J\|W, 240 degrees), the hall door, the court gate and every gate across a b' or c' wall sit on lines 143.2 long, which no door picture fills. The doors on a' walls (the F\|W seam, the postern to the Foundry, the posterns at F(8,0)) are 144 long. Hand-build them in the wall's own frame, as MAP03 built its 45-degree exit: a 128 door, the rest as jambs.
- **Texture alignment.** Every slanted wall is made of segments 71.6 long. Keep x-offsets continuous along each outline (rule 3), and let `WOOD1` (256 wide) and `STONE3` (128) run on without restarting at each tile.
- **The key events.** Each key is the end of its cell. A W1 line across the key cell, just short of the key, fires two specials (one line holds one action, so use two lines a few units apart): door close (the x-gate, open until then) and door open stay (the g-gates, one tag for the pair). The red key's second g-gate, J(2,1)\|J(2,0), shares the red tag. Check that a monster in the x-gate's passage can't hold it open for good. A blocked closing door stops and waits; then the player isn't trapped, because the g-gates are open.
- **Posterns from one side.** `D1` (open, stay) on the new side's line only; the old side's line is plain wall texture with `ML_SECRET`. Check that a monster can't open a postern from the old side (monsters can't use D1 lines in vanilla).
- **The court's lock-in.** MAP03's lesson: a `DR` door with a W1 close on it doesn't lock in vanilla. Make the court gate `D1_DOOR_FAST` from the precinct side with no action on the court side, and close it from the step lines with `W1_DOOR_CLOSE_30`, as `bull_court` does. Teleport the court's ten from closets outside the hexagon (lines `ML_DONTDRAW`), released by the same step lines. Check that each lands in front of its face and none on another.
- **The exit room** is 144 across inside a tower 288 across: check that the exit door (on a 144-long face) and the switch fit, and that a player standing in the room can press the switch.
- **Narrow corners.** The rhombic cells have 60-degree corners. A passage turning 120 degrees inside a cell leaves a 60-degree nook a player can snag in. Check that a player running the solution doesn't catch on the acute corners (doom-fps snags). If they do, chamfer the cells' acute corners by one unit-vector step.
- **Light**: MAP01 and MAP02 both had to raise the doc's lights by 32. W-main (128, sky) should be the darkest district without its walls vanishing. Raise it to 144 if the walls do, never by giving it junction lights.
- **The explorer can measure this maze**, as in MAP03 (its sight stops at one-sided walls). Note its times per region against **Expected getting lost**. It will count the posterns as unexplored doors and take them, so stalls that go through a postern are the bot's. The user's play is still the test.

## As built

What `levels/daedalus_works.py` does differently from the plan above, and why; then what was wrong in the engine, what the engine said about the maze's claims, and the playtest.

- **The maze is generated from the doc's graphs**, as **Build risks** asks: the module holds the three grids and the cells-to-sectors table verbatim, parses them, and traces each sector's tiles on its wing's lattice (A = (72,0), B = (-36,62), C = (-36,-62); cells at tiles 3i+1..3i+2, walls on multiples of 3, the court the tiles under 6). Every lattice point is whole and the wings share the seams' points. On import it asserts the graph against the doc: 180 nodes, 195 edges, 16 loops; 31 three-way, 5 four-way, 2 five-way and 1 six-way junctions; 21 terminations; 76 nodes reachable at the start; the solution 29 + 25 + 21 + 15 = 90 moves with each room one node (the doc's 90); and, opening each postern as soon as its new side is reached, that no key is reachable before the door of the key before it, and the court not before the red door. Compared tile by tile with the planned sketch, 34 of 1,230 open tiles changed sector and none opened or closed: a passage between two sectors goes to the one with more cells, and rooms and feature cells take none (the sketch had given the anvil hall, the mill wheel and the sluice house some of theirs), plus the two below.
- **The Joinery's ring is 72 below the saw-pit nook it gates into** (-24 against 48), which no gate can join. The half of J(2,1) by the gate is a step at 0 (`jr_step`, the precinct's material) and the gate's floor is 24: -24, 0, 24, 48.
- **Arch FW-1's steps were the wrong way round** in the sketch (W-out 0, the Foundry's tile 8, W-out's tile 16, the Foundry 24). W-out's tile is 8 and the Foundry's 16. Both are lit 176 under a 152 lintel, `SUPPORT3` either side.
- **Every doorway through a seam or an outer wall is built in the wall's own frame, as a chevron**: the two tiles either side of a seam are sheared opposite ways, so a straight 128-wide doorway fits only 26 units either side of the seam. The door (16 thick) bends on the seam, and each recess is as wide as the door and sheared like its wing's tiles, so the door's tracks run on into the recess walls (no stub of wall in the door's plane). Each frame is nudged along the wall in eighths of a unit until each door face rounds to 128. A doorway's mouth puts two points into its room's wall, within half a unit of the lattice line.
- **`BIGDOOR6` is 112 tall**, so every locked door, the hall door and the court gate has recesses 112 high on both sides. The locked doors are `DR` key doors between `DOORBLU2`/`DOORYEL2`/`DOORRED2` recess walls, lit 176: blue 36 between a recess at 36 (the Foundry, 24) and one at 48 (the Joinery); yellow 0 between 24 (the Joinery) and -16 (W-main); red 0 between 24 (the nook) and -24 (the precinct).
- **The posterns**: from the new side `BIGDOOR5` in a `SUPPORT3` recess 128 high, `D1`; from the old side the door's face is flush with the old wing's wall, in its texture (`ML_DONTPEGTOP`, `ML_DONTPEGBOTTOM`, so it lines up with the wall either side), `ML_SECRET`, and no action on that side. Door floors 32 (p_jf, p_wj), 16 (p_wf, p_fh); every step 24 or less.
- **The court gate** is a lintel 8 deep carrying the horned face (`MARBFAC3`, 128 by 128) over the door, a recess, `BIGDOOR6`, a recess, then a step at -40 notched into the court (`gstep`), as MAP03's. `D1_DOOR_FAST` from the precinct; down off the recess onto the step the closets' platforms drop (`W1_FLOOR_LOWEST`); off the step on any side the gate shuts for 30 s (`W1_DOOR_CLOSE_30`). The step's lines block monsters, so the court's ten can't stand under the shutting gate (a fight seed showed one doing that); see below for what still holds it open.
- **The tower is void**, a hole in the court with one-sided `MARBGRAY` walls to the sky, not a sector 448 high: a sector's niches and exit lintel would have shown their walls running up past its top. The court's sky is at 448, the tower's height, for the same reason (the walls above the niches stop where the tower does). Each face's feature is a niche: the furnace mouth (30) `FIREWALL` 128 by 112 in a recess 16 deep, glowing; the horned face (90) `MARBFAC3` from 0 to 128; the lancet (210) `LITE5`, 16 wide, from 8 to 136, light 255; the waterfall (270) `SFALL1` over a basin of `FWATER1` at -64; the gargoyle (330) `GSTGARG` from 0 to 128; each niche framed in `SUPPORT3`.
- **The exit room is not a hexagon 144 across**: a 128-wide door can't open into a 72-long face. It is built in the 150-degree face's frame as MAP03's was: a lintel with `EXITSIGN` over the door, a recess, `BIGDOOR7`, a recess, then a room 160 by 128 (-40/104, light 192 blinking) with the switch (`SW1MARB`) in a niche under a second `EXITSIGN`. `-40/64` is too low for a 128-tall door. Icarus's wings aren't built: DOOM II has no such decoration.
- **The court's ambush comes from outside the map**, not from closets round the hexagon. The court's wall is one tile (62) thick with the precinct beyond it, too thin for a mancubus (96 across), and nothing else touches the court. The ten wait south of the Waterworks, each on a platform 32 high it can't step off, in one closet joined by two slots 8 high to the tops of the sky walls of W(7,7) (W-out) and W(2,7) (W-main), so the first shots heard in either district wake them (lines `ML_DONTDRAW`; never seen; each slot's line blocks sound, so the closet doesn't carry one district's shots into the other). The court's step lowers the platforms and each walks off over monster-only teleport lines (`WR_MONSTER_TELEPORT`) to its own pad 96 out from its face: the arch-vile at the waterfall, the mancubus at the lancet, a knight and an imp at the furnace mouth and at the exit face, a revenant and an imp at the horned face and at the gargoyle. A player who reached the court without firing a shot in W-out or W-main would find them still asleep in the closet; no route allows that in practice.
- **The windows**: sill 8 and lintel 72 in the precinct (32 above its floor, 64 above the court), `STONE6` reveals, `MIDBARS3` on the court side (the cacodemons could otherwise fly through: the opening is 64 high). The nook's window (150) is in the Joinery at 48, so its sill is 80 and lintel 144, framed in `SUPPORT3`. The hall's barred window looks into W(8,0), not W(8,1): the hall door takes all of W(8,1)'s outer wall.
- **The gates** are `METAL2` panels across a passage's two tiles with `DOORTRAK` sides; the x-gates stand open with a 16-unit iron lip under the lintel. Where a gate's face would meet its wing's wall in one plane, an 8-unit stub of the wall is `DOORTRAK` (9 places). Each key is on a lit plinth at its cell's dead end, with two walk-over lines across the cell before it: the first opens its g-gates (`W1_DOOR_OPEN`), the second shuts its x-gate (`W1_DOOR_CLOSE`), so a player can't shut the x-gate before the pocket opens.
- **Lights are higher than planned**, as MAP01 and MAP02 found: in the screenshots the mill wheel was black at 128 and the blue pocket nearly so. The Foundry is 144, the Joinery 160, W-main 144 (still the darkest district with the Foundry, no junction lights), the culvert 112, the furnace, the chimney and the loft 176.
- **W-out has three lamp pools, not four**: its fourth junction is the sluice house, a room with its own landmark (the run).
- **Smaller changes**: the secret closets are 64-wide `MARBFAC4` doors on hoods 8 deep with `SUPPORT3` either side; secret 3's closet is in the seam's two tiles. Each pickup and monster is in the doc's cell; easy keeps 30 of 78.

### What in the plan was wrong in the engine (or in the plan)

- The Joinery's ring at -24 can't be joined to the nook at 48 by one gate (see above).
- Doors on the seams: two tiles sheared opposite ways leave a straight 128 doorway 26 units either side of the seam, so every one is a chevron.
- `BIGDOOR6` is 112 tall (as MAP03 found); a 128-wide door can't open into the planned 144 exit hexagon's 72-long face; the court gate's step had to be notched into the court.
- A sector tower shows its niches' walls standing above its top unless the sky is at its height; the court's sky is 448.
- Closets for the court's ten can't stand round the court; they hear from W-out and W-main, not from the court.
- A vanilla door that meets a thing while shutting goes back up and stays open, so the court's lock-in fails if anything (the player included) stands in the gateway as it shuts: on fight seed 2 the bot stood in it, and the gate stayed open (84 high) after the step. Monsters are kept off the step; the player can't be.

### The maze's claims in the engine

Each was run in ViZDoom with the runner's strict Doom compatibility (throwaway harnesses, not committed).

- **No way between cells the graph doesn't join, gates, doors and posterns included.** From every cell but the keys', 16 headings, run and straferun both ways, 45 tics each (9,264 runs); and from the three key cells (144 runs). Every tic's position was put on its wing's lattice; a step into a cell the graph (with each gate and door as the engine had it then) doesn't join, or a position in a wall, a post or the void, counts. 0 violations.
- **The posterns open only from their new side.** From each old side, walking into the flush face and pressing use 20 times: none moved. From each new side one press opened it (124) and it was still open 10 s later. The locked doors don't open without their keys.
- **The gates move as planned and can't trap anyone.** The wiring run checks each key: the x-gate shuts to its floor, both g-gates open (148-268), the red key's far gate in the nook opens. A thing in a shutting x-gate's passage holds it: a zombieman overlapping the blue x-gate held it at 56 until it died, then it shut; the player standing in each x-gate held it at 56, walked back out, and the gate shut behind with the pocket's gates open. In the wiring run the court gate was shut 2 s after the step and open again 30 s later.
- **The keys can't be reached early**: the graph asserts it with every postern opened as soon as reachable, and the sweep found no way through any shut gate, door or postern.
- **The court's ten land in front of their faces.** After shots in W-out and the court's step, each left its platform and was in the court 0.3-1.0 s after the step, standing on its own pad (0 units off), in front of its own face.
- **Monsters travel the passages.** Seen, then left behind round corners: the anvil hall's demon came through F(4,3), (3,3), (2,3), (1,3) to the player (5.1 s); the saw pit's demon through J(3,2), (3,3), (2,3) (6.1 s); the mill wheel's revenant out through W(3,4), (4,4) (3.8 s); the precinct knight from F(2,2) through (1,2), (0,2) (7.3 s); the spillway knight through W(5,7), (4,7), (4,6), (3,6) (13.3 s). No monster stood anywhere but in a cell the graph joins to the last. (The timber yard's knight, behind its spectres, didn't come in 20 s.)
- **Sound zones** (`wake.py`, a shot from each of the doc's five places): the sluice house moved its two imps; the anvil hall its demon, two imps and the arch's zombieman; the saw pit its demon, an imp, the glue kitchen's two imps and a shotgunner; the mill wheel W-main's two cacodemons, two imps and the revenant; W(2,1) nothing. The sluice house and the mill wheel also woke the court's ten on their platforms, as planned. A first run showed the closet carrying the anvil hall's shot from W-out on into W-main (the cacodemons moved): each slot's line now blocks sound, so either district's shots reach the closet and neither's crosses it.
- **The windows show the tower and can't be passed.** Each window's screenshot shows its face of the tower over the sill (the nook's shows the exit door and `EXITSIGN`). Seven runs straight and slanting at each window from its cell stopped at the sill (closest 441-463 from the centre, the windows' middles at 413-424); seven from the court side each never left the court except into the court gate's own recess.

### Playtest

- **Wiring**: 54 checks, 0 fails (`levels/playtests/daedalus_works.playtest`): every gate, door, postern (from its new side, through to the old), key, secret, the platforms and the court gate, and the exit. The runner's sector lookup counts a free line inside a sector once, so the yellow x-gate's check is taken off the walk-over lines' height.
- **Fights** (UV, seeds 1-3, the final map): kills 77, 86 and 77 of 78 (the arch-vile raises some; seed 2 killed its raised ones again); deaths 8, 6 and 7; ammo left 48, 0 and 70 shells and 91-188 bullets. No `starved` death. The calls:
  - *The court*: 2, 3 and 5 deaths (combat, stuck, one unseen; a loop on seed 3). **Bot**, at the doc's peak: 3,140 HP lands at once round the tower with the gate shut, and the bot neither retreats nor uses the tower as cover. On seed 2 the arch-vile kept raising the court's dead and the bot spent 104 shells there in 101 s, leaving the court with none (bullets to spare); a person who kills the arch-vile first won't. On an earlier build's seed 2 the bot stood in the gateway as the gate shut and it stayed open; on seed 3 here it was 8 short of shut 2 s after the step.
  - *The saw pit and the landing, the west timber yard, the loft*: one death each on some seeds (one stuck at the saw pit's nook, one unseen behind the loft). **Bot.**
  - *W-main*: two deaths at the yellow door's landing and one at the outfall on seed 1, one in the cisterns on seed 2; none from the culvert to the mill wheel. On the build before the slots blocked sound, W-main's cacodemons were already awake from W-out's shots, and that stretch killed the bot 2-3 times on every seed. **Bot.**
  - Skipped steps: walks stuck at the 60-degree corners while fighting (W(7,3)-(7,4), F(7,3) in the east works, the court by the tower) and the court's loop. The wiring run walked the whole solution with no stuck step, so the acute corners are not chamfered; whether a person snags on them is for dsda-doom.
- **Explore** (seeds 1-3, the final map; its sight stops at one-sided walls): exits at 3:48, 6:36 and 3:40, walking 1.9x, 3.8x and 1.9x the critical path (20,186), seeing 88%, 98% and 85% of the map. Keys: blue 1:12, 0:53, 1:00; yellow 2:15, 1:56, 2:01; red 3:10, 3:37, 2:44. Against **Expected getting lost**:
  - *W-out and the Foundry*: the stretch to the blue key took 0:53-1:12, mostly in the route's own sectors (`fo02`, `fo03`, `fo01`; seed 1 18% in the far leat, `wo02`). The east works didn't hold the explorer before the key on any seed (expected 1-3 min, the first L press).
  - *The Joinery*: 0:54-0:56 from the blue door to the yellow key; the west timber yard (`jo11`) is its biggest sector on every seed (19-22%): the second place to be lost, as planned, but short.
  - *W-main*: 0:36-1:31 to the red key; the cisterns (`wm06`) its biggest sector on every seed (20-32%). Seed 2 also went through the postern into the anvil hall, out to the hall and back in (the bot takes posterns, as the doc predicted).
  - *The precinct and the court*: 0:26-0:31.
  - *After the red door (seed 2)*: 2:39 back through the Joinery and the blue door into the Foundry's pocket and the east works, out by the postern home: **bot** (it goes to unexplored doors).
  - Recurring stalls are where the doc planned them (the timber yard, the cisterns), shorter than predicted, as MAP03's were; the east works lure didn't catch it. The explorer runs without fights or automap reading, so the 10-15 minutes are the user's to measure: **their blind play** (`uv run --with vizdoom scripts/tools/playtest.py daedalus_works --play --buddha`, then `compare.py`), not yet run.

## Blind play

The user's first play (UV, buddha, 2026-12-02): exited at 5:35, walked 4.1x the critical path, saw 83% of the map, never pressed L. Keys at 1:48, 3:34 and 4:41; each keyed door 44, 13 and 11 s after its key. Health hit 1 once, at 5:06 in the court, 3 s after its gate shut. The longest stretches were the Foundry before the blue key (1:48), the Joinery before the yellow (1:01) and W-main before the red (0:53). The explore seeds stalled in the same four places (`compare.py`: stall recall 4/5, precision 4/4); the user's one stretch they missed was the Foundry's east works after the blue key (0:44). Against the predicted 10-15 minutes and the doc's own bar ("under 7 minutes with no L press means it's still too readable"): too readable. Verdict: better than MAP03, briefly unsure but never lost, fun and chore mixed. Worked: the keyed wings (locked doors seen, keys finding their way back), the gates moving when a key was taken, the angled wings feeling different. Didn't: the keys were too easy to find, the court fight too hard, and it looked off in places. The `doom-maze` skill took from this play: hide each key behind several junctions that look alike, make the trip from key to door a real walk rather than a pocket that lets out beside the door, release a maze finale in waves or give it cover, and halve the expected-lost estimate.
