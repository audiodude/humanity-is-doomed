---
name: doom-test
description: Playtest a DOOM II level in this repo: the build's static balance curve, then ViZDoom route script, wiring run, combat-bot balance runs, explore runs checked against the user's own play for where players get lost, screenshots. Use after building or changing a map, or when asked whether a map works, is balanced, or is easy to find the way through.
---

Prove the map plays: the intended route works end to end, and a fight through it is survivable with the health and ammo the map provides. The map comes from `doom-build`; its design doc (`levels/designs/<module>.md`) says what the route is.

Balance is answered first from the map itself: `build()` prints a resource curve and exposure warnings along the route (`levels/balance.py`, design and calibration in `docs/balance-metrics.md`), deterministic and in seconds. The fight bot confirms it; it is a weaker player than a person, so where it and the curve disagree, the curve wins unless the footage shows a real map problem.

The runner is `scripts/tools/playtest.py`; its docstring is the script language and option reference, and `docs/builder.md` "Playtests" shows the commands. ViZDoom comes from `uv run -q --with vizdoom`, never system Python. Run headless (no `--watch`).

## 1. Route script

Write `levels/playtests/<module>.playtest`: the doc's route as `walk`/`open`/`use` steps, with an `expect` after every trigger checking the floor or ceiling it moves, item and secret checks, a `look` + `shot NAME` at the start, each set piece and the exit, and a comment block per section of the route (the fight report uses those as section names).

Done when every door, switch, lift, key, trap trigger and secret on the doc's route, and the exit, has a step and a check, and each place the doc promises a view has a `shot`.

## 2. Wiring run

```sh
uv run -q --with vizdoom scripts/tools/playtest.py <module> --shots /tmp/playtest-shots/<module>
```

Run against the scratch WAD while the map is changing. Fix the map for real failures; fix the script only for script mistakes (an `expect` taken before a slow floor finished).

The runner plays with ZDoom's strict Doom compatibility, so vanilla rules apply: lines are used from their front side only, pressing use stops at the first line with any action (a walk-over trigger just in front of a door or switch blocks it: a map bug, move the trigger), and monsters are infinitely tall.

Done when it reports 0 fails.

## 3. Look

Read every screenshot the run wrote. Check what the doc promises a player sees (the reveal, a goal visible across a gap) actually shows, and nothing looks broken: missing textures, bleeding sectors, a room lit like a corridor. Check the walls look like the doc's materials table: each area reads as one place, and where two materials meet in view there is a trim or a reason. A wall that looks picked at random goes back to `doom-build`.

## 4. Static balance

Build the map (the `doom-build` command) and read what it prints after the measurement table. Both need `DOOM2_WAD` set (from `.env`; a fresh worktree has none, so `set -a; . <main checkout>/.env; set +a`): without it the build skips them with a warning.

- **Resource curve**, one row per leg of the critical path (start → each required key or trigger → exit), at UV, pistol start, ammo counted as damage. Columns: path length, engaged monster HP, then `ammo left` and `ratio` (cumulative supply / engaged HP) on two curves, then `health` and the leg's long-range hitscan.
  - *thorough*: every reachable item, secrets and side rooms included. Negative `ammo left` (`!! short even taking everything`) means fights the map's items can't pay for.
  - *detour* (D=1024): only items within a 1024-unit round trip off the path, no secrets. This is the normal player. On our maps `!! detour` marks a leg whose ratio is below 1.2: the curve counts every shot as a hit, so a player who misses runs dry near 1 (Cursed Altar starved a person twice on UV at 0.85; the bot played through). Imported maps are flagged only below the id maps' 10th percentile (0.147 DOOM II, 0.402 Ultimate).
  - *health*: health left if fights cost what the median id map's route affords (17.3 per 1000 HP).
- **Side rooms**: monsters never engaged by the route, with their HP and the ammo and health there. Listed, not warned; id's maps often have closets that cost more than they hold.
- **Traps**: each trigger on the route, the HP it releases against ammo carried then (an optimistic figure), the nearest monster's distance, and `no way back` when the retreat is gone.
- **Switches**: each switch or shootable line that changes the map, `required` or `optional`, and whether what it moves is `seen` from where the player stands to use it, `heard` (within 1200, vanilla's sound cutoff), or `NEITHER`. Hidden but heard is normal: a fifth of id's required switches are, nearly half in E1. Only 4 of id's 132 required switches are out of earshot too.
- **Excursions**: each stretch of optional floor 512+ walking units off the critical path covering 2%+ of the floor (damaging floor and the sectors the route crosses left out), with its share of the floor, how far off the route it reaches, its UV monsters and its weapons, powerups and armor. `none` means the optional space is closets and pools beside the route. Listed, not warned. Judge them against the design doc's Excursions choice: on a map that chose none, `none` and a `below` flag in the measurement table are what was meant. On a map that planned some, check that each planned one is listed, and that nothing large and unplanned is (often a route that runs a different way than the doc says).
- **Warnings**: short on either curve, long-range hitscan above the id maps' 90th percentile (88.4/s DOOM II, 46/s Ultimate), a trap releasing more HP than the ammo in hand, a start under fire (a monster that can shoot the start and faces it, or stands within 64 of it), a required switch that moves something out of sight and out of earshot.
- Four measures join the measurement table with id's quartiles: lowest detour ratio, lowest thorough ammo left / HP, hitscan peak, health per 1000 HP the route affords.

Nothing here is an error: a quarter of the DOOM II maps run short on the thorough curve and 9 of 32 have a start under fire. Judge each warning against the doc's targets and the map's intent. Fix starvation near the route with pickups on the way, not ammo in a side room; fix sniping with cover or by moving the hitscanner within 768; fix a start under fire by turning the monster, adding a wall or moving it to a higher skill; fix an unseen, unheard switch with a window onto what it moves, by moving the two closer, or by showing the change on the way back (a lit doorway, monsters coming out of it).

Done when every warning is fixed or written into the doc's Targets section with why it stays, and the detour curve's low point is no lower than the doc's ammo target allows. Read the curve again after any change to the route, the sound zones or monster placement, not only after changing pickups: moving where monsters engage moves their HP between legs.

## 5. Fight runs

Run `--fight` on seeds 1, 2 and 3 (`--seed N`); they're independent, so run them in parallel. The bot plays UV (`--skill 4`) unless told otherwise, so skill-specific changes need a run at that skill. A fight always finishes: a step the bot gets stuck on, or 3 deaths within 128 units and 30 s (a loop), is listed as skipped and the bot is warped to where the step was going, and `--max-time` (default 15 game minutes) caps the run. Exit status 1 means it hit the cap; deaths and skipped steps are in the report, not the exit status.

Read each report: per-section time, kills, damage, deaths, health, ammo fired; the death list with times and labels; the skipped steps; ammo left. Each death is labelled when it happens:

| Label | Means | Usually |
|---|---|---|
| `starved` | no ammo for any weapon but the pistol | map if the curve's detour ratio for that part of the route is low; bot waste if it had ammo to spare there |
| `stuck` | moved under 32 units in the 2 s before | bot |
| `hazard` | on a damaging floor | bot |
| `unseen` | no monster on screen in the last second | map: an ambush the player can't see |
| `combat` | anything else | read the numbers and the footage |

Script sections don't map onto curve legs automatically: match a `starved` death's place to the leg whose path covers it by hand.

For each place deaths cluster, and each skipped step, decide **map** or **bot**, from the labels and the curve first, and from the footage when they don't settle it:

```sh
uv run -q --with vizdoom scripts/tools/playtest.py <module> --replay --seed N --video /tmp/<module>-seedN.mp4
```

Then extract frames around the death times (`ffmpeg -ss M:SS -i … -frames:v 1 out.png`) and read them.

- **Map** problems: out of ammo before a fight ends (and the curve agrees), a start under fire, a trap with no way to fight back, a fall with no way out, an unseen ambush, sniping across a gap. Fix them in the map (pickups, monster placement, deaf flags, railings, cover), then rebuild and re-read the curve and re-run the wiring run.
- **Bot** problems, the bot's known weak spots: it uses lifts only at scripted `use` steps, so foraging detours back down a lift strand it; it still wanders into damaging floor, though it no longer stops there to fight; it never retreats out of a line of fire, so a crossfire it walks into kills it again and again (a run of deaths a second or two apart in one spot); it fires at monsters it can't reach (it gives up after 5 s; no shells past 512 units, no bullets past 768, and past that only heavies). A `teleport` in the script that drops it among live monsters makes the same cluster. Stuck steps and loops no longer block the run, so leave the script alone unless they skip so much of the route that a section goes untested; then add a waypoint or a `wait`, never reshape the map for the bot.

Done when all three seeds have been run and read, every death cluster and skipped step is classified, every map problem is fixed or written down with why it stays, and the wiring run still passes.

## 6. Explore runs and the user's play

The explorer (`--explore`) finds its own way knowing only what it has seen, with monsters removed and god mode on, so it measures finding the way, not fighting. Its stalls are **hints**: on the user's blind plays (without monsters) it predicted about half the places they got lost, and about two in three of its recurring stalls were places they stalled too ([docs/explorer-plan.md](../../../docs/explorer-plan.md)). The user plays every map, with monsters, for a real feel of it. Their play says where a player got lost; the seeds say which of those **spots** other players likely share, and where else to look.

1. **Their play first,** before they see any explore output, so the bot's stalls don't steer it. Ask as soon as the wiring run passes, so they play while the other sections run, in a bold block, and wait until they say they've played:

   **Play the map, pressing L whenever you feel lost and K to stop: `uv run --with vizdoom scripts/tools/playtest.py <module> --play --buddha` (monsters on, and you can't die; `--monsters` instead for real deaths)**

   The play is the newest folder in `~/.local/share/playtest/plays/` whose `meta.json` has `"module": "<module>"`. Its `report.txt` is their timeline; with `--buddha`, each `down` line is where their health hit 1, a death in a real play.

2. **Compare.** It runs seeds 1, 2 and 3 on the play's copy of the map and writes `compare-<commit>/` into the play folder: each seed's explore report (`seedN.txt`) and `report.txt`.

   ```sh
   uv run -q --with vizdoom scripts/tools/compare.py ~/.local/share/playtest/plays/<folder>
   ```

   Read each seed's report: the timeline (keys, switches with what they moved, doors, exit; also `teleport`, `lift`, `shot`, `switch ... again`, `search` and `found`, which aren't progress), walked distance against the critical path, how much of the map it saw, and the longest stretches with no key, switch, locked door or exit, with the sectors it spent them in. A stretch in the same sectors on every seed is a recurring stall, and its usual causes are a way on out of sight, a switch whose effect is far off and unseen, or a goal that looks reachable and isn't. A `search` inside it means the bot ran out of ideas and started pressing walls; a `found` there is a secret door or hidden switch the route depends on. A stretch on one seed only is the seed's order. `NO EXIT ... nothing left it knows to try` on a map without a `bossaction` gate means the way on needs something the explorer can't find (a running jump, a gun line or barrel with no switch texture, a timed door or lift it's too slow for) or a bot weakness.

3. **Sort the spots** in `report.txt`. With monsters, a stretch with no progress is often a fight; an L press is the user saying they were lost.
   - **Shared** ("where you and the seeds agree"): a lost stretch or stall of theirs that two or more seeds stalled in, in the same phase and place. The seeds don't fight, so a shared stall is searching too. The strongest sign: most players search there.
   - **Theirs only**: their lost stretches the seeds missed, and lures (30 s or more where no seed went). They happened to a player; the seeds' silence says nothing about the map. Their stalls with no L press that the seeds missed are usually fights.
   - **Bot only**: recurring stalls they didn't have, and bot traps. Render the seed's run from the play's copy of the map (its recording is filed under that path: `uv run -q --with vizdoom scripts/tools/playtest.py <folder>/<WAD in meta.json "wads"> <MAP> --replay --explore --seed N --video /tmp/<module>-explore-N.mp4`, then frames with `ffmpeg -ss M:SS`) and call each **map** (another player could stall there) or **bot** (a weak spot in the explorer).

   When the report and the seeds' timelines don't make a spot's cause plain (a stall that may be a fight or a search, a lost stretch with no clear way on), ask the user what they were doing there, all such spots in one form.

4. **Their downs** (and deaths, on a `--monsters` play) are a real player's, where the fight bot is a weaker one: set them beside section 5's death clusters and revisit those map/bot calls with them. A down where the fight bot never died is still a place to look at.

A spot is a description, not a defect. Some searching is part of DOOM, and side areas and lures that pull players off the route add fun and dimension; a map with no wrong turns is one strangely shaped corridor. Report each spot with its likely cause and leave the call to the designer. Change the map only when the spot is unintended *and* unfair: the way on gives no cue at all, a switch's effect can't be seen or heard, or a goal looks reachable and isn't. Then the fix is a cue (a window or sightline onto what a switch moves, light or a texture on the way on, the key or exit visible from where the player stalls), not a shorter or more linear map. After a fix, run `--explore` on seeds 1, 2 and 3 on the module again; the user's next play is the real check.

If the user can't play yet, run `--explore` on seeds 1, 2 and 3 in parallel (`uv run -q --with vizdoom scripts/tools/playtest.py <module> --explore --seed N`), read them as in step 2, keep their recurring stalls for after the play, and report the play as the step left.

Done when their play is compared, every shared and theirs-only spot is written into the doc's Targets section as intended (and why) or fixed with a cue, every bot-only stall has a map or bot call from its rendered run, and their downs are weighed in section 5's calls.

## 7. Report

The wiring result (checks, fails), the curve's low points (lowest detour ratio and the leg, any leg short on the thorough curve, health at the exit) and every static warning with its fix or reason, each seed's totals (kills, deaths by label, skipped steps, ammo left), the death clusters with their map/bot call, the user's downs, each explore seed's exit time and walked/critical-path ratio, the spots (shared, theirs only, bot only) each with its call, the doc targets the map misses, and what a human should look at in dsda-doom: vanilla rendering, and whether it's fun, which none of this measures.
