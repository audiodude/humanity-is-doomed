---
name: doom-maze
description: Design a maze section of a DOOM II map in this repo. Use when a pitch, design doc or request calls for a maze, labyrinth, crate or hedge maze, or a stretch the player is meant to get lost in.
---

A DOOM maze is a **puzzle solved on the automap, under fire**. The automap draws every wall the player has seen, so being lost in first person is half the puzzle and reading the automap is the other half, and the monsters keep the visit short. Doomworld's complaints about mazes come down to one: aimless wandering. "Mazes do not result in backtracking but in aimlessly running around to find the next clue" (Graf Zahl). The praise goes to mazes that reward paying attention and feel like a real place. Adrian Fisher, who has designed hundreds of hedge mazes, describes the job as working out "how to lose, just before my opponent, the maze user, has had enough". That is the target: the player gets out just before they've had enough.

This skill runs inside `doom-design`. It writes the maze's part of the design doc (`levels/designs/<module>.md`): a **Maze** section, plus the maze's spaces in the Route, sketch and materials table. `doom-build` and `doom-test` then run as usual; step 6 says what to look for in the playtest.

**A maze is part of a map, not the whole map.** The four LABRYNTH maps below were each a maze and little else, and none was more than "mixed" fun for the user, even as each fixed the last one's faults. Design the maze as a section of a larger map: one part of the route, or an excursion off it, with open spaces, set pieces and fights around it to give it contrast and break it up. The rules below come from those four maze-only maps; they apply the same to a maze section.

**Rules readable, layout hidden.** Four mazes built with this skill have been played blind. LABRYNTH MAP01 (`cistern_rings`) was causeway rings over water, seen whole from a gallery: 3:08 to exit, walls that didn't read as walls, "very unique" but strange. MAP02 (`archive_stacks`) was two halls of bookcases 72 high under a 384 ceiling, the landmark showing over them: 1:38 to exit, never lost, "boring". MAP03 (`bull_court`) was a wall maze of 188 cells, walls to the sky, nothing seen from above: 5:48 to exit, read as a maze, and fun, but still never lost, and the corridors felt samey. MAP04 (`daedalus_works`) was three keyed wings of a gate maze: 5:35 to exit, better than MAP03, briefly unsure but never lost; the keys were too easy to find and the final fight too hard. A maze needs both halves. The *rules* are plain on sight: a wall is a wall, a passage is a passage. The *layout* stays hidden until it is walked: high walls, no overlook onto it, and enough of it to get lost in. Everything below serves one half or the other; when they pull apart (a landmark over the walls, an overlook, a small first maze), hiding the layout wins. MAP03 showed that hiding the layout is what makes it a maze; getting the player lost needs more (step 2's districts, structure and keyed wings).

## Vocabulary

These are Walter Pullen's terms from Think Labyrinth. The doc uses them.

| term | means | in a DOOM map |
|---|---|---|
| perfect | exactly one path between any two points, with no loops | following one wall always works, and a wrong turn always ends in a dead end, so the player soon learns it was wrong |
| braid | no dead ends, only loops | the player can't tell they're on a wrong path, and fights can circle. Harder than a perfect maze of the same size |
| partial braid | some loops, some dead ends | the usual choice: loops give fights room, dead ends hold payoffs |
| unicursal | a single passage with no junctions (a "labyrinth") | not a puzzle, just a long walk. Use it for pace and dread, e.g. a coil toward a centre you can see (`community__nos4dead__NOS4DEAD_E1M4`) |
| junction | where three or more passages meet | where the player makes a choice, and where a landmark or floor mark goes |
| dead end | a passage closed at one end | the player walks back the way they came in |
| river | long passages with few dead ends ("high river"), as opposed to many short stubs | high river reads as corridors; low river reads as a room full of stubs |
| deviation | how far a false path runs before it ends | players get lost in long false paths. Short "pipe-cleaner" stubs barely slow anyone |
| solution path | the way from the entrance to the goal | its length is the least time anyone spends in the maze |
| checkpoint | something that has to be reached before the exit | a key or a switch. Checkpoints that must be visited in order turn one set of passages into several mazes |
| enticement | a sight that pulls the player toward it | an item or a lit alcove seen down a passage that isn't the way on |
| one-way passage | a passage you can only take one way | a drop off a ledge, a one-way door, a teleporter. Walkway and hazard mazes are full of them: count each as a passage in its one direction, and check that none of them skips a stretch of the solution |

For a perfect maze, terminations = branches + 2, where a three-way junction is one branch and a crossroads is two. Terminations are the dead ends plus every opening in the maze's edge: the entrance, the goal, and each door out to an excursion or the map around it. Each loop takes two away from the terminations. Use this to check the counts in the graph (step 3). Count any open room (a bay, a plaza, a court between two halls) as one node, with a passage out of it for each opening; count the cells you cross inside it toward the solution's length. A branch that rejoins the solution is a loop, not a false path.

## Difficulty levers

Pullen's "Maze Psychology" lists what makes a maze harder. Each lever has a DOOM equivalent, and the doc picks a setting for each one:

- **Footprint**: a squarish maze is harder than a thin one of the same area, because there's more room to get lost in.
- **Solutions**: one solution, or loops that sit off the solution path, make it harder. Loops on the solution path make it easier.
- **Angles**: odd angles and curves throw off the player's sense of direction; a square grid keeps it. E2M6's notched halls with 45-degree cuts blur together (`doom__E2M6` room_100, room_113, room_137).
- **Wall-following**: a lost player follows one wall. Putting the goal in the middle, with a loop passage running round it, defeats that. That loop puts two ways onto the goal's ring, so it does make the solution easier; make the loop's two sides about the same length, so neither looks like the shortcut.
- **Spirals and roundabout passages**: you can't tell where a passage leads until you have walked it.
- **Unintuitive choices**: people choose the passage that points toward the goal, avoid hairpin turns, and favour turning right. A solution path that leads away from the goal, doubles back, or keeps left is harder.
- **Repetition**: parts that look alike but differ slightly turn the player's memory against them. Landmarks do the opposite.
- **Deviation**: long false paths make a maze hard, and short stubs make it easy.

## What players say

From the three Doomworld threads in Sources.

Hated, most-mentioned first:

- **Not on the automap.** "The worst kind of a maze is the one that you can't see on an automap" was the thread's most-liked post (20 likes). The teleporter mazes in E3M5 and E3M7 get the same complaint: "you can't just look at the automap and see where you've been and where you can go".
- **Darkness, a hidden automap, damaging floor and kill pits all together** (Hell Revealed MAP29's secret maze).
- **Hunting switches in dead ends**: switches whose effect happens out of sight, unmarked walls you have to press, "being unsure if you're even intended to be stuck".
- **Monotony**: "no height variation textured entirely in STARTAN3 with nothing but imps"; "right-angled narrow corridors with no strafing room, all the same wall and floor texture".
- **Crossing the maze more than once**: "if a map combines mazes with backtracking, the result will inevitably be a turd".
- **Size**: whole-map mazes ("they made the whole level a maze", about E3M2), and anything bigger than Plutonia's Hunted.

Liked:

- **Dread.** Hunted's arch-viles, and its walk-over door triggers that sound like something opening doors to hunt you. E2M6 has "a real oppressive feeling". In E1M5 "you're quite powerful by this point ... but this final section completely strips your advantage. The darkness also means you can't lean on the rocket launcher."
- **A sense of place.** E1M2's computer maze "makes sense for a big pile of computer flotsam to be off to the side of a facility", and it sits off the main route.
- **Each one different.** Every IWAD maze "showcases a capability of the engine or a visual style that was not seen before, and is never used in the same way again".
- **Observation over brute force.** A good maze "should require the player to be observant more than anything", and pressing a switch gives an audio or visual cue.
- **Return trips that change.** "Hitting a switch at that dead end can adjust all sorts of walls ... in effect you've got two paths contained in the space of one."

## 1. Read

- `doom-design` step 1, if it hasn't been done for this map.
- The atlas mazes: `python3 scripts/metrics/atlas.py find maze -n 100` and `find --plan maze`. Read the images (`research/atlas/maps/<key>.png`) of at least four of them. Take two official ones (`doom__E1M2`, `doom__E2M2`, `doom__E2M6`, `doom__E1M6`) and two community ones: one of the kind you expect to choose, and one of another kind from the table in step 2.

Done when you can say, for each maze you looked at, its kind, how a player knows where they are inside it, and what sits at its dead ends. Write that down in the doc's Exemplars.

## 2. Choose the job, kind and scale

**Job.** Pick one:
- dread (Hunted, E2M6, E1M5);
- the puzzle the map is about (`community__zone300__ZONE300_MAP31`);
- a different way to fight, cell by cell with monsters on every side (`community__squadron__SQUADRON_MAP18`);
- a place that belongs off the route (E1M2's computer stacks);
- contrast, where the tight maze makes the next space feel huge ("leaving it makes the bowl feel even larger", `community__bd__BD_MAP10`).

**Kind.** Pick the one that does the job:

| kind | built as | gives | look at |
|---|---|---|---|
| wall maze | corridors with void beyond their walls | no sightlines; the automap fills in as you go | `doom__E1M2` (one 77-vertex sector folded into an E, 128-192 wide), `doom__E2M6` |
| block maze | one floor sector punched with solid holes: crates, hedges, rock | many loops, cheap to build, read by its walls. Blocks to the ceiling or near it hide the layout; low blocks turn it into a see-over maze | `doom__E2M2` (crate stacks on a 64-128 grid, aisles 128-256, under a 128 ceiling), `community__hellbnd__HELLBND_MAP19`, `community__zone300__ZONE300_MAP31` |
| see-over maze | blocks or fences taller than a step (24) and lower than eye height (41), or blocks a little above eye height under a tall ceiling, whose tops outline the plan | the goal and the whole tangle are in view but out of reach, so it is solved by reading, not by walking; monsters see the player too. In `archive_stacks`, 72-high cases under a 384 ceiling played this way | `community__nhell_d2__NHELL_D2_MAP01` (a lattice of see-through fences) |
| walkway maze | dry walkways over a pit or liquid, with the gaps as walls | seen whole from on top; a wrong step costs health or a fall. A gap is a wall only if it can't be jumped, and the floor under the walkways is a second maze (step 3) | `community__whitemar__WHITEMAR_MAP06`, `doom__E1M6` (cross-shaped walkways in nukage tanks) |
| hazard maze | the floor is the maze: dry ground between damaging channels, or channels to wade | every wrong turn costs health; radsuits set the budget. Narrow channels get jumped, the same as a walkway maze's gaps | `community__pe1_phob__PE1_PHOB_E2M9` (lava ribbons), `community__ttp-rp__TTPBONUS_MAP01`, `doom2__MAP29` |
| cell maze | rooms opening onto rooms, two to four doors each | fights cell by cell, attacked from any side | `community__btsx_e1__BTSX_E1A_MAP31`, `community__squadron__SQUADRON_MAP18` |
| gate maze | doors, lowering walls and rising floors change which passages are open | the player learns it twice, and a return trip is a new route. Walls that move break "walls look like walls" unless the moving ones look different: give every gate one material the fixed walls never use, so the player learns "that kind of wall opens" | `community__hellbnd__HELLBND_MAP23` (walls that are doors) |
| teleporter maze | pads whose destinations the automap doesn't show | a test of memory rather than navigation; the least-liked IWAD mazes (E3M5, E3M7) | use only with a visible tell, like E3M5's one blinking pad |

Kinds combine: a gate maze is usually built as a wall or block maze with some walls that move. Name the kind by what the player has to solve (here, which gates are open), and the construction second. For the set rule, two maps share a kind when the player solves them the same way.

Kinds that suit each job: dread wants a closed kind (wall, cell, gate), because what the player can't see does the work. A puzzle wants rules the player can read and a layout they can't: a wall, block (walls to the ceiling) or gate maze. Walkway and see-over mazes show their layout, so they suit a short puzzle seen whole, not a maze to get lost in. A different fight wants cell or block. A place off the route can be any kind that fits the place. Contrast wants a wall maze, the tightest kind.

**Scale.** As a section of a larger map, the maze can be small. "In other doom levels, when there was a maze, it was usually a small section." The atlas puts E1M2's maze at about 2400x1000 and E2M6's at about 1700x1800. Players warn against anything bigger than Plutonia's Hunted (MAP11, not in the atlas), a whole-map maze; take that as a ceiling on how long a maze runs, not a cap on cells. A maze off the critical path, as in E1M2, lets players who hate mazes skip it. One on the critical path has to meet every rule below with room to spare.

When the maze is the main obstacle on the route, it has to be big enough to get lost in. The tested mazes had solutions of 21, 26, 61 and 90 cells; the user was never lost in any of them. Aim for a solution of 40 cells or more, with false paths of 6 cells or more. Measure it in cells, not map units: a big map with wide cells is still a small maze. Keep the rest of the map around it: size here is in cells, not in how much of the map the maze fills.

Size alone didn't do it. MAP03's 61-cell solution ran through three districts in a line, each entered once and left once, so it likely played as three mazes of about 20 cells, each with a known way in and a known goal (the next district). To get the player lost, join the districts in more than one place, so a passage can lead back into a district already walked, and let the loops cross district lines. A player who can't tell whether the next arch leads on or back has to think about where they are.

**Keyed wings** are one way to join districts more than once. Each wing holds the key to a door into another wing (count a door in a seam as belonging to the wing it opens into), so the route crosses between them several times, and the player has to remember where they saw each locked door. The danger is the most-hated thing in DOOM mazes: walking the same maze twice ("if a map combines mazes with backtracking, the result will inevitably be a turd", Graf Zahl). So every keyed door opens a way the player hasn't walked:

- **Show the door before the key.** The player passes each locked door, sees its colour, and walks on. Finding the key later sends them back toward a place they half remember. That trip is where they get lost on purpose, so keep it: through a part of the maze they haven't walked, not the way they came.
- **The door opens into new ground.** Behind it is an unwalked part of a wing, or a new way into one, never the stretch the player came in by. Put each locked door at the edge of a wing, where it joins another wing's far half, so using it is a shortcut across, not a retrace.
- **The way back to a door is new, not re-walked.** From each key to the door it opens, count the cells of the trip that the player has already walked. The door's own cell doesn't count. Keep re-walked cells under about a third of the trip. When the shortest way back would re-walk more, route it through unwalked cells (a one-way door out of the key's pocket into a part not yet seen), rather than dropping the player beside the door: a shortcut straight to the door removes the trip that gets them lost.
- **Keys in pockets, not on the main line.** A key sits at the far end of a branch off the walk (a long false path, or a pocket past a gate), so the player has to find it. The map can't be finished without it, so the branch belongs to the solution, but it should look like any other branch from the junction where it leaves. Hide it among several: in MAP04 each key took the user 1-1:50 from entering its wing, and then the door was 11-44 s away, because each key's pocket let out beside its door. Put the key behind two or three junctions that look alike, with false paths of their own, and make the trip back to the door a real walk (the line above), not a gate that opens beside it.
- **The keys' order is the solution.** The cell grid can't show order, so add a key diagram and a table beside it: which wing holds each key, which wing its door opens into, when the door is first seen and when the key is taken, and the cells re-walked between key and door. The route should cross each wing boundary at least twice, through different doorways. With three wings and three keys, that takes a fourth leg: a last stretch that crosses the seams the keys didn't (a lap round the centre, or the way to the exit).

This is not doom-design's template, a hub with one wing per key and each key opening the next wing's door off the hub. The difference is the seams: in keyed wings the wings touch each other, the doors are in the walls between wings, and the hub, if any, is somewhere the route passes, not the junction every trip returns to.

LABRYNTH.WAD was a set where every map is a maze. It's a test set for this skill, not a model: a maze-themed set plays better as maps that each have a maze section, of a different kind on each map, among their other spaces.

**Structure.** Partial braid is the default: loops on or near the solution path give fights room to circle, and each dead end has a payoff. Choose perfect for a small maze where wall-following is the lost player's way out. Choose braid only when the maze is short and the job is a chase.

Done when the doc names the job, kind, scale, structure, and whether the maze is on the critical path, each with its reason.

## 3. Draw the graph

Before any polygons, draw the maze as a cell grid in a ```` ```text ```` block in the doc. A cell is one passage width plus its share of the wall or gap beside it, so cells sit 128-224 apart, centre to centre. A curved or polar maze is drawn unrolled, with its rows labelled. Mark the entrances, the goal, checkpoints, landmarks, and each dead end with a letter for its payoff. Count the junctions, dead ends and loops, the solution length in cells and map units, and the longest deviation. Check the counts with the formula under Vocabulary. Under the graph, a table names the sketch's sector (or sectors) for each run of cells, so the graph can be checked against the sketch.

- **Every false path pays.** Measure a false path from where it leaves the solution to its farthest cell, branches included. If that is more than two cells, its farthest dead end has a payoff: an item, a secret, an overlook onto the landmark or the next space, a switch whose effect is in view, or an ambush the player can see coming. Short stubs, and the branches of a false path that already pays, may be empty. A dead end the player can see from its mouth costs no walk ("the occasional dead end could be interesting as long as the player can see the dead end beforehand", Dead Man's Trail).
- **Walls look like walls.** A player learns a maze's rules by looking, so they have to tell a wall from a way on at a glance. A wall is a solid face above eye height (41), or a drop behind a railing. A 24-unit rise, or a gap onto a slightly higher floor, stops the player but reads as a step: they try it, fail, and can't tell why. The first maze built with this skill (LABRYNTH MAP01, `cistern_rings`) had causeway rings over water, each 24 above the one outside it. In the engine no run crossed inward, but the user found the rules unclear and said the space "didn't read as a maze".
- **Gaps are walls only when they can't be jumped.** DOOM has no jump button, but a running player keeps their speed off a ledge and falls slowly at first, so they clear gaps. In `cistern_rings`, straferuns crossed a 96-wide moat onto a landing at the same height in 43 of 168 engine runs. Raised 24, the landing stopped every run. Moving outward and down, runs cleared two or three 96-wide bands at once. A pier or block too high to step onto (more than 24 above) is a wall at any width. Make the walls of a walkway or hazard maze solid blocks, and have `doom-test` try running across each kind of gap.
- **Check the corners of walkways.** In a walkway or hazard maze, where a passage runs beside a wall block and ends at the block's corner, a player can slide along the block's face and round the corner onto floor that isn't meant to join. That works even at walking speed. In `cistern_rings`, a spoke beside a pier let the player round the pier onto the goal ring, which cut the 21-cell solution to about 4. The build fixed it by running the piers on across the water band and moving the spokes about 26 units off them. No run got round after that. Keep passage mouths off block corners, and have `doom-test` try sliding round every such corner. In a block or wall maze, rounding a block's corner just reaches the next aisle, which is meant. The risk there is two blocks that touch only at a point: draw each run of blocks as one outline.
- **Block tops are a walkway.** Blocks lower than the room's ceiling (which any maze with a landmark over its walls needs) have tops the player can walk along if they reach one. A player steps up 24 at most, and running adds speed, not height. So any floor the player can reach that sits 24 or less below a block's top, or above it, and that a running player could cross to it from, is a way onto the whole maze. Keep every reachable floor near the maze (an overlook, a stair, a sill) more than 24 below the block tops, or railed along its whole edge with impassable bars, and have `doom-test` try to reach a block top from each one.
- **The floor under the maze is a second maze.** A player who falls off a walkway, or wades a channel, walks the pit or liquid below. Each pit or pool needs a way out: steps, a lift, or a floor 24 or less below a walkway. That way out has to lead back to a walkway the player could already reach, or the floor below becomes a way round the maze. The simplest rule is one pit or pool per walkway segment.
- **The maze is crossed once.** Put checkpoints and the way out so the route goes through the maze one time. When a later key or door does send the player back, make the return different: a shortcut opens (a door opened from its far side, a wall that lowers), the walls move (a gate maze), or the way back runs through other cells. Keyed wings (step 2) are the planned form of this: every crossing back is through a door into new ground.
- **Escape hatch**: a way back to known ground that a lost player can find. One option is doors in the maze's edge onto the map around it ("a courtyard you cannot see across ... in a space whose edge you can always touch", `community__whitemar__WHITEMAR_MAP03`). Those doors lead back to ground already walked, never ahead: in a maze crossed in a line, a door in its far half onto the next space is a way round it. Another is a computer area map (`COMPMAP`) as an optional pickup early in the maze. Pullen's real mazes hand out maps: "people who like a challenge are free to not look at the map".
- **Enticements** (a lit item or alcove seen down a wrong passage) go where their payoff is worth the walk, at most two or three per maze. Long false paths aren't capped: they're what makes a maze hard. They each need their payoff.

Done when the graph is drawn, its counts add up, every false path more than two cells long pays at its far end, every wall in the maze is a solid face or a railed drop, no walkway passage opens at a block's corner, no reachable floor reaches a block top, every pit or pool has a way out that leads nowhere new, and the route crosses the maze once or says what changes on the way back.

## 4. Wayfinding

Kevin Lynch found that people map a city by its paths, edges, districts, nodes and landmarks. A maze takes most of these away on purpose. Keep just enough:

- **A landmark visible from inside**: one tall or bright thing seen from some cells, like `community__killadv2__KILLADV2_MAP07`'s stepped pyramid, HELLBND MAP19's walled sanctum, or the towers at the corners of Glacier Maze. A landmark over the walls needs walls lower than the ceiling, and low walls show the layout (the see-over trap above). So show it without showing the maze: through a sky light or a tall shaft above a few cells, down a long aisle that ends at it, or through a window in a wall, rather than over every wall from everywhere. The player can't look up: the view reaches about 32 degrees above eye height (41). So a wall hides what's behind it when its top is more than 0.6 × its distance above eye height: in a 128-wide aisle, a wall 64 away hides everything behind it once it is about 80 high. In `archive_stacks` the lantern tower at the joint of two halls told the user which way they faced; that part worked. A landmark at the centre of a symmetric maze tells the player how far in they are, not which way they're facing. Give it a face that differs on each side, or make the maze itself lopsided, with the landmark at one edge or at a joint between two parts. In `cistern_rings` the round obelisk and three alike rings left the user not knowing where they were on the circle, even with a different landmark on each quarter of the outer wall.
- **A home base**: one shaped room the player can find again, like ZONE300 MAP31's chamfered start hall at its centre.
- **Districts**: two or three zones, each with its own material, light and floor, like E2M6's wood maze and the STAR-walled submaze past it. Inside a district, keep the material and light the same, so the player can't tell one passage from another by its look: that sameness is what makes it a maze. Vary what happens instead, or the walk turns samey, as MAP03's corridors did: every few cells, something to remember a passage by (a widened junction, a step up or down, a small room, a fight, a broken wall). Give each district its own row in the materials table. doom-design's rule that one continuous space keeps one material still holds: in a maze you can see across (see-over, walkway), the room's enclosing wall keeps one material, and the districts differ in the maze's own faces (the blocks, walkway edges, piers), their floors, heights and light. A maze in one material can push the most-used wall texture above doom-design's 0.45. Let the maze's faces carry the district materials, so the room's wall doesn't dominate.
- **Junction marks**: lit floor bars (ZONE300 MAP31's light-shapes, "the only landmarks in the maze") or floor heights that differ between passages (`community__jpcp__JPCP_MAP11`). Rule 1 applies: a flat changes only with a height change.
- **Light as a tell**: dead ends darker, the way on a little brighter. Pullen's advice to a lost solver is "go to the light". A rule like that, applied everywhere, solves the maze for anyone who learns it, so use it only where the player should be helped: at the joins between districts, at the exit, or in an easy first part. In a block maze the aisles are all one floor sector, so lighting a dead end or the way on needs its own patch sector, with the floor height and flat of the floor around it. Darkness is fine for dread as long as the automap shows the walls and the floor doesn't hurt. A light-amp visor in or beside a dark maze undoes it (E1M5's "can be broken thanks to the light amplificator"), so decide whether you want that.
- **The automap**: the engine marks every line the player has seen on the automap, even from far away. So an overlook, a see-over maze, a window, or blocks whose tops show over each other map what's beyond for the player as soon as they look. Hide the layout from the automap the same way as from the eye: high walls, no overlook, and windows only where the space beyond them is meant to be known. Every maze wall draws: `ML_DONTDRAW` goes only on lines the player never visits (monster closets, teleport pens), and `ML_SECRET` only on secret doors. `ML_MAPPED` (256, set in `OVERRIDES`) pre-draws chosen lines, such as the maze's outer wall or its home base, as a partial map at the entrance.
- **Sound as a cue**: a required switch moves something the player can see or hear (the build's Switches list says `seen`, `heard` or `NEITHER`). Doors heard opening elsewhere in the maze build dread, as in Hunted.
- **A look before entering**: show the landmark, the maze's outer shape or a glimpse of one corner before the player goes in (a window, a doorway, a gap in its edge), never the whole layout. A player who saw the whole maze from above solves it from memory in seconds, as in `cistern_rings`.

## 5. Combat

DOOM monsters don't pathfind. `P_NewChaseDir` steps straight toward the target in one of eight directions. When a wall blocks it, the monster picks another direction for a while and then tries again. In a maze, a monster that can't see the player walks into the wall between them and stays there.

- **Fights are placed, not summoned.** Put monsters in cells and along passages, mostly deaf (`a` in `Thing.skills`), facing the way the player arrives. A horde released into a maze piles up against the nearest wall to the player and never arrives. If monsters have to reach the player, teleport them in, as Hunted's arch-viles do. A maze has no room to dodge, so the finale can't be a horde: MAP04's court released about 3,100 HP at once behind a shut gate, with an arch-vile, and the user found it too hard. Release a finale in waves, or give the arena cover and a way to back off.
- **Width is a filter.** As a rule of thumb, a monster gets through a passage at least twice its radius (`ACTORS` in `levels/doom2.py`) plus 32 wide. That is 72 for imps, zombies, revenants and arch-viles, 80 for knights and barons, 92-94 for demons, spectres, cacodemons and pain elementals, 128 for a mancubus, and 160 for an arachnotron. A narrow passage keeps a big monster in its cell. Use that on purpose. The player needs 128 to strafe in a fight; keep 64-96 passages short and quiet.
- **Fights through the maze, not across it.** In a maze you can see across, ranged monsters shoot over walls the player can't cross, and melee monsters stand at the edge of their walkway. The fight becomes trading shots across a gap. That felt odd to the user in `cistern_rings`. Put most monsters where the player meets them on their own passage, and keep ranged ones few and placed as the reason to hurry.
- **Sound zones.** One shot wakes every monster in the maze that isn't deaf, because the passages are all connected. Put `SOUND_BETWEEN` at district boundaries, and check with `scripts/tools/wake.py`. Deaf monsters still wake when they see the player in front of them. Once they've heard a shot, they wake at any line of sight, whichever way they face. In a maze you can see across (see-over, walkway), that wakes everything in view together. Keep monsters behind blocks or round bends from where the player first looks in.
- **Hitscan range.** Turns cut hitscan lines on their own. A straight passage longer than 768 with a hitscanner at the far end is sniping.
- **Health.** Hunted has no health until the end, which builds dread over a whole map. In a section, put health in the dead-end payoffs.

## 6. Write it into the doc

Add a **Maze** section to `levels/designs/<module>.md`, beside Route and Excursions, with:

- the job, kind, scale (footprint, cell size, passage widths), structure, and why each fits the concept;
- the graph block with its counts;
- each dead end and its payoff, and the checkpoints;
- the landmark, home base, districts, junction marks and light, and what the player sees of the maze before entering;
- the escape hatch, and how the route crosses the maze once (or what changes when it comes back);
- the monsters: placement, which are deaf, sound zones, and the widths against the largest monster;
- the expected getting lost: where in the maze a player should be lost, and for about how long. Calibrate it against the plays so far: MAP01's 21-cell solution took the user 3:08 for the whole map; MAP02's 26-cell solution, read at a glance over low blocks, took 1:38 with no L press against a predicted 3-5 minutes; MAP03's 61-cell solution, with the layout hidden, took 5:48 with no L press against a predicted 6-10 minutes; MAP04's 90-move keyed-wings solution took 5:35 with no L press against a predicted 10-15 minutes. Predictions have run about twice the real time, and no play has been lost: halve your estimate, and say what in this maze makes it slower than those.

In the sketch, the maze's spaces are real outlines: blocks are holes in the floor sector (doom-design's island rule), and walkways run bank to bank. A wall maze's walls are void, and the sketch can't draw a sector with a hole, so split the corridors into sectors that each enclose no void (cut every loop at least once). A square grid maze is all box. It pulls the off-axis share down and the axis-aligned share up. In a block maze the sketch counts each long block as an axis-aligned room, so the blocks alone can push the axis-aligned share over doom-design's target. Angle or notch the maze where the design has a reason to (Pullen: angles make it harder; a district on its own grid tells the player where they are). Otherwise let the rest of the map carry the off-axis share, and write the blocks' effect on the axis-aligned share into Targets (`doom__E1M2`'s box maze "only works because the rest of the map is open").

For the playtest: `doom-test` step 6, the explore runs and the user's own play, is the maze's real test. Explorer stalls and the user's L presses inside the maze are the maze doing its job. Compare their places and lengths with the doc's expected getting lost. A stall outside the maze, or one far longer than expected, is a spot to fix with a cue. A maze the player walks out of well inside the expected time, with no L press, is too readable or too small: see the top of this skill. The explorer's sight stops only at one-sided walls and shut doors. In a wall maze that is a player's view, and its stalls are worth reading, though it never forgets what it has seen, so it is lost less often than a person. In a block or see-over maze it sees over every block lower than the ceiling, and its times say nothing about getting lost; only the user's play does.

Done when the Maze section is filled, the graph's cell table matches the sketch's sectors, every false path more than two cells long pays, each district has a materials row, and the passage widths admit every monster placed in them.

## Sources

- Walter D. Pullen, Think Labyrinth: [Maze Psychology](https://www.astrolog.org/labyrnth/psych.htm), [Maze Algorithms](https://www.astrolog.org/labyrnth/algrithm.htm), [Glossary](https://www.astrolog.org/labyrnth/glossary.htm).
- Jamis Buck on maze texture and river: [algorithm recap](https://weblog.jamisbuck.org/2011/2/7/maze-generation-algorithm-recap), [Growing Tree](http://blog.jamisbuck.org/2014/06/09/bitter-roots-growing-tree.html).
- Adrian Fisher: [Frieze interview](https://www.frieze.com/article/adrian-fisher-worlds-leading-mazemaker); islands and bridges at [labyrinthlocator.org](https://labyrinthlocator.org/labyrinth-typology/mazes/).
- Martin Nerurkar, [Archetypical Spaces: The Maze](https://www.gamedeveloper.com/business/archetypical-spaces-part-3-the-maze); [Dead Man's Trail level design](https://www.gamedeveloper.com/design/architectural-enemies-and-making-the-player-blame-themselves-the-level-design-of-dead-man-s-trail).
- Kevin Lynch, *The Image of the City* (1960).
- Doomworld: [people who like maze levels](https://www.doomworld.com/forum/topic/106707-to-the-people-out-there-who-like-maze-levelsmaze-sections/), [most boring Ultimate Doom maze](https://www.doomworld.com/forum/topic/129819-poll-which-is-for-you-the-most-boring-maze-from-ultimate-doom/), [worst official level p6](https://www.doomworld.com/forum/topic/144011-worst-official-level/?page=6).
- Doom Wiki: [Monster behavior](https://doomwiki.org/wiki/Monster_behavior), [Linedef](https://doomwiki.org/wiki/Linedef) flags, [Romero's design rules](https://doomwiki.org/wiki/John_Romero).
