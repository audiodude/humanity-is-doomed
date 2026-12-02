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
7. **Outer ward**. The open yard inside the south curtain, floor 16, grass, sky, light 176; about 2500 x 600 with chamfered corners. To the north the **screen**: a 160 wall with two barred windows and a 72 sill in the middle, and over it the terraces, the porch and the doors. To the east the palace's south wing closes it off. The way on is the almshouse door at the west end of its north side. Fight: 3 demons (2 on easy) and 4 imps (2 on HMP, none on easy).
8. **Almshouse**. A long low brick hall, `x -1248..-736, y 144..304`, floor 16, ceiling 144, light 96 with two flickering lamp strips, entered from the ward at its **west** end (`d_alms` at x -1088). Along its north wall, west to east: the secret cell (shifted panel), three **alms cells**, and the door and stair (38, 60, 82) up to the canons' garden; the way out is the **east** door (use-once, `D1`), under a short porch onto the forecourt's west apron at 40. Walking east past the cells (W1 across the hall at x -980, between the middle and east cells) opens them: 5 monsters on UV (imps, a zombieman, a shotgunner, a demon), 3 on HMP, 2 on easy. tmoney had it mirrored so the cells open beside you as you head for the way out, not behind you at the door. Shells inside the entrance; a box of shells and a stimpack by the way out.
9. **Bishop's palace** (optional since 2026-12-02, when tmoney found the map too long next to Entryway; moved east the same day, because in the north-west its door was behind you as you came out of the almshouse facing the exit). The NE of the close, `x 384..1248, y 400..1184`, floor 104, ceiling 256, light 136, against the cathedral's east flank. A hall of two rows of octagonal pillars (pillar-field). Fight: a chaingunner (HMP, UV), 2 shotgunners (1 on easy), an imp, a demon (UV), deaf. Pickups: bullets, green armor, a box of shells. One way in: its door off the parvis's east side, level with the parvis at 104 (use-once, `D1`, so its fight stays in the palace), in a recess lit 224 and flickering with a green torch either side, in view across the forecourt from the almshouse's door. Its south wing, a closed block 256 high, walls off the ward's east end.
10. **Forecourt and porch.** The forecourt is 1344 wide (`x -672..672`). Three chevron terraces (40, 64, 88) rise from the screen to the **parvis** (104), with a flat 140-wide **apron** at 40 down each side (tmoney: the forecourt was cramped and its two ends should match), under the west front, and on it **Cursed Altar's porch** (its outline, floor 120, sky) with the red-torched `BIGDOOR6` in a 16-deep recess. You come out of the almshouse onto the terraces across from the **hell knight** (all skills, by the porch facing the great doors: vanilla monsters see only the half in front of them, so he can't see the ward through the screen's windows, and he isn't deaf, so he wakes at the first shot once the almshouse's east door is open; tmoney: he was waking during the ward fight) and 2 imps (HMP, UV). Crossing between the first and second terraces (a W1 line; the apron is part of the first) sinks the screen's sill to the ward's floor: the gate opened from its far side, a shortcut back to the ward for anything left behind. **Exit**: the great doors (`DR`) open on a small wood-panelled **vestibule** (`rect(-128,752,128,944)`, 128/256, `WOOD5`, candelabras) with an `SW1EXIT` switch in its far wall. tmoney asked for it: less realistic than doors that end the level, but where players expect an exit.

## Excursions

**A few that belong to the shape**: the moat, and the garden that drops into it. The map is about a building on an island seen from all round, and the moat is the "all round": the only place the cathedral shows its east end (the apse rising straight out of the water) and the island its outside. Expected excursion share about 0.35, at the top of the "few" range: the moat ring is about 4.0M of the map's 10M walkable units², and only its south arm by the bridge is within 512 of the route. If the build reads it as too much empty water, narrow the moat's sides and north arm to 224 (about -0.9M) and keep the 288 south arm the bridge spans.

- **The canons' garden** (the palace's old plot in the north-west, up the stair at the almshouse's west end; it was east of the ward until the palace moved there). Carries the theme further: the precinct's walled garden, grass and trees against the cathedral's west flank, at 104. Fight: 2 demons (HMP, UV) and an imp. Reward: berserk, medikit. On its west side a **breach** in the curtain is an open drop of 200 into the moat. Way back: the stair.
- **The moat**. Shows the landmark from a side the route doesn't: the apse curving up out of the water, and the curtain from below. Water at -96, light 112 under the walls; the moat walls are 96 to 256 high, so the only ways out are the two **water stairs** up to the town quays (3 steps of 24) on either side of the barbican. Ways in: the breach, falling off the drawbridge, or walking down the water stairs. Reward: the postern secret behind the apse (soulsphere). Way back: the water stairs to the quay, then over the bridge. No monsters: it's the quiet walk round the building you'll come back to.

## Sketch

Drawn by `python3 scripts/tools/sketch.py levels/designs/moated_close.md` (`levels/designs/moated_close.svg`): no crossings; off-axis share of line length 0.21; 16 of 35 larger spaces axis-aligned (0.46: the tower's flights, the passage, gatehouse, almshouse, water stairs, postern). The moat is drawn whole and the island's spaces over it; in the build the island's outline is one hole in the moat, and the gaps inside it between buildings are void (walls). The cathedral is drawn as a solid block (640/640). The tower's flights are drawn one space per flight (3 steps each in the build); the forecourt terraces are drawn as the build will make them. Cell closets, pillars and trees are only in the build.

Since 2026-12-02 the block below is generated from the built module (every sector's outer loops, one row each), so the drawing is the map as built: the palace east, the garden west, the apron, the tower drop and the exit vestibule. The plan as first approved is in git history (commit 474d345 and before).

```sketch
# name        floor/ceil  tags        : outline (map units), generated from levels/moated_close.py
town          0/256       sky         : -1632,-448 -1632,-512 -1632,-1600 1152,-1600 1632,-1088 1632,-512 1632,-448 1216,-864 1088,-864 1088,-928 1088,-992 1088,-1056 960,-1056 960,-992 960,-928 960,-864 672,-864 672,-1376 64,-1376 -64,-1376 -672,-1376 -672,-864 -960,-864 -960,-928 -960,-992 -960,-1056 -1088,-1056 -1088,-992 -1088,-928 -1088,-864 -1216,-864
house1        160/160       sky         : -1568,-1536 -1248,-1536 -1312,-1344 -1568,-1280
house2        160/160       sky         : -1024,-1568 -768,-1568 -832,-1440 -1056,-1488
house3        160/160       sky         : 704,-1568 960,-1568 992,-1488 768,-1440
wsw1          -72/256       sky         : -1088,-928 -960,-928 -960,-864 -1088,-864
wsw2          -48/256       sky         : -1088,-992 -960,-992 -960,-928 -1088,-928
wsw3          -24/256       sky         : -1088,-1056 -960,-1056 -960,-992 -1088,-992
wse1          -72/256       sky         : 960,-928 1088,-928 1088,-864 960,-864
wse2          -48/256       sky         : 960,-992 1088,-992 1088,-928 960,-928
wse3          -24/256       sky         : 960,-1056 1088,-1056 1088,-992 960,-992
moat          -96/256       liquid sky  : -64,-864 -112,-864 -576,-864 -672,-864 -960,-864 -1088,-864 -1216,-864 -1632,-448 -1632,1152 -896,2336 -64,2336 64,2336 896,2336 1632,1152 1632,-448 1216,-864 1088,-864 960,-864 672,-864 96,-864 64,-864 64,-576 192,-576 1088,-576 1344,-320 1344,640 1344,768 1344,1024 1088,1280 384,1280 384,1664 355,1811 272,1936 147,2019 0,2048 -147,2019 -272,1936 -355,1811 -384,1664 -384,1280 -1088,1280 -1344,1024 -1344,768 -1344,640 -1344,-320 -1088,-576 -192,-576 -64,-576
postern       -80/256       sky secret  : -64,2336 64,2336 64,2464 -64,2464
passage       0/128                   : -64,-1376 64,-1376 64,-1184 64,-1056 64,-960 -64,-960 -64,-1216 -64,-1344
mouth         0/256       sky         : -64,-960 64,-960 64,-864 -64,-864 -64,-896
d_tower_alcove 0/128                   : -80,-1344 -64,-1344 -64,-1216 -80,-1216
d_tower       0/0         door        : -96,-1344 -80,-1344 -80,-1216 -96,-1216
d_tower_far   0/128                   : -112,-1344 -96,-1344 -96,-1216 -112,-1216
w_landing     0/384       sky         : -272,-1360 -112,-1360 -112,-1344 -112,-1216 -112,-1200 -272,-1200
wf11          16/384       sky         : -320,-1360 -272,-1360 -272,-1200 -320,-1200
wf12          32/384       sky         : -368,-1360 -320,-1360 -320,-1200 -368,-1200
wf13          48/384       sky         : -416,-1360 -368,-1360 -368,-1200 -416,-1200
w_sw          64/384       sky         : -576,-1360 -416,-1360 -416,-1200 -576,-1200
wf21          80/384       sky         : -576,-1200 -416,-1200 -416,-1152 -576,-1152
wf22          96/384       sky         : -576,-1152 -416,-1152 -416,-1104 -576,-1104
wf23          112/384       sky         : -576,-1104 -416,-1104 -416,-1056 -576,-1056
w_nw          128/384       sky         : -576,-1056 -416,-1056 -416,-896 -576,-896
wf31          144/384       sky         : -416,-1056 -368,-1056 -368,-896 -416,-896
wf32          160/384       sky         : -368,-1056 -320,-1056 -320,-896 -368,-896
wf33          176/384       sky         : -320,-1056 -272,-1056 -272,-896 -320,-896
w_top         192/384       sky         : -272,-1056 -224,-1056 -160,-1056 -112,-1056 -112,-960 -112,-896 -272,-896
winch         192/320                   : -224,-1072 -160,-1072 -160,-1056 -224,-1056
spout         192/384       sky         : -112,-960 -64,-960 -64,-896 -112,-896
parapet       224/384       sky         : -576,-896 -416,-896 -368,-896 -320,-896 -272,-896 -112,-896 -64,-896 -64,-864 -112,-864 -576,-864
d_stores      0/0         door        : 64,-1184 80,-1184 80,-1056 64,-1056
stores        0/128       secret      : 80,-1344 576,-1344 640,-1280 640,-960 576,-896 80,-896 80,-1056 80,-1184
bridge        256/256       sky         : -64,-864 64,-864 64,-576 -64,-576
curtain_1     160/256       sky         : -192,-576 -1088,-576 -1344,-320 -1344,640 -1280,640 -1280,96 -1280,-288 -1056,-512 -192,-512
curtain_2     160/256       sky         : -1344,768 -1344,1024 -1088,1280 -384,1280 -384,1216 -1056,1216 -1280,992 -1280,768
curtain_3     160/256       sky         : 192,-576 192,-512 1056,-512 1280,-288 1280,96 1280,400 1280,640 1280,768 1280,992 1056,1216 384,1216 384,1280 1088,1280 1344,1024 1344,768 1344,640 1344,-320 1088,-576
gtw_w         224/256       sky         : -192,-576 -64,-576 -64,-448 -192,-448 -192,-512
gtw_e         224/256       sky         : 64,-576 192,-576 192,-512 192,-448 64,-448
gate          24/256       sky         : -64,-576 64,-576 64,-448 -64,-448
ward          16/256       sky         : -1056,-512 -192,-512 -192,-448 -64,-448 64,-448 192,-448 192,-512 1056,-512 1280,-288 1280,96 704,96 672,96 448,96 320,96 64,96 -64,96 -320,96 -448,96 -672,96 -704,96 -736,96 -1024,96 -1152,96 -1280,96 -1280,-288
screen_1      160/640       sky         : -672,96 -448,96 -448,128 -672,128
screen_2      160/640       sky         : -320,96 -64,96 -64,128 -320,128
screen_3      160/640       sky         : 64,96 320,96 320,128 64,128
screen_4      160/640       sky         : 448,96 672,96 672,128 448,128
win_w         16/640       sky         : -448,96 -320,96 -320,128 -448,128
win_e         16/640       sky         : 320,96 448,96 448,128 320,128
sill          72/640       sky         : -64,96 64,96 64,128 -64,128
d_alms_alcove 16/144                   : -1152,96 -1024,96 -1024,112 -1152,112
d_alms        16/16        door        : -1152,112 -1024,112 -1024,128 -1152,128
d_alms_far    16/144                   : -1152,128 -1024,128 -1024,144 -1152,144
almshouse     16/144                   : -1248,144 -1152,144 -1024,144 -736,144 -736,160 -736,288 -736,304 -760,304 -888,304 -904,304 -968,304 -992,304 -1056,304 -1080,304 -1144,304 -1168,304 -1232,304 -1248,304
alms_lamp1    16/144                   : -1200,160 -1168,160 -1168,288 -1200,288
alms_lamp2    16/144                   : -880,160 -848,160 -848,288 -880,288
d_cell1       16/16        door        : -968,304 -904,304 -904,320 -968,320
cell1         16/144                   : -976,320 -896,320 -896,416 -976,416
d_cell2       16/16        door        : -1056,304 -992,304 -992,320 -1056,320
cell2         16/144                   : -1064,320 -984,320 -984,416 -1064,416
d_cell3       16/16        door        : -1144,304 -1080,304 -1080,320 -1144,320
cell3         16/144                   : -1152,320 -1072,320 -1072,416 -1152,416
d_scell       16/16        door        : -1232,304 -1168,304 -1168,320 -1232,320
scell         16/144       secret      : -1240,320 -1160,320 -1160,416 -1240,416
d_stair_alcove 16/144                   : -888,304 -760,304 -760,320 -888,320
d_stair       16/16        door        : -888,320 -760,320 -760,336 -888,336
d_stair_far   16/144                   : -888,336 -760,336 -760,352 -888,352
ps1           38/256                   : -888,352 -760,352 -760,400 -888,400
ps2           60/256                   : -888,400 -760,400 -760,448 -888,448
ps3           82/256                   : -888,448 -760,448 -760,496 -888,496
d_forecourt_alcove 16/144                   : -736,160 -720,160 -720,288 -736,288
d_forecourt   16/16        door        : -720,160 -704,160 -704,288 -720,288
fc_landing    40/144       sky         : -704,160 -672,160 -672,288 -704,288
garden        104/256       sky         : -1248,448 -888,448 -888,496 -760,496 -760,448 -704,448 -704,608 -384,608 -384,1184 -1024,1184 -1248,960 -1248,768 -1248,640
breach        104/256       sky         : -1344,640 -1248,640 -1248,768 -1344,768
westwall_1    256/256       sky         : -704,96 -672,96 -672,128 -672,160 -704,160
westwall_2    256/256       sky         : -704,288 -672,288 -672,332 -672,576 -384,576 -384,608 -704,608 -704,448
palace        104/256                   : 736,400 1248,400 1248,960 1024,1184 384,1184 384,608 736,608 736,544 736,528
d_palace_in   104/232                   : 720,400 736,400 736,528 720,528
d_palace      104/104       door        : 704,400 720,400 720,528 704,528
d_palace_out  104/232       sky         : 672,400 704,400 704,528 672,528
eastwall_1    256/256       sky         : 672,96 704,96 1280,96 1280,400 1248,400 736,400 736,384 704,384 704,400 672,400 672,384 672,332 672,128
eastwall_2    256/256       sky         : 672,528 704,528 704,544 736,544 736,608 384,608 384,576 672,576 672,544
terrace1      40/640       sky         : -672,128 -448,128 -320,128 -64,128 64,128 320,128 448,128 672,128 672,332 532,332 532,268 532,204 0,288 -532,204 -532,268 -532,332 -672,332 -672,288 -672,160
terrace2      64/640       sky         : -532,204 0,288 532,204 532,268 0,352 -532,268
terrace3      88/640       sky         : -532,268 0,352 532,268 532,332 0,416 -532,332
parvis        104/640       sky         : -672,332 -532,332 0,416 532,332 672,332 672,384 672,400 672,528 672,544 672,576 384,576 352,576 192,576 96,448 -96,448 -192,576 -352,576 -384,576 -672,576
porch         120/640       sky         : -192,576 -96,448 96,448 192,576 192,704 64,704 64,688 -64,688 -64,704 -192,704
exit_recess   128/240                   : -64,704 -32,704 -32,712 32,712 32,704 64,704 64,720 -64,720
d_exit        128/128       door        : -64,720 64,720 64,736 -64,736
d_exit_far    128/240                   : -64,736 64,736 64,752 -64,752
vestibule     128/256                   : -128,752 128,752 128,944 -128,944
exit_switch   128/200                   : -16,944 16,944 16,952 -16,952
hood          128/256                   : -64,688 64,688 64,704 32,704 -32,704 -64,704
sign_inlay    128/256                   : -32,704 32,704 32,712 -32,712
cathedral     640/640       sky         : -384,576 -352,576 -192,576 -192,704 -64,704 -64,720 -160,720 -160,976 160,976 160,720 64,720 64,704 192,704 192,576 352,576 384,576 384,608 384,1184 384,1216 384,1280 384,1664 355,1811 272,1936 147,2019 0,2048 -147,2019 -272,1936 -355,1811 -384,1664 -384,1280 -384,1216 -384,1184 -384,608
* -832,-1216 start (facing north-east)
* -832,-1088 shotgun
* -192,-1048 winch switch: lowers the drawbridge
* -240,-960 chaingun
* -88,-928 drop off the platform into the passage mouth
* 400,-1120 stores secret: green armor, shells
* -980,224 W1 halfway down the hall: the alms cells open
* -1200,384 cell secret: chainsaw
* -720,224 almshouse east door onto the apron
* -992,1056 garden: berserk
* -1296,704 breach: drop into the moat
* 688,464 palace door (lit, green torches)
* 1120,1040 palace: green armor
* 0,232 W1: the gate sill sinks
* 320,448 hell knight
* 0,712 the great doors (EXIT sign over them)
* 0,940 exit switch
* 0,2400 postern secret: soulsphere
```

## Materials

| Area | Walls | Trim | Flats (floor / ceiling) | Reason |
|---|---|---|---|---|
| Curtain, barbican, towers, gatehouse, screen (base) | `STONE` | `SUPPORT3` round doors, the winch niche and wherever two materials meet in one wall | `FLAT5_4` / sky; passage and stores `FLAT1_1` / `CEIL3_5` | One grey ashlar for every fortification: the most-used wall texture (0.35). |
| Moat, water stairs, postern, the town's bank under the water | `STONE3` | `SUPPORT3` beside the drawbridge and where the bank meets the town's edge walls | `FWATER1` / sky; postern `FLOOR6_2` / sky | The wet foot of the walls: mossy block where the water reaches. |
| Drawbridge | `WOODMET1` on its faces and sides | | `FLOOR7_1` (planks) | Reads as a timber bridge standing up, then lying down. |
| Town quay and houses | `BSTONE2` town walls, `STUCCO1` houses; the barbican's town faces `STONE` | | `FLAT1_1` cobbles / sky | The town outside the walls: warmer stone than the close. |
| West tower | `STONE`; winch niche `WOOD5` | `SUPPORT3` round the tower door | treads `FLAT5_4` with `STONE` risers / sky | Part of the fortification; the winch is timber machinery. |
| Outer ward | `STONE` (the curtain's inner face), the almshouse's `BIGBRIK1` front, the palace wing's `GSTONE1` | `SUPPORT3` pilasters where the screen meets the buildings | `GRASS2` / sky | The close's open ground, inside the same walls. |
| Canons' garden | `GSTONE1`, the breach `STONE` | | `GRASS1` / sky | Walled in the palace's green stone: the garden of the close's buildings. |
| Almshouse | `BIGBRIK1`; cell doors `BIGBRIK2` | `SUPPORT3` recesses at its two doors | `FLAT5_2` / `CEIL1_1` | Humble brick, the poor's house; the cells' grey brick is the same family. |
| Bishop's palace, its front on the forecourt | `GSTONE1` | `SUPPORT3` recess inside its door and a `SUPPORT3` frame either side outside | `FLOOR7_2` / `CEIL5_2` | Green stone for the bishop: richer than the almshouse. |
| West front, forecourt, porch | `MARBLE1` (the cathedral's walls, the porch); `BIGDOOR6` and red torches, as in Cursed Altar | `SUPPORT3` at the front's two corners | terraces, parvis, porch `FLAT5_4` / sky | The church's own material, the marble you walk into in MAP02. No `MARBFACE` rose: a picture on one long facade line would need it split. |

## Secrets

1. **Stores** (barbican's east tower): a 64-wide panel in the passage's east wall shifted off the `STONE` pattern (`SECRET_HINT`), facing the tower door. Reward: green armor, a box of shells.
2. **Alms cell** (almshouse north wall): the easternmost of four cell doors, shifted off the wall pattern (`SECRET_HINT`), the one the trap doesn't open. Reward: chainsaw, medikit. It was to hold a backpack; tmoney ruled out a backpack on MAP01.
3. **Postern** (in the moat, behind the apse): a cleft in the north bank lit 240 against the moat's 160, the brightest spot under the walls. Reward: soulsphere.

## Targets

Measured by the build (DOOM II medians in brackets).

| Target | Build | Where it comes from |
|---|---|---|
| Distinct floor heights ≥ 15 [23] | 28 | Moat -96, postern -80, water stairs, town 0, ward 16, garden 104, gate 24, terraces 40/64/88, parvis 104, porch 120, doors 128, tower flights 16 to 176, landings 64/128, platform 192, parapet and gate towers 224, curtain and screen 160, palace 104, palace stair 38/60/82. |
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

- **Excursion share 0.52** (IQR to 0.35): the moat ring is kept at 288 everywhere (tmoney), and the whole ring, the garden and the postern count as one excursion; the palace is a second (6%).
- **Whole-map symmetry 0.93** (median 0.54, the research's line 0.65): a square island in an octagonal moat on the axis of the cathedral is symmetric by concept. The tower against the stores, the almshouse and garden against the palace, and the cut south-east corner of the town are what breaks it.
- **37 monsters on UV** (median 112) at 268 HP per million units² (median 1,985): an opener with a quiet moat a third of its floor. 14 / 26 / 37 on easy / HMP / UV.
- **Health 67 per 1000 monster HP** (IQR to 60): the soulsphere and berserk are off the route; the route affords 49.

## Build risks

- **Drawbridge**: the bridge sector is a 256-high block across the moat, lowered by `S1_FLOOR_HIGHEST` (102) to its highest neighbour. Its neighbours are only the passage (0), the moat (-96) and the inner gate (24), so it stops at 24. Normal speed takes 7 s to drop 232. The gate towers touch it only at their corners, or it would stop at 224.
- **Sky heights** (found in the build): a sky sector seen past a nearer one with a higher sky ceiling is drawn over by the nearer sky, so sky ceilings rise toward the cathedral: town, moat, curtain, ward and garden 256; screen, forecourt, porch and the cathedral 640. Walls between two open-sky areas are raised floors with sky above (curtain 160, screen 160): a void wall there would rise to the sky ceiling. Roofed buildings that face the forecourt get a closed block with a sky ceiling at their front (`westwall` and the palace's `eastwall`, 256; the east block stops 16 short of the door strip on each side, or the door's face would be put on its side edges), so they read as a wall that high with sky above; a door through it has a recess with a sky ceiling at the same height.
- **Open edges**: the parapet (224 over a 192 platform) is meant to be seen over, not climbed; the curtain walk (160 over the ward's 16) is a wall from below, with no monsters on it (they couldn't get down to be killed).
- **The moat**: no damage, its walls 96+ high; the water stairs are its only way out, and the reach check sees it isn't a softlock.
- **Sound**: shots on the quay stay out of the tower (its parapet) and off the island (the curtain, gate towers and breach) until the bridge is down; the screen keeps the ward's fights from the hell knight. Checked with `scripts/tools/wake.py` from the start, the ward and the palace.
- **Exit**: the doors are a `DR` `BIGDOOR6` door behind a 16-deep recess, with a 16-deep alcove 112 high on the far side so the face fits there too, then the vestibule and its `SW1EXIT` niche (32 x 72, 8 deep). The cathedral block has a void cut out round them, so the vestibule's walls are one-sided (walls shared with the closed block are two-sided, and a switch on one isn't found). The `EXITSIGN` is inlaid over the doors (tmoney): a 64-wide, 8-deep notch cut into the top of the recess under a 16-high lintel, the sign on its back wall at x offset 48. The letters fill the texture's left 32 columns, so the offset wraps 16 columns of blank plate to each side and centres the word. A 32-wide line showing only the letters would fail the build's picture-fit check.

### Playtest (2026-12-02)

**Stuck pinkie, a slab and two lines in the sky** (tmoney). A garden demon was placed half inside a tree, and the imp beside the other tree too: the thing check only compared monsters with each other, not with solid decorations; it does now (`SOLIDS` in `levels/doom2.py`). The almshouse door's notch had a solid ceiling at 144, so its upper face rose to the forecourt's sky at 640 as a green slab over the west front; it's open to the sky now. The 16-wide gaps either side of the palace door left two one-sided TRIM walls on the parvis drawing up to 640; the blocks now meet the outer recess, and the gaps are only beside the door itself.

**Cells open halfway down the hall** (tmoney: they opened as soon as he stepped in from the west). The trigger moved from the hall's threshold to a line across the hall at x -980, so they open beside you on your left as you walk east to the way out.

**Almshouse mirrored, forecourt widened** (tmoney). Entrance west, cells and garden stair along the north wall, way out east; the cells open as you step in. Forecourt 64 wider each side with 140-wide aprons at both ends; the palace door dropped from 128 to the parvis's 104. Wiring 21 checks, 0 fails. A shot just inside the almshouse wakes nothing else; one from the west apron wakes the hell knight, an imp on the parvis and one ward imp. Fight runs, seeds 1-3: 0, 2 and 0 deaths; seed 2's are in the almshouse's east doorway, fighting the hell knight from the door, where the bot doesn't step back into the hall (its known weak spot). Kills 32, 30, 32.


**Exit vestibule and health moved** (tmoney: an exit switch room behind the doors; too much health after the bridge, too little before). Health before the bridge, where there was none: a stimpack on the quay, a medikit and a stimpack on the tower's landings, a medikit on the winch platform (70). After it the ward's medikit, the garden's medikit and the parvis's stimpack went (60), leaving one stimpack by the almshouse's east door as the route's only health after the bridge, plus the secret cell's medikit, the garden's berserk and the soulsphere off the route. Wiring 20 checks, 0 fails. Detour curve: 100 health at the winch, 88 at the exit. Fight runs (scripted through every optional room) before the almshouse stimpack: 2, 0 and 0 deaths; seed 1's two (combat, then stuck) and seed 3's skipped step are in the almshouse on the way back from the garden, where the bot wanders into the open cells and stands in the crossfire, its known weak spot. The bot reaches the ward fight with 78-100 health and leaves it with 48-78.


**Palace and garden swapped** (tmoney: the green armor's room was behind you as you came out facing the exit). Wiring 20 checks, 0 fails; the palace door shows across the forecourt from the almshouse's door. Fight runs, seeds 1-3: 0 deaths each; kills 29, 30, 37; one fight-mode-only script failure (seed 2: a cell monster in front of the secret cell's door, as before). Explore runs: exits at 1:37, 1:51 and 1:51 (1:27, 1:50, 1:26 before), seeing 81% of the map: the explorer now tries the garden stair before the almshouse's east door. The wake check from the almshouse's door wakes only the forecourt (hell knight, two imps) and one ward imp. The figures below are from before the swap.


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
