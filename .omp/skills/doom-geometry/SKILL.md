---
name: doom-geometry
description: Shape the parts of a DOOM II map (its districts, rooms, connectors and fight spaces) before the sketch is drawn, so each part has a structure, a reason for its angles, varied connections and controlled sightlines. Use from doom-design when pitching concepts and before drawing the sketch, or when a map's plan reads as boxes joined by corridors.
---

`geometry.md` (in `doom-design`) is the catalogue of moves: what an island, a ring or a funnel is, with numbers and atlas maps. This skill is how to **compose** them, part by part: which moves a part gets, how its spaces join, where its lines of sight run and stop. It works on the design doc, before any level code, and its output is a **Parts** section and the sketch it shapes.

It sits beside three other references; don't restate them in the doc:

- `research/REPORT.md`: what players love and hate. Contrast (2.6), flow and loops (2.5), movement widths (2.10).
- `doom-fps`: the walk at eye level. Landmarks, vistas, footholds, the mental map, fight patterns and rhythm are its job. Run it after this skill: geometry decides the shape, the walk tests it.
- `doom-maze`, for any part that is a maze.

Two depths, like `doom-fps`:

- **Pitch** (doom-design step 2): each concept names its parts and gives each a parti (step 3 below) in a phrase. A concept whose parts are "a room, a corridor, a room" hasn't got parts yet.
- **Doc** (doom-design step 3, once Route exists, before Sketch): steps 1-7 in full.

## Scales

A map has four scales, and every rule below applies at the one it names, not just to the whole map:

| scale | what it is | size | shape comes from |
|---|---|---|---|
| map | the plan (`hub`, `loop`, `descent`...) | 3000-8000 across | the concept |
| **part** | a district of 2-8 spaces that reads as one place: the pump wing, the gatehouse, the flooded basement | 800-2500 across | its parti |
| space | one room, yard, hall, corridor or stair | 128-1500 | its typology |
| element | pillar, ledge, stair, island, bay, window | 32-512 | its job in the space |

The map's plan is only as good as its parts. A `ring-around-core` whose core and wings are all boxes joined by corridors is still a box plan, and the atlas plan names didn't save the NUKAGE maps from that (`doom-design`'s "Round it or across it").

## The whiteboard ladder

Robert Yang's "whiteboard test" grades a level sketch in four tiers. Read each as a failure mode a part can be in:

| tier | looks like | in a DOOM map | fix |
|---|---|---|---|
| beginner | scattered shapes, no structure, nothing breaks a line of sight on purpose | a sprawl of sectors with no part a player could name; the organic move's "big sprawls that only the automap explains" | cut it into parts, each with a parti |
| intermediate | very boxy; theory applied literally; lines of sight broken only by walls, so **room, hallway, room** | rectangles joined by rectangular corridors at the middle of a wall: the box plan, 98-100% of line length on the axes in every NUKAGE map | rooms that meet directly, corridors with a shape of their own, height, bends (step 4) |
| advanced | simple, memorable plan; good patterns; narrow and open mixed; height with stairs; but "matchy-matchy 45 degree bends" that feel like a video game | every off-grid wall a 45° chamfer or diagonal: the plan passes the off-axis target and still reads as one stamp repeated | angles that come from a reason (step 3) |
| expert | breaks the grid meaningfully; non-abstract internal logic; careful symmetry; still simple and memorable; still breaks lines of sight | each part's shape says what the place is or does: a wing turned to its own axis, a hall curved round its tank | keep the plan simple while doing it |

Yang's caveat holds: expert is the most *well-crafted*, not automatically the most fun. DOOM is abstract (REPORT 2.10 and facet 04, F1: id cut Tom Hall's realistic bases as "no fun"), so here "internal logic" means a reason for each shape that the player can feel, from the fiction or from the fight, not realism.

The advanced-tier trap is real in this repo. Measured over the sketched designs and the 68 id maps' imported outlines, the share of off-axis line length that runs at exactly 45°:

| | off-axis share | of which at 45° |
|---|---|---|
| id maps, median (IQR) | 0.27 | 0.21 (0.13-0.39) |
| `cursed_altar` | 0.34 | 0.50 |
| `moated_close` | 0.19 | 0.33 |

id's angles mostly aren't 45°. E1M3 (0.46) is the exception, and its 45° is one idea: a whole room turned on the diagonal with its contents on the same diagonal.

## 1. Read

- The design doc so far: Concept, Exemplars, Route, Excursions.
- `geometry.md`, if `doom-design` step 1 hasn't been done for this map.
- For each part, one atlas map that has a part like it, looked at at part scale: `python3 scripts/metrics/atlas.py find --move <move>`, then `read` `research/atlas/maps/<key>.png` and find the part. Note how its spaces join.

Done when you can say, for each exemplar part, its spaces, how they join and what breaks its lines of sight.

## 2. Cut the map into parts

Group the Route's spaces (and the excursions') into parts. A part is what a player would name after one play ("the bridge over the slime", "the chapel"); it usually matches one row of the Materials table, since a part shares one signature family. A space where two parts meet (a gate, a stair, a window) belongs to the one it opens from.

Done when every route and excursion space is in exactly one part, and each part has a name a player would use.

## 3. A parti for each part

The **parti** is a part's core idea in one phrase, the way an architect names a building's plan ("a trunk with floors branching off it"). Write one per part: "a hall curved round its reactor", "two wings on two grids meeting at a crooked court", "a terrace stair falling to the river". If it can't be named in a phrase, it's too raw; try another.

Then say where its off-grid lines come from. Good sources, each tied to a move in `geometry.md`:

- **A second grid**: a wing, yard or building turned to its own axis (any angle, not only 45°), meeting the first grid at a joint. The joint (a wedge court, a crooked doorway, a skewed stair) is where the interest is. `skewed-room`, `interlock`.
- **A centre**: walls, stairs and rings curved or faceted round something the part is about. `ring`, `curve`, `stair-curved`, `stair-wrap`, `polygon-room`.
- **A landform**: a shore, cave, river or slope, free-drawn. `organic`, `channel`, `terraces`.
- **An aim**: walls converging on a door, key or view. `funnel`, `diagonal-run`.

A chamfer on every corner, or a 45° bend in every corridor, is not one of these. Chamfers stay where the part's parti asks for them (a polygonal hub, a turned room).

**Symmetry**: careful and local. A formal part (a nave, a gate, a boss's hall) can be symmetrical about its axis; break the symmetry at its edges, where it joins the next part, so the player can tell which way they came in. Whole-map symmetry is REPORT 2.2's business.

Done when every part has a parti phrase and, if any of its lines are off the axes, which of the four sources they come from.

## 4. Spaces: typology, width and enclosure

Give each space a **typology**, the job its shape does:

| typology | shape | in DOOM | knobs |
|---|---|---|---|
| corridor | one-way run through a predictable sequence: hall, canyon, river, bridge | fast and authored; no tactics in it, so keep fights out of plain ones | faster: downhill, drops, bright light; slower: alcoves, bays, spotty light |
| switchback | a run that doubles back, its way on visible only on the return | the player explores the dead end first, then sees the exit | hide the exit from the entry direction; a ranged monster on the turn |
| combat bowl | a small open space round a central solid: a pillar, a block, a pit | DOOM's native fight: circle-strafe round the centre while it blocks shots | a drop into it forces the entry; a ledge round it adds a plane |
| arena | open floor, several lanes round it, cover in the middle ring | set pieces and waves | gate the way in so monsters can't be pulled back to a doorway; gate the way out until it's done |
| connector | a stair, ramp, bridge, lift or short passage between two spaces | the join itself (step 5) | give it a shape: `funnel`, `stair-curved`, `bridge`, not a box |
| overlook | a raised edge over a lower space | sees the next space before committing | (`doom-fps` decides what it shows) |

Then check each part's **width and enclosure** sequence. Yang's advanced tier asks for "narrow vs. open differentiation"; REPORT 2.6 has the rule (every narrow passage opens into a space at least twice as wide). Christopher Totten's terms add the order to put them in:

- **narrow** space (tension), **intimate** space (comfort, room to look around), **prospect** space (open, exposed);
- a **refuge** is an enclosed spot, usually lower-ceilinged, looking out onto a prospect. The player crosses the prospect toward the next refuge (a secondary refuge), and so on to the goal. The sequence of alternations is the design, not any one room.

In DOOM terms: a low doorway or alcove on the edge of an open yard is a refuge; the yard is the prospect; a pillar cluster or bay across it is the secondary refuge. Ceiling height makes the difference as much as floor area.

Done when every space has a typology, no part is all one typology, and each part has at least one narrow-to-open change.

## 5. Connections

List every connection in the doc: from which space and which **side or height** of it, to which space and which side or height, by which **mode** (door, open edge, stair, lift, window, drop, bridge, teleporter), and whether it's one-way.

Rules, mostly from Matthew Breit's "Connectivity" (1999) and Celia Wagar's reading of loops:

- **Each connection joins a different part of each space.** Two links from the same corner of A to the same corner of B are one link; cut one or move it. Links that differ by height or mode count as different: the floor door, the balcony, the window, the drop.
- **Connectors aren't small boxes between big boxes.** A connection is a shape (a stair that turns, a bridge over the slime, a funnel that opens out). The room-hallway-room test: if a part's spaces form a chain, each joined to the next by one corridor at the middle of a wall, it's intermediate tier. Fixes: spaces that meet along a shared edge with no corridor; a split level instead of a wall; a corridor that wraps the room it serves (`interlock`) and opens into it twice; a window between two spaces whose door is elsewhere.
- **Loops, sized by scale.** Big loops join parts; small loops sit inside a part (round a combat bowl's centre, a split level's two heights). A part on no loop is a dead end: it needs the payoff REPORT 2.5 asks for, or it's a commitment the concept chose (a descent, a drop).
- **Not too many.** Wagar: too many paths and the Quake community's "guess maps" result, where anything can come from any angle. Breit: from any space there's a more or less direct route on, and redundant ones go. A junction that offers the player more than three ways on is a maze junction; use it only in a maze part.
- **Doors off-axis from each other.** Two doors in line across a space make one sightline through three spaces. Offset them unless the line is a view you want (`doom-fps` decides that).
- **Monsters don't pathfind** (`doom-maze`, Combat). A loop round a solid lets the player kite and lose a chaser, since the monster walks into the wall between them. A loop is also how a woken monster reaches the player at all: a part with one way in and the monsters beyond a bend stays quiet.

Done when the connections are listed, no two link the same parts of the same spaces by the same mode, every part is on a loop or names its reason, and no part's spaces form a room-hallway-room chain.

## 6. Height and desire lines

- **Floor planes**: chunk each space's heights into planes. Most spaces use one to three (facet 04 F15, from the Level Design Book); more read as a rippled floor. A part should have more than one, and they should be readable from where the player enters.
- **Down is free, up costs floor.** A drop takes no footprint and commits the player, so it's the gate for a descent, an arena entry or a one-way route (say so in the connections list). A climb needs a stair or lift with room for it: steps 48 or more deep (`geometry.md`, stair-straight), so a 128 climb at 16 a step is eight steps and 384 of run. Plan the run into the part's shape (a stair that wraps, a ramp round a pit) instead of a box bolted on.
- **Desire lines**: for each space, draw the straight line from where the player enters to where they leave. If the route runs along that line hugging a wall, the space's middle is scenery. Bend the way through it: a switchback stair turns the player twice and slows them, a corner stair once. Put the stair or opening so the walk crosses what the space is about (round the island, past the pillars, under the ledge).

Done when each space lists its planes, every drop is in the connections list as one-way or has a way back up, and no space's route hugs one wall from entry to exit unless it's a corridor.

## 7. Fight spaces and sightlines

For each space typed as arena or combat bowl, shape it with Steve Gaynor's encounter-space rules (from F.E.A.R.), translated:

- **Cover clustered, not spread.** Islands of solids with open ground between them, not an even grid of pillars (`geometry.md`, pillar-field: "too dense or too small becomes a maze of posts"). The open ground between islands is where the decisions happen.
- **The best cover in the middle ring**, between the edge and the centre, so the player moves into the space instead of fighting from its doorway. The centre is a dead zone (a pit, a pool, the landmark) the fight circles.
- **Circular navigability**: a way round the edge, so the player and the monsters circle each other instead of trading shots down one line. A wide hall with cover in it is still a hallway.
- **A rise in the middle field**: a platform or ledge that gives a view over the fight mid-way, as good as a pillar.

DOOM's cover is a line-of-sight blocker against hitscanners and the arch-vile; most projectiles are dodged by moving, so keep 128 or more of strafing room on every lane round the cover (REPORT 2.10). Footholds, patterns and palettes are `doom-fps`'s.

Then, for every space, write its **longest straight sightline** and what ends it. Yang's tiers grade a plan by how it breaks lines of sight: walls alone (intermediate), or bends, offset doors, pillar clusters, height and interlocking shapes (advanced and up). A whole part visible from one spot is an overlook by design or a miss. A straight line longer than 768 with a hitscanner at its far end is sniping (`doom-maze`).

Done when each arena and bowl names its cover islands, middle ring, dead zone and edge loop, and each space names its longest sightline and what breaks it.

## Write it into the doc

Add a **Parts** section after Route:

- a table, one row per part: name, spaces, parti, source of its off-grid lines, typologies, floor planes, longest sightline and its break, grade on the ladder;
- the connections list (step 5);
- for each arena and bowl, its cover, middle ring, dead zone and edge loop.

Then draw the Sketch (`doom-design` step 3) from it: each part's outline comes from its parti, not from a rectangle adjusted afterwards. Read the sketch's SVG and regrade each part from the drawing, not from the table. The sketch report's axis-aligned list names the box spaces; each one should be a space whose typology wants it (a corridor, a connector, a cell) or a contrast the parti asks for.

Done when every part grades advanced or expert, at least the set-piece part and the landmark's part grade expert, the off-axis lines aren't mostly 45° unless the parti says why, and every space in the sketch is in a part. Then run `doom-fps` on the result.

## Sources

`sources.md` in this directory: what each source gave, and the project research this skill points at instead of repeating.
