# Sources

What each source gave `SKILL.md`. The ~30° vertical half-view is derived, not sourced: atan(100/160) at full screen (atan(84/160) with the status bar) for vanilla's 160-pixel projection.

## Doom facts (Doom Wiki)

- **Player**. https://doomwiki.org/wiki/Player
  View height 41 ("around the height of the chest"), radius 16, height 56, running speed 583.33 units a second (walking 291.66, straferunning 747).
- **Monster behavior**. https://doomwiki.org/wiki/Monster_behavior
  Idle monsters see in a 180° cone; any monster wakes when the player comes within 64; the ambush flag keeps a monster that heard a shot in place until it has line of sight, in any direction; first attack at least 8 tics after waking by sight or sound, none when woken by damage; 24-unit step limit; arch-viles target within 896.
- **Sound propagation**. https://doomwiki.org/wiki/Sound_propagation
  Sound floods sectors through two-sided lines with an open gap (closed doors and lifts block it), stops at the second sound-blocking line, never clears; monsters arriving in a sector a shot has reached (teleported, spawned, resurrected) wake at once.
- **John Romero, design rules**. https://doomwiki.org/wiki/John_Romero
  The eight rules. Already covered in depth by `research/REPORT.md`, which this skill points at.

## Design writing

- **IronEqual (Niels), "Practical guide on first person level design"**, 2017. https://medium.com/ironequal/practical-guide-on-first-person-level-design-e187e45c744c
  The starting point. Constraints before design ("rock-hard" guidelines that free the rest); design for this game's mechanics; verticality, landmarks, focal points, cover vs occlusion; world coherence and design coherence (the red-barrel code); choices as binary forks to one place, and a single line in a chase; flow without snags; rhythm; choke points; mental mapping; cut the noise; don't try to do everything.
- **Grymmoire and Ghastly, "Monster Placement"** (essay, with Skillsaw, Mechadon and Vader), Doomworld, 2015. https://www.doomworld.com/forum/topic/73964-essayarticle-monster-placement/
  Placement types (standing, turret, roaming, ambush); encounter purposes (waste, challenge, punish, kill) on a lethality vs resource-drain scale; vary ambush triggers; closets that open new space; multi-wave arenas that change the space (MAP07 vs Simplicity MAP07); asymmetric placement; monster/weapon tier matching; the ambush flag and two-line sound blocking.
- **Doomworld, "What makes good monster placement and encounters?"**, 2020. https://www.doomworld.com/forum/topic/118825-what-makes-good-monster-placement-and-encounters/
  Stabbey's summary of the essay; time pressure (pain elementals, arch-viles) forces engagement; boring fights come from too much room, a bottleneck to camp, or self-infighting mixes; turrets whose attacks are easy to dodge do nothing.
- **Doomworld, "Good enemy placement?"**, 2021. https://www.doomworld.com/forum/topic/126253-good-enemy-placement/
  Build each space with a player interaction in mind; geometry changes when a fight needs them; empty spaces are fine with a job; scenarios over individual placements; pincering the player away from cover; sound propagation and sightlines in interconnected areas.
- **Doomworld, "How do you design fights?"**, 2022. https://www.doomworld.com/forum/topic/128103-how-do-you-design-fights/
  "Geometry dictates gameplay"; set-piece checklists (priority targets, several directions, height, a time limit, a restriction, a stage change); push and pull (hitscanners pull, heavies push, items lure, arch-viles hold the player still); team encounters; lesser-evil forks; infighting tuned by confinement and perched turrets.
- **Not Jabba, "The Roots of Doom Mapping", chapter 1**, Doomworld, 2019. https://www.doomworld.com/25years/the-roots-of-doom-mapping/chapter01/
  Romero's open action vs Petersen's dread; ambushes that stop the player fighting from the doorway; Doom II's abstraction, rooms built for their combat idea.
- **Level Design Book** (Robert Yang, Jasper Oprel and others). https://book.leveldesignbook.com
  - Composition: spatial hierarchy by height, spread, orientation and shape; landmarks must be relevant to function; sightlines, vista, approach; leading lines distrusted.
  - Wayfinding: Lynch's paths, edges, districts, nodes, landmarks; players don't look up unless drawn, look where they move, notice contrast.
  - Encounter: footholds (player ambushes, enemies ambush, vista with one-way entrance); enemy palette by number of types.
  - Pacing: beats, pulse, accent, rest, syncopation; teach, test, twist; intensity plots; quiet starts.
  - Gates: show the lock before the key, remind of the lock at the key, shortcuts.
  - Circulation: primary vs secondary circulation read from width and door size.
  - Doom metrics and Classic Combat: 128 corridors, 16×64 steps, leashing ranged monsters on raised ledges, Linguica's awareness axes.
- **Kenneth Hullett and Jim Whitehead, "Design Patterns in FPS Levels"**, FDG 2010. https://users.soe.ucsc.edu/~ejw/papers/hullett-fps-fdg2010.pdf
  Pattern vocabulary (sniper location, gallery, choke point, arena, stronghold, split level, hidden area, flanking route) with their pace and tension effects; the Medical Pavilion reading of a rhythm established, broken by a different arena, and re-established.
- **JP LeBreton, "Coelacanth: Lessons from Doom"**, 2010. https://jplebreton.com/old_blog/2010-02-28_doom/
  Maneuverability as defence; a varied bestiary combined with architecture; abstraction that lets level design serve gameplay.
- **eevee, "You should make a Doom level, part 2: design"**, 2015. https://eev.ee/blog/2015/12/30/you-should-make-a-doom-level-part-2/
  Romero's rules as contrast management; Doom is abstract, hint at a place; MAP01's opening view composed toward the route; don't show a whole room at once; switches as visible goals; a start that looks like an arrival; exits that continue into the next map.
- **Michel Sabbagh, "The Devil's in the Details: analyzing Doom's design elements and nuances"**, Game Developer, 2016. https://www.gamedeveloper.com/design/the-devil-s-in-the-details-analyzing-doom-s-design-elements-and-nuances
  Doom 2016's interconnected, multi-level layouts with several routes; effort to reach a secret matched to its reward.

The Doom Wiki's "The Roots of Doom Mapping" summary page was read and added nothing beyond the chapter itself and `REPORT.md`.
