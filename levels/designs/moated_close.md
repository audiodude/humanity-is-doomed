# The Moated Close (`moated_close`)

## Concept

**The cathedral's close is an island in a wide moat; you take the barbican's tower on the town bank to bring the drawbridge down, cross it under the curtain wall, and work round the close to the great doors, with the west front over the walls the whole way.**

- Plan: `crossing`. The moat is the hazard filling the middle of the map; the drawbridge is the one crossing on the route. The close is a U of yards and buildings round the cathedral, which is never entered here: it is the solid block in the middle of the island, and its west front is the map's landmark.
- Theme: a walled cathedral precinct on the surface, under the red hell sky (`SKY3`, set in UMAPINFO as in Cursed Altar). Grey ashlar walls and towers, a wet green moat, a brick almshouse, a green-stone bishop's palace, the marble west front. Nothing has gone to flesh yet; that starts behind the doors.
- Difficulty: medium, gentler than Cursed Altar. Zombiemen, shotgunners, imps, demons, two chaingunners and one hell knight (all skills) at the doors to preview MAP02. Pistol start.
- Gating: **no keys**. The drawbridge (lowered from the tower's winch), a door opened from its far side (the forecourt gate), and a one-way drop (into the moat). The episode's grammar is set here: you act, and the space changes.
- Slot: MAP01 of Cathedral of Pain (`wads/CATHEDRAL.WAD`, set `levels/sets/cathedral.py`). It ends on Cursed Altar's porch: you use the red-torched door and MAP02 starts in the narthex behind it.

## Exemplars

| Map | Move and sectors | What it borrows, and what changes |
|---|---|---|
| `doom2__MAP19` | bridge: room_188 to room_190, a 128-wide hump bridge, the single crossing from the start field over the wandering moat into the citadel | A stronghold on an island with one way across. Here the crossing is a drawbridge you have to bring down first, and the moat is a ring you can fall into and swim, not a field hazard. |
| `community__fth666__FTH666_MAP15` | the castle on its plateau seen whole from the start, up a long tongue of rock | The building shown whole before it is entered. Here it is the west front rising over the curtain wall, seen from the quay at the start, from the tower top, from the bridge, and through the screen's bars, before you reach its doors last. |
| `community__jpcp__JPCP_MAP17` | terraces: room_300, room_301, room_316, the palace front descending in broad steps into a fenced plaza | A formal stepped approach to a facade. Here the forecourt rises in three chevron terraces pointing at the porch, and the last fight is on them. |
| `doom2__MAP06` | stair-wrap: room_157 to room_172, 64x64 steps spiralling up round a square block | A climb round a solid core in a small footprint. Here the barbican's west tower: three flights round the winch house, 192 up, ending on a platform over the moat. |

## Route

1. **Quay** (start). Town bank south of the moat, floor 0, sky, light 192. The start is at (-832,-1216) facing north-east: across the moat the curtain wall, and over it the cathedral (a 640-high green-marble block). From further west the palace front cuts off the facade's west end, so the start sits beside the barbican. To the east the barbican, its drawbridge standing up across the moat. No monster sees the start. Pickups: shotgun and shells on the quay. Fight: 3 zombiemen (1 on easy), a shotgunner (HMP, UV) and 2 imps on the east quay, deaf, facing up the moat, away from the start.
2. **Barbican gate passage**, `rect(-64,-1376,64,-864)`, floor 0, roofed at 128 except its last 96 (the **mouth**, open to the sky under the tower's drop). Ends at the drawbridge's raised face (`WOODMET1`): you can't go on. Two zombiemen (deaf, facing the bridge) in it. A door in its west wall leads into the west tower; a shifted panel in its east wall is the stores secret.
3. **West tower** (stair-wrap). `x -576..-112, y -1360..-896`, open to the sky, light 144 at the foot rising to 192 at the top. Three flights of three 48-deep steps (16 each) round the winch house (solid, `x -416..-112, y -1200..-1056`): west along the south side, north up the west side, east along the north side, with corner landings at 64 and 128, to the winch platform at 192. Fight: a shotgunner (HMP, UV) and 2 zombiemen (1 on UV) on the flights, and a **chaingunner** on the platform: the tower is taken flight by flight. Its parapet blocks sound, so shots on the quay don't wake it. Pickups: bullets on the SW landing, the **chaingun** on the platform.
4. **Winch platform**, `rect(-272,-1056,-112,-896)` at 192, a 224 parapet on the moat side (you see over it, can't step onto it). **The switch** (`SW1WOOD` in a niche in the winch house's north face) lowers the drawbridge (`S1_FLOOR_HIGHEST`: from 256 down to its highest neighbour, the inner gate at 24, in about 7 s). From here you see the gate, the ward beyond, and the cathedral over the walls. **The drop**: a 48-wide gap in the tower's east wall at the platform's north end (`spout`, 192) lets you jump 192 down into the passage mouth beside the bridge, one way, instead of walking the three flights back.
5. **Drawbridge**, `rect(-64,-864,64,-576)` at 24, 128 wide and 288 long over the water at -96, no rails. **The set piece**: bringing it down opens the island; crossing it you're exposed on one line to the 2 zombiemen in the inner gate and the ward behind it. The curtain walk has no monsters: nothing up there could get down to be killed. Fall off and you're in the moat.
6. **Inner gate**, `rect(-64,-576,64,-448)` through the curtain between two gate towers (224), floor 24, open to the sky, light 128. Shells just inside the ward.
7. **Outer ward**. The open yard inside the south curtain, floor 16, grass, sky, light 176; about 2500 x 600 with chamfered corners. To the north the **screen**: a 160 wall with two barred windows and a 72 sill in the middle, and over it the terraces, the porch and the doors. To the east the ward opens a step down into the canons' garden (optional). The way on is the almshouse door at the west end of its north side. Fight: 3 demons (2 on easy) and 4 imps (2 on HMP, none on easy); the garden's monsters join it.
8. **Almshouse**. A long low brick hall, `rect(-1248,144,-672,304)`, floor 16, ceiling 144, light 96 with two flickering lamp strips. Shells by the entrance and a box of shells by the way out. Walking east across the hall (a W1 line at x -760, west of the secret cell's door so it doesn't stop that door's use) opens three **alms cells** in the north wall behind you: 5 monsters on UV (imps, a zombieman, a shotgunner, a demon), 3 on HMP, 2 on easy. A fourth cell door is the secret. **The way on is its east door** (use-once, `D1`, so the cells' monsters can't open it), out under a short porch onto a flat **apron** at 40 that runs along the forecourt's west side, level with the first terrace (the other two terraces start beside it as an ordinary stair; before tmoney's play the three ended against a narrow ledge at 40, 64 and 88, an awkward jagged step out of the door). At its west end a door and a stair (3 steps, 38, 60, 82) lead up to the palace, now optional.
9. **Bishop's palace** (optional since 2026-12-02, when tmoney found the map too long next to Entryway). The NW of the close, floor 104, ceiling 256, light 136, against the cathedral's west flank (its east wall is the cathedral). A hall of two rows of octagonal pillars (pillar-field). Fight: a chaingunner (HMP, UV), 2 shotgunners (1 on easy), an imp, a demon (UV), deaf. Pickups: bullets, green armor, a box of shells. Two ways in: the stair from the almshouse, and its east door off the parvis (use-once, `D1`, so its fight stays in the palace).
10. **Forecourt and porch.** Three chevron terraces (40, 64, 88) rising from the screen to the **parvis** (104) under the west front, and on it **Cursed Altar's porch** (its outline, floor 120, sky) with the red-torched `BIGDOOR6` in a 16-deep recess. You come out of the almshouse onto the terraces across from the **hell knight** (all skills, deaf, by the porch facing west) and 2 imps (HMP, UV). Crossing between the first and second terraces (a W1 line; the apron is part of the first) sinks the screen's sill to the ward's floor: the gate opened from its far side, a shortcut back to the ward for anything left behind. **Exit**: use the doors (`S1_EXIT` on the recess's face).

## Excursions

**A few that belong to the shape**: the moat, and the garden that drops into it. The map is about a building on an island seen from all round, and the moat is the "all round": the only place the cathedral shows its east end (the apse rising straight out of the water) and the island its outside. Expected excursion share about 0.35, at the top of the "few" range: the moat ring is about 4.0M of the map's 10M walkable units², and only its south arm by the bridge is within 512 of the route. If the build reads it as too much empty water, narrow the moat's sides and north arm to 224 (about -0.9M) and keep the 288 south arm the bridge spans.

- **The canons' garden** (east of the ward, open, a step down). Carries the theme further: the precinct's garden, grass and trees against the cathedral's south flank. Fight: 2 demons (HMP, UV) and an imp. Reward: berserk on a plinth, medikit. At its east end a **breach** in the curtain, rubble at 0, is an open drop of 96 into the moat. Way back: the ward, which it opens on.
- **The moat**. Shows the landmark from a side the route doesn't: the apse curving up out of the water, and the curtain from below. Water at -96, light 112 under the walls; the moat walls are 96 to 256 high, so the only ways out are the two **water stairs** up to the town quays (3 steps of 24) on either side of the barbican. Ways in: the breach, falling off the drawbridge, or walking down the water stairs. Reward: the postern secret behind the apse (soulsphere). Way back: the water stairs to the quay, then over the bridge. No monsters: it's the quiet walk round the building you'll come back to.

## Sketch

Drawn by `python3 scripts/tools/sketch.py levels/designs/moated_close.md` (`levels/designs/moated_close.svg`): no crossings; off-axis share of line length 0.21; 16 of 35 larger spaces axis-aligned (0.46: the tower's flights, the passage, gatehouse, almshouse, water stairs, postern). The moat is drawn whole and the island's spaces over it; in the build the island's outline is one hole in the moat, and the gaps inside it between buildings are void (walls). The cathedral is drawn as a solid block (640/640). The tower's flights are drawn one space per flight (3 steps each in the build); the forecourt terraces are drawn as the build will make them. Cell closets, pillars and trees are only in the build.

This is the plan as approved. The build (`levels/moated_close.py`) keeps its outlines but moves some pieces: the passage is 128 wide and the tower 16 further west (a framed recess each side of its door); the almshouse is `y 144..304`; the palace sits at 104; the screen, divider, curtain and the palace's front are raised floors or closed blocks rather than void (see Build risks, "Sky heights"); the town's south-east corner is cut; three houses instead of four. The Route above gives the built coordinates.

```sketch
# name      floor/ceil  tags        : outline (map units)
moat        -96/512     liquid sky  : -1632,-448 -1216,-864 -1088,-864 -960,-864 -672,-864 -640,-864 -160,-864 -96,-864 -64,-864 64,-864 96,-864 672,-864 960,-864 1088,-864 1216,-864 1632,-448 1632,1152 896,2336 64,2336 -64,2336 -896,2336 -1632,1152
postern     -80/32      secret      : rect(-64, 2336, 64, 2464)
town        0/512       sky         : -1632,-448 -1216,-864 -1088,-864 -960,-864 -672,-864 -672,-1376 -96,-1376 96,-1376 672,-1376 672,-864 960,-864 1088,-864 1216,-864 1632,-448 1632,-1600 -1632,-1600
house_w     256/256                 : -1632,-1600 -1216,-1600 -1280,-1344 -1632,-1248
house_sw    256/256                 : -1024,-1600 -736,-1600 -800,-1440 -1056,-1504
house_se    256/256                 : 736,-1600 1024,-1600 1056,-1504 800,-1440
house_e     256/256                 : 1216,-1600 1632,-1600 1632,-1248 1280,-1344
wstair_w    -72/512     sky         : rect(-1088, -1056, -960, -864)
wstair_e    -72/512     sky         : rect(960, -1056, 1088, -864)
passage     0/192                   : -96,-1376 96,-1376 96,-1312 96,-1216 96,-864 64,-864 -64,-864 -96,-864 -96,-1216 -96,-1312
d_tower     0/128       door        : rect(-160, -1312, -96, -1216)
d_stores    0/128       secret      : rect(96, -1312, 160, -1216)
stores      0/160       secret      : 160,-1344 576,-1344 640,-1280 640,-960 576,-896 160,-896
w_landing   0/384       sky         : -320,-1344 -160,-1344 -160,-1312 -160,-1216 -160,-1184 -320,-1184
w_flight1   16/384      sky         : rect(-480, -1344, -320, -1184)
w_sw        64/384      sky         : rect(-640, -1344, -480, -1184)
w_flight2   80/384      sky         : rect(-640, -1184, -480, -1024)
w_nw        128/384     sky         : rect(-640, -1024, -480, -896)
w_flight3   144/384     sky         : rect(-480, -1024, -320, -896)
w_top       192/384     sky         : rect(-320, -1024, -160, -896)
winch       320/320                 : rect(-480, -1184, -160, -1024)
parapet     224/384     sky         : rect(-640, -896, -160, -864)
bridge      256/512     sky         : rect(-64, -864, 64, -576)
curtain_w   160/512     sky         : -384,1280 -1088,1280 -1344,1024 -1344,-320 -1088,-576 -192,-576 -192,-512 -1056,-512 -1280,-288 -1280,96 -1280,128 -1280,384 -1280,576 -1280,992 -1056,1216 -384,1216
curtain_e1  160/512     sky         : 192,-576 1088,-576 1344,-320 1344,640 1280,640 1280,128 1280,-288 1056,-512 192,-512
breach      0/512       sky         : rect(1280, 640, 1344, 768)
curtain_e2  160/512     sky         : 1344,768 1344,1024 1088,1280 384,1280 384,1216 1056,1216 1280,992 1280,768
gatehouse   16/160                  : -192,-576 -64,-576 64,-576 192,-576 192,-512 192,-320 -192,-320 -192,-512
ward        16/512      sky         : -1056,-512 -192,-512 -192,-320 192,-320 192,-512 1056,-512 1280,-288 1280,128 640,128 640,96 448,96 320,96 64,96 -64,96 -320,96 -448,96 -768,96 -896,96 -1280,96 -1280,-288
gate        16/144      door        : rect(-64, 96, 64, 128)
win_w       64/112                  : rect(-448, 96, -320, 128)
win_e       64/112                  : rect(320, 96, 448, 128)
d_alms      16/128      door        : rect(-896, 96, -768, 128)
almshouse   16/128                  : -1280,128 -896,128 -768,128 -672,128 -672,384 -1120,384 -1248,384 -1280,384
d_stair     16/128      door        : rect(-1248, 384, -1120, 416)
pal_stair   40/256                  : rect(-1248, 416, -1120, 576)
palace      88/256                  : -1120,416 -640,416 -640,448 -640,512 -640,576 -384,576 -384,1216 -1056,1216 -1280,992 -1280,576 -1248,576 -1120,576
d_palace    104/192     door        : rect(-640, 448, -608, 512)
terrace1    40/640      sky         : -608,128 -448,128 -320,128 -64,128 64,128 320,128 448,128 608,128 608,192 0,288 -608,192
terrace2    64/640      sky         : -608,192 0,288 608,192 608,256 0,352 -608,256
terrace3    88/640      sky         : -608,256 0,352 608,256 608,320 0,416 -608,320
parvis      104/640     sky         : -608,320 0,416 608,320 608,576 384,576 192,576 96,448 -96,448 -192,576 -384,576 -608,576 -608,512 -608,448
porch       120/640     sky         : -192,576 -96,448 96,448 192,576 192,704 64,704 -64,704 -192,704
d_exit      128/240                 : rect(-64, 704, 64, 720)
cathedral   640/640                 : [(-384, 576), (-192, 576), (-192, 704), (-64, 704), (-64, 720), (64, 720), (64, 704), (192, 704), (192, 576), (384, 576), (384, 608), (384, 1216), (384, 1280)] + arc(0, 1664, 384, 0, 180, 8) + [(-384, 1280), (-384, 1216)]
garden      0/512       sky         : 640,128 1280,128 1280,640 1280,768 1280,992 1056,1216 384,1216 384,608 640,608
* -1344,-1120 start (facing north-east)
* -1120,-1216 shotgun
* -240,-1016 winch switch: lowers the drawbridge
* -240,-960 chaingun
* 400,-1120 stores secret: green armor, shells
* -976,256 alms cells (W1 trap)
* -976,368 cell secret: chainsaw
* -560,800 palace pillars
* -624,480 palace door
* 0,160 gate sill sinks (W1 between the terraces)
* 0,480 hell knight
* 0,712 exit (use the doors)
* 960,960 berserk
* 1312,704 breach: drop into the moat
* 0,2400 postern secret: soulsphere
```

## Materials

| Area | Walls | Trim | Flats (floor / ceiling) | Reason |
|---|---|---|---|---|
| Curtain, barbican, towers, gatehouse, screen, divider (base) | `STONE` | `SUPPORT3` round doors, the winch niche and wherever two materials meet in one wall | `FLAT5_4` / sky; passage and stores `FLAT1_1` / `CEIL3_5` | One grey ashlar for every fortification: the most-used wall texture (0.35). |
| Moat, water stairs, postern, the town's bank under the water | `STONE3` | `SUPPORT3` beside the drawbridge and where the bank meets the town's edge walls | `FWATER1` / sky; postern `FLOOR6_2` / sky | The wet foot of the walls: mossy block where the water reaches. |
| Drawbridge | `WOODMET1` on its faces and sides | | `FLOOR7_1` (planks) | Reads as a timber bridge standing up, then lying down. |
| Town quay and houses | `BSTONE2` town walls, `STUCCO1` houses; the barbican's town faces `STONE` | | `FLAT1_1` cobbles / sky | The town outside the walls: warmer stone than the close. |
| West tower | `STONE`; winch niche `WOOD5` | `SUPPORT3` round the tower door | treads `FLAT5_4` with `STONE` risers / sky | Part of the fortification; the winch is timber machinery. |
| Outer ward, garden | `STONE` (the curtain's inner face), the almshouse's `BIGBRIK1` front | `SUPPORT3` pilaster at the almshouse's corner by the palace front | `GRASS2` ward, `GRASS1` garden / sky | The close's open ground, inside the same walls. |
| Almshouse | `BIGBRIK1`; cell doors `BIGBRIK2` | `SUPPORT3` recesses at its two doors | `FLAT5_2` / `CEIL1_1` | Humble brick, the poor's house; the cells' grey brick is the same family. |
| Bishop's palace, its front on the forecourt | `GSTONE1` | `SUPPORT3` recess on the palace side of the east door | `FLOOR7_2` / `CEIL5_2` | Green stone for the bishop: richer than the almshouse. |
| West front, forecourt, porch | `MARBLE1` (the cathedral's walls, the porch); `BIGDOOR6` and red torches, as in Cursed Altar | `SUPPORT3` at the front's two corners | terraces, parvis, porch `FLAT5_4` / sky | The church's own material, the marble you walk into in MAP02. No `MARBFACE` rose: a picture on one long facade line would need it split. |

## Secrets

1. **Stores** (barbican's east tower): a 64-wide panel in the passage's east wall shifted off the `STONE` pattern (`SECRET_HINT`), facing the tower door. Reward: green armor, a box of shells.
2. **Alms cell** (almshouse north wall): the easternmost of four cell doors, shifted off the wall pattern (`SECRET_HINT`), the one the trap doesn't open. Reward: chainsaw, medikit. It was to hold a backpack; tmoney ruled out a backpack on MAP01.
3. **Postern** (in the moat, behind the apse): a cleft in the north bank lit 240 against the moat's 160, the brightest spot under the walls. Reward: soulsphere.

## Targets

Measured by the build (DOOM II medians in brackets).

| Target | Build | Where it comes from |
|---|---|---|
| Distinct floor heights ≥ 15 [23] | 28 | Moat -96, postern -80, water stairs, town 0, garden 0, ward 16, gate 24, terraces 40/64/88, parvis 104, porch 120, doors 128, tower flights 16 to 176, landings 64/128, platform 192, parapet and gate towers 224, curtain and screen 160, palace 104, palace stair 38/60/82. |
| Secrets ≥ 2 [4] | 3 | Stores, alms cell, postern. |
| Light-effect sectors ≥ 3 [9] | 4 | Almshouse lamps (flicker, 2), the porch and the palace door's recess (flicker). |
| Deaf share (UV) ≥ 0.2 [0.42] | 0.43 | The quay, passage, palace and hell knight are deaf; the tower, gate, ward and trap monsters aren't. |
| Most-used wall texture 0.2–0.45 [0.3] | 0.35 | `STONE`: curtain, towers, gatehouse, screen. |
| Rule-2 seams with a border ≥ 0.5 [0.31] | 0.47 | `SUPPORT3` recesses at every door, pilasters where two materials meet in one wall. Just under the target since the almshouse's east door: its recess and the roofed step outside it add material changes without trim. |
| Off-axis share ≥ 0.11 [0.23] | 0.21 | The moat's chamfered octagon and north taper, the island's chamfered corners, the skewed houses, the chevron terraces, the porch, the apse arc. |
| Axis-aligned share of rooms ≥ 128×128 ≤ 0.5 [0.39] | 0.48 | The tower's flights, passage, gate, almshouse and water stairs are boxes. |
| Lowest ammo ratio near the route (UV) ≥ 1.2 [0.65] | 1.86 | Shotgun and shells on the quay, chaingun on the platform, shells inside the gate, at the almshouse's entrance and a box by its east door for the hell knight. |
| Nearest monster to the start ≥ 300 | 342 | A tower zombieman, behind the barbican's wall. |

Misses, left as they are:

- **Excursion share 0.48** (IQR to 0.35): the moat ring is kept at 288 everywhere (tmoney), and the whole ring, the garden and the postern count as one excursion.
- **Whole-map symmetry 0.93** (median 0.54, the research's line 0.65): a square island in an octagonal moat on the axis of the cathedral is symmetric by concept. The tower against the stores, the palace and almshouse against the garden, and the cut south-east corner of the town are what breaks it.
- **37 monsters on UV** (median 112) at 268 HP per million units² (median 1,985): an opener with a quiet moat a third of its floor. 14 / 26 / 37 on easy / HMP / UV.
- **Health 67 per 1000 monster HP** (IQR to 60): the soulsphere and berserk are off the route; the route affords 49.

## Build risks

- **Drawbridge**: the bridge sector is a 256-high block across the moat, lowered by `S1_FLOOR_HIGHEST` (102) to its highest neighbour. Its neighbours are only the passage (0), the moat (-96) and the inner gate (24), so it stops at 24. Normal speed takes 7 s to drop 232. The gate towers touch it only at their corners, or it would stop at 224.
- **Sky heights** (found in the build): a sky sector seen past a nearer one with a higher sky ceiling is drawn over by the nearer sky, so sky ceilings rise toward the cathedral: town, moat, curtain, ward and garden 256; screen, divider, forecourt, porch and the cathedral 640. Walls between two open-sky areas are raised floors with sky above (curtain 160, screen 160, divider 160): a void wall there would rise to the sky ceiling. Roofed buildings that face the forecourt get a closed block with a sky ceiling at their front (the palace's `westwall`, 256), so they read as a wall that high with sky above; a door through it has a recess with a sky ceiling at the same height.
- **Open edges**: the parapet (224 over a 192 platform) is meant to be seen over, not climbed; the curtain walk (160 over the ward's 16) is a wall from below, with no monsters on it (they couldn't get down to be killed).
- **The moat**: no damage, its walls 96+ high; the water stairs are its only way out, and the reach check sees it isn't a softlock.
- **Sound**: shots on the quay stay out of the tower (its parapet) and off the island (the curtain, gate towers and breach) until the bridge is down; the screen and divider keep the ward's fights from the hell knight. Checked with `scripts/tools/wake.py` from the start, the ward and the palace.
- **Exit door**: `S1_EXIT` on the recessed `BIGDOOR6` face, like Cursed Altar's porch door from the other side; the recess backs onto a void notch in the cathedral, so its back wall is one-sided. The `EXITSIGN` is inlaid over the doors (tmoney): a 64-wide, 8-deep notch cut into the top of the recess under a 16-high lintel, the sign on its back wall at x offset 48. The letters fill the texture's left 32 columns, so the offset wraps 16 columns of blank plate to each side and centres the word. A 32-wide line showing only the letters would fail the build's picture-fit check.

### Playtest (2026-12-02)

**Shortened** after tmoney played it and found it too long next to Entryway (DOOM II MAP01): the palace came off the route (the almshouse's east door goes straight onto the terraces) and the drop off the winch platform replaced walking back down the tower. The figures below are after that change.

- **Wiring**: 20 checks, 0 fails (`levels/playtests/moated_close.playtest`): the bridge standing then lowered, the drop into the passage mouth, the stores, cell and postern secrets, the cells opening, the almshouse's east door, the palace by its east door, the gate sill sinking, the exit.
- **Resource curve** (UV, pistol start): thorough 2.80 / 3.12, detour 1.86 / 2.61 on the two legs (winch, exit); 87 health left at the exit on the detour curve. No warnings. The build's critical path still runs through the palace (5,900 units, from 7,204): it measures between sector centroids, and the terraces are long chevrons whose centroids are 600 from the almshouse's door. Walked, the almshouse door is the shorter way, and it's the one the explorer and the fight bot take.
- **Explore runs**, seeds 1-3: exits at 1:27, 1:50 and 1:26 (before the cut 2:01, 1:42, 1:44; Entryway on the same explorer: 1:21, 1:19, 1:21), seeing 83-87% of the map. Recurring stretch: before the winch (0:54-1:03 on seeds 2 and 3), half of it in the moat. Intended: the quay opens straight onto the water and the moat walk is the map's excursion; the way back is the water stairs beside the start.
- **Fight runs**, seeds 1-3, scripted through the optional garden, moat and palace: 0, 0 and 2 deaths. Seed 3's two (one `stuck`, one combat) are at the passage mouth and the ward entrance just after the drop: the ward's demons come over the bridge while the bot stands in the mouth, and it doesn't retreat down the passage (its known weak spot); before the cut, seed 2 died once at the inner gate in the same fight. Two script checks fail in fight mode only: on seed 2 the bot crossed the terraces' sill trigger while fighting the hell knight, and on seed 3 a cell monster stood in front of the secret cell's door. Kills 31, 32, 34 of 37 (the bot leaves the east quay, off its scripted path); 35-79 bullets and 48-50 shells left.

## Concepts considered

Pitched with the atlas for the cathedral close; tmoney picked the moat.

- **The Circuit** (ring-around-core): the cathedral a solid block in the middle of the walled close, worked right round its flanks from the gatehouse behind the apse to the west front last. After MAP16, MAP19 and E2M1.
- **The Processional Way** (ascent): from the town gate up switchback terraces past the outbuildings to the forecourt, the west front shown from the bottom. After FTH666 MAP15 and BAUHAUS MAP02. Too close to Cursed Altar's axis and Nukage Outskirts' climb.
- **The Moated Close** (crossing): chosen.
- **The Green** (open): one lawn with free-standing outbuildings in key order. Wakes all at once; long hitscan sightlines.
- **The Lanes** (multi-loop): alleys and walled gardens between the outbuildings, the spire glimpsed at each junction.
