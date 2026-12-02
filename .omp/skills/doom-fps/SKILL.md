---
name: doom-fps
description: First-person pass over a DOOM II map design: walk the route at eye level for landmarks, reveals, sightlines, choices, fight footholds and rhythm. Use from doom-design on pitched concepts or a drafted Route, or when a map reads well in plan but plays flat or loses players.
---

The sketch and the atlas judge a map from above. The player never sees that view: they see a 90° slice from 41 above the floor (chest height on a 56-tall, 32-wide body), running at 583 units a second (1024 units in under two seconds), with no vertical look in vanilla. This pass **walks** the design at that height, space by space, and fixes the Route and sketch where the walk shows a problem. It works on the design doc, before any level code.

It sits beside `research/REPORT.md`, which says *what* players love and hate (identity, legibility, secrets, contrast, combat roles, the cheap list). This skill is *how the map is experienced in sequence*. Where a REPORT section already sets a rule, the step points at it; don't restate it in the doc.

Two depths:

- **Pitch** (doom-design step 2): for each concept, one line each for its constraints, landmark, set-piece approach and foothold, and one choice. A concept that can't fill them is weaker than one that can; say so in the comparison.
- **Doc** (doom-design step 3, once Route and Sketch exist): steps 1–4 below in full.

## 1. Read

- The design doc's Concept, Route, Excursions and Sketch, and the sketch's SVG (`read` it).
- `research/REPORT.md` sections 2.2 (legibility), 2.3 (show the goal first), 2.5 (flow), 2.6 (contrast), 2.7 (combat roles), 2.8 (ambushes and the cheap list), 2.11 (pacing).
- For each set piece, its atlas exemplar's image: find the spot the player first sees it from.

Done when you can say, for every route space, which space the player arrives from and which way they face on arrival.

## 2. Constraints

Write three to five **constraints**: hard, checkable statements of what this map's experience must be, taken from its concept. They are what the walk is tested against, and they leave everything else free. Examples: "the bell tower is in view from every outdoor space"; "the route crosses the nave three times, at three heights"; "no fight in a space narrower than 192"; "after the drop there is no way back up".

Done when each constraint could fail: a walk can show it broken.

## 3. Walk

Go through the Route in order, then each excursion from where it leaves the route, then every forced revisit. For each space, write one row of a **Walk** table in the doc, after Route:

| # | Space | On arrival you see | New here | Choice | Fight: purpose, foothold, pattern, palette | Beat |
|---|---|---|---|---|---|---|

- **On arrival you see**: what fills the frame from the entrance, facing the way the route brings you in. Name the landmark, the next goal, a locked door, an item on a ledge. Work it from heights and distances (below).
- **New here**: what the space adds that the player hasn't had: a monster, a mechanism, a view, a height, a material. A revisit row says what changed.
- **Choice**: the fork, if any (see Choices).
- **Fight**: see Fights. A dash for no fight.
- **Beat**: intensity 0–5 (0 quiet, 5 the map's peak), as felt, not monster count.

Done when every route space, every excursion's entry and every revisit has a row.

## 4. Check and fix

Run the walk against each section below and the constraints. Fix the Route and Sketch (heights, openings, facings, monster placement), not the table: the table describes the map, so a fix shows up in it on the next walk. Record each change under the doc's Build risks only if it makes the build harder.

Done when every constraint holds, every check below passes or the doc names the miss and why, and the table matches the fixed Route.

## Seeing from eye height

- **The vertical slice is about 30° each way.** A thing 192 above the eye leaves the top of the screen closer than about 330 units; a monster up there fights from off-screen. A landmark that should read from below needs distance, or a view across from a height.
- **Players look where they move.** What sits straight ahead of an entrance is seen; what sits behind or 90° off it often isn't. Turn the entrance, or put the thing in its line.
- **Sills and parapets** above 41 hide the floor beyond. A window meant to show a basin or an arena needs its sill well below eye height (one past map moved a sill from 48 to 32 for this); a parapet meant to block the view goes above it.
- **Contrast is what's noticed**: light, height, shape, movement (a blinking sector, a lowering floor). A goal at the same light and texture as its surroundings isn't seen. Levels of light contrast are in REPORT 2.6.

## Landmark

One **landmark** per map, or one per district in a large map: a mass that contrasts with what's around it by height, shape (round among boxes), orientation (off the grid) or light, and that the route keeps meeting. It only works as a landmark if it matters to the player: the route goes to it, round it, through it or up it. A skyline prop the player never reaches is scenery.

Check: the landmark is in the "On arrival you see" column of at least three route spaces, from different sides or heights, and the last of them is the closest or the highest.

## Approach and reveal

Every set piece has an **approach**: a path ending in a **vista** where the player sees the space before committing to it (a window, a ledge, a doorway that frames it). Cramped into open is the classic Doom reveal (REPORT 2.6). The vista gives the player a plan; without one, they fight the set piece from its doorway and the arena's shape goes unused.

Check: each set piece's row is preceded by a row whose "On arrival you see" names it, or the doc says the set piece is a deliberate blind entry (a trap, see Fights).

## Mental map

Players remember a map as **paths** (routes they walked), **edges** (walls, moats, cliffs they couldn't cross), **districts** (areas with one character), **nodes** (junctions they passed through) and **landmarks** (Lynch). Write the map in those five words, as a player would describe it after one play. Each district is a row of the Materials table with its own light and height; each node is a space the player could name ("the pump room", "the bridge").

Check: every route space belongs to a district a player could name, look-alike spaces (two halls of the same size, material and light) are told apart by a landmark or a height, and any map that brings the player back through a space shows its node from a new side on the return. Backtracking without that is where players get lost (doom-test's explore runs check it).

## Codes

Players read a map through **codes**: signals that mean one thing. Doom brings its own (`SW1*` is a switch, `PLAT1` or `STEP*` marks a lift, key-coloured trim marks a key door, barrels explode, a misaligned panel is a secret, an item on a lit pedestal in an empty room is bait), and each map set adds its own. Say what each signal in this map means, and use it for that only. A key-coloured trim used as decoration, a secret cue on an ordinary wall, a lift texture on a fixed step or a bait pedestal with nothing behind it teaches the player a code the next map breaks. Breaking a code once, on purpose, is a set piece (E2M6's fake exit); mark it as one.

Check: the doc lists the map's codes (one line each), and no route space uses a signal two ways. Across a set, the codes are the same in every map.

## Choices

A choice is two ways to the same place that play differently: high ledge or low floor (split level), the main hall or a side passage that flanks it, the lift now or the stairs round the long way. Offer them as a fork the player sees at once, not as a hunt. They belong in the map's calm stretches; a chase, a descent or a timed crossing keeps one clear line. The one exception is a fight built as a choice: a junction with a different threat down each way (a horde behind, knights to one side, revenants ahead, a pit to drop into), and the player picks the lesser evil.

Check: unless the concept is about commitment, at least one fork on the route with both branches visible from the fork, and no fork in a space whose beat is 4 or 5 unless it is a flanking route or a lesser-evil fork in that fight.

## Gates

- **Show the lock before the key**, and **remind the player of the lock at the key**: from the key's space, or on the way back, a window or ledge shows the door it opens (REPORT 2.3 has door-before-key).
- **Shortcuts** open from the far side: a door, lift or bridge that the player reaches the back of, and that then joins the new part of the map to an old one. Each one shortens the walk back to the next goal.
- One-way gates (a drop, a door that locks behind) commit the player; put the vista before them, not after.

Check: every key's row or the next row sees its door, or the doc says how the player is led back.

## Fights

Decide each fight from its space, not after it: geometry dictates how a fight can play, so a fight the shape can't hold is a Route change (widen the hall, add the ledge), not a monster swap. A space with no fight is fine when it has a job (a view, a rest, a puzzle); fill it only if you can say what the fight is for.

For each fight, choose and write in the Fight column:

- **Purpose**, what the fight takes from the player (Grymmoire and Ghastly's essay): *waste* drains ammo or time without real danger (a demon wave across the exit); *challenge* costs health even on a good run but leaves a way out, and is most of a map; *punish* rattles the player (surrounded for a moment by revenants, the lights out) without being hard; *kill* is built to kill the careless, with the space made for it, and belongs at the peak. Few fights should try to kill. A waste fight before a kill fight shapes it: drain the rockets before the Cyberdemon.
- **Foothold**, how the player gets a plan before the fight begins:
  - *Player ambushes*: monsters seen first, facing away, flagged ambush (`"a"` in `Thing.skills`). An ambush monster that hasn't heard a shot sees only in its 180° front cone like any other; once a shot reaches its sector it wakes the moment it has any line of sight, whichever way it faces. Any monster wakes if the player comes within 64. Reinforcements out of sight without the flag wake at the first shot and come. Zone the sound with `SOUND_BETWEEN` (doom-build gotchas) so the fight is the size you mean.
  - *Monsters ambush*: the room looks empty or holds bait; a trigger releases closets or lowers walls. Fair only when telegraphed and when the player can still move (REPORT 2.8 and its cheap list). The best ones cut off the retreat: the player can't back into the doorway to fight through it. Vary the trigger across the map: not always the key pickup, but the stairs up to it, the way out, the return trip. A closet that opens onto new space, or lowers walls so the arena grows (MAP07), is worth more than one that only adds monsters.
  - *Vista, then commit*: the player sees the arena from out of reach, then enters by a drop or a door that shuts. For set pieces and boss fights. Lock-ins are for the peak; elsewhere leave a way out.
- **Pattern**: the space's tactical shape. Vary them along the route.

  | Pattern | In Doom | Effect |
  |---|---|---|
  | Turret ledge | ranged monsters on a ledge more than 24 above the floor, so they can't come down | player moves under fire; slower, tenser. Mancubi, arachnotrons and revenants deny ground; a turret whose attack is easy to dodge does nothing |
  | Gallery | a ledge running beside a passage the player walks | exposure along a line; run it or clear the ledge |
  | Choke point | the one narrow way into a room | tense going in; easy when monsters come through it to you |
  | Arena | open space, waves or a heavy | pace set by weapon: outgunned is slow, overpowered is fast |
  | Stronghold | a small space the player holds, several ways in | the map comes to the player |
  | Split level | a passage or hall with an upper and lower way | player picks height; both can see the other |
  | Flanking route | a side way round a held space | lowers the fight's difficulty for those who find it |
  | Roamers | awake monsters loose in a well-connected stretch | met in a different place each play; suits hubs and loops, wasted in dead ends |

- **Palette**, the number of monster kinds: one teaches a monster or rests the player; two is the regular fight, their pairing is the idea; three is complex; four reads best as two sides infighting; five or more is a slaughter, where the player sorts it down to one group at a time. Roles and awareness axes are in REPORT 2.7. Place them unevenly: an imp on the left doesn't need one on the right.

Doom's defence is movement, not cover: most attacks can be dodged by a player with room to strafe. Cover (pillars, door frames, ledges) matters against hitscanners and the arch-vile; against the rest, give width and a way round. So a fight's pressure is in how it moves the player:

- **Push and pull.** Hitscanners pull the player toward them (they can't be dodged, so the player closes in); heavies in numbers push the player away until better armed; an item in view pulls, and a starved player runs at it without thinking. Combine a pull and a push (an arch-vile that sends the player to cover, demons or revenants that won't let them stay there) and the fight moves.
- **Time pressure.** Pain elementals and arch-viles get worse the longer they live, so the player has to engage rather than circle and wait for infighting. Without some, a roomy fight is solved by running in circles.
- **Infighting** is a lever both ways: crowds of hitscanners, mancubi or arachnotrons near other monsters make a fight easier; confined spaces and turrets perched out of the line of fire make it harder.
- **Waking takes time.** A monster woken by sight or sound waits at least 8 tics before its first attack (none if woken by damage), so a closet that opens beside the player gives a beat to react. Monsters teleported into a sector a shot has already reached arrive awake.

Check: every fight row names a purpose, a foothold, a pattern and a palette; no two consecutive fights share both pattern and palette; most fights are challenges, with at most one or two kills, near the peak; no two monster ambushes use the same trigger; each set piece uses a foothold the doc chose, not the default of "walk in and see what happens".

## Rhythm

Read the Beat column top to bottom as a **rhythm**:

- Start at 0 or 1: a quiet start with a view (REPORT 2.11).
- After a 4 or 5, a 0–2: a supply room, a view, an excursion. Three beats of 4+ in a row go numb.
- Establish a **pulse** (the map's usual fight) and break it once or twice with an **accent**: a fight with a different pattern or palette. Hullett and Whitehead's reading of BioShock's Medical Pavilion is the model: small cover rooms in a row, then one without cover, then back.
- The map's idea runs **teach, test, twist**: the mechanism shown safely first (a lowering floor with nothing on it), then used under pressure, then turned (the floor that lowers you into the fight). The twist is often the set piece.
- The peak (the 5) sits in the last third; a short release (1–2) between it and the exit lets it land.

Check: the column starts low, has no run of three 4+ beats, has at least one accent, and the map's idea appears in at least two rows before its set piece.

## Snags

Anything that stops the run without being a decision: steps over 24 (monsters and players stop), steps that monsters can't use (16×64 is safe for all; REPORT 2.10 has widths), door frames and pillars that catch the player's 32-wide body in a corridor, switches in niches that need aiming, lifts that leave the player waiting on the critical path. Decoration sits off the movement lanes.

Check: the walk names no snag on the critical path, or the doc says why it's there.

## Place

Doom is abstract: hint at a place well enough for the player to fill it in, and let gameplay win where they conflict. Doom II's maps go further: a techbase or a city that has come apart, where a room exists for the fight or the trick in it. Say where this map sits between Romero's open action and Petersen's dread (darkness, crushers, things moving with no reason), and keep it there. Two things keep the hint working:

- **Circulation reads as what it is.** Wide halls and big doors look like the main way, narrow passages and small doors like side ways. Put the route on the main-looking ones and the excursions on the side-looking ones, or the player takes the wrong one first.
- **Arrival and departure.** The start looks like somewhere the player came from (a lift down, a breach, a road in), not a dead end. In a set, the exit can look like where the next map starts.

Check: the route's first space says where the player came from, and each fork's main-looking branch is the route.

## Restraint

A map doesn't need every check above at full strength. Say what this map is *not* doing (no backtracking; no choices, because it's a chase; no landmark beyond the one hall) and why it fits the concept. Each check above passes or names its exemption.

Sources for this skill and what each contributed: `sources.md` in this directory.
