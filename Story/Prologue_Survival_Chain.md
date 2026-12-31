# Prologue survival chain (owner's requests, 2026-12-21)

> **Read as a log (2026-12-26).** These are the owner's requests and what was built for each, in the order they came. The
> top reference is `01_Canon.md`; the order the player gets today is `P_ERIC` in `Content/Story/Quests.txt`; the scenes are
> in `Stage_One_Scenes.md`. Since this was written: the game is single player and only Eric is played; there is no gun in
> stage one (the first is Walter's pistol, JM1); there are no fish in the rain pool (rod and basket wait for stage two);
> the house is one imposed plan, and since 2026-12-29 it stands ready: a chained cabin with real
> tools, so the stone tools, the friction fire, the hand-made bow, the hide bag and the house building below are history; stage one ends at Haven's gate, after he has saved Mia.

Everything is done by hand in the world (carry with E, set down with E), with proper animations. The bag holds only
food, water, medicine and mask filters, never wood, stone or plants.

## Done or in progress (2026-12-21)
- Felling: axe-only, the trunk is cut into rounds. A round's thickness decides its split: thick = 4 firewood, thin = 2,
  very thin = picked up whole.
- Carrying by hand: E lifts anything (small things in the left hand, a bunch of the same kind; big things in both
  hands), E sets it down where he stands (to lay a ring of stones, stack wood), hold E = bag (small kit only).
- With both hands needed, the axe is driven into the ground first. It is pulled out again like from the prologue
  stump, but easier (soil: a few quick E presses until the meter is green).
- Cut wood is heavy: it drops, tips over and lies still (no endless rolling).

## Queue, in order
1. Stone with the old axe: about 10 hits, the stone cracks and breaks into pieces as he hits. During it, Eric says
   that this tool is not right for stone and that he must make a proper one.
2. Rope: find climbing plants (vines) and pull rope from them (Blender pull animation).
3. Real tool making (stone cutter = pick, and the axe the same way):
   - carry a stone and strike it with another stone until it is shaped into the head,
   - bring one of the cut wood pieces and work it with the old axe into a thin stick (the handle),
   - bring rope and tie the head to the stick.
4. Tool wear: every tool has about 100 uses and then breaks (the prologue axe too), so new ones must be made.
5. Real campfire: carry stones and lay them in a ring, then lay the wood inside piece by piece (animations, real
   pieces). The fire burns its wood down over time; he brings firewood and puts it on with E.
   Lighting it (2026-12-21, the owner) - by friction, a hand drill, every step by hand with animations:
   - pull up dry grass (a tuft, carried by hand);
   - whittle a thin straight stick with the axe (the drill);
   - bring a flat piece of firewood (the base board), lay it down, put the dry grass on it;
   - stand the thin stick upright on the board and spin it between the palms, rubbing: repeated presses (like the
     stump pull) fill a meter; when it turns green the dry grass catches (smoke, then a small flame);
   - carry the burning grass on the board to the campfire (stones + wood) and light it.
6. After the campfire, a deer passes close by. Next mission: make a bow, piece by piece. The bowstring needs a
   rubber plant to be found.
   - Bow: bring one of the cut wood pieces, work it thin with the axe, bend it, and tie the rubber string on.
   - Arrows: bring wood and work it into thin shafts, bring stones and knap them into arrowheads, and tie them on
     with rope.
7. With the bow done, hunt the deer. E picks the deer up and carries it, E puts it down.
8. Make a knife the same way: strike stone on stone until it is a knife shape, make a stick and tie it on.
9. Skin the deer, with animation: first cut off the head and the legs (blood FX), then strip the hide off the body
   until only the meat is left, then cut the meat into pieces (realistic number, size and cut shapes). Each piece is
   carried by hand.
10. Grill the meat: skewer the pieces and set them over the fire. A meter shows progress; when it is green he can
    take the skewer.
11. Eating: a bite-by-bite animation where the piece visibly gets smaller until it is gone. The number of bites
    follows the piece's size, and the food bar rises with every bite.

12. (2026-12-21, the owner) Time follows the chain: when he reaches grilling the meat, the sun is setting; while he
    eats, night falls. He stays sitting by the fire eating the meat; when he is done, he lies down on the ground by
    the campfire and sleeps through the night. Morning comes, day 2 starts, and the next mission is building the house.
13. (2026-12-21, the owner) The game starts with him carrying a big water bottle in his hand: about ten drinks, then it
    is empty. E sets it down on the ground (and takes it up again). He keeps the empty bottle to fill it with water
    later.
14. (2026-12-21, the owner) Building the house (day 2): first he makes wooden boards (panels) - gathers pieces of wood
    and ties them together with rope. From those boards he builds the foundation, walls, roofs, doors and door
    frames, windows and window frames. Every piece must look like the wood and the rope it is made of: new meshes
    made in Blender, not the build pieces the game has now.

Done 2026-12-21: item 3's stone axe - knap a head (a small stone struck on another lying stone), whittle a handle
(the old axe on a piece of firewood), tie them with the vine rope (World/SurvivalHandCraft, Blender AS_Knap /
AS_Whittle / AS_TieAxe, meshes Tools/HandTools/make_hand_tools.py; dev word crafttest).
- (2026-12-22) Queue item 6, the bow and its arrows by hand: a strip torn off a wild rubber plant (ASurvivalRubberPlant,
  AS_CutRubber) is the string; the axe on a long split half of a pine round, the cord lying by it, hews a stave
  (HandCraft HewStave, AS_HewStave); the cord carried to the stave bends and strings it (StringBow, AS_StringBow):
  DA_Item_SelfBow in his hand. The axe on firewood makes 3 shafts, stone on stone by the shafts makes 3 points, the vine
  rope carried to them ties the arrows (DA_Item_StoneArrow). Blender meshes from those parts
  (Tools/HandTools/make_bow_tools.py). The bag-menu Bow and Arrow recipes are locked. Dev word `bowtest`.

- (2026-12-22) Queue items 7, 9, 10 and 11:
  - the hunt: a herd of four does by the clearing (never one alone), a carcass lifted over the shoulders and laid by the
    fire (World/SurvivalCarcass; dev words `deertest`, `herdtest`);
  - skinning with the stone knife, part by part (HandCraft Sever / Skin / CutMeat; `skintest`): the head, four legs, the
    hide, four pieces of meat, each carried by hand;
  - the grill (HandCraft Skewer / Spit / Roast; `grilltest`): the axe whittles a skewer, it is pushed through a piece of
    raw meat, he sits by his own fire and holds it over the flames. The marker moves by itself: raw, roasted (green),
    burnt; E takes it off;
  - eating: E held, four bites a piece, the meat gets smaller, +10 food a bite; the bare skewer stays in his hand.

  - the evening (HandCraft Roast -> Meal -> Sleep in one job, SurvivalHandCraftSeat.cpp; `nighttest`, `nightmove`): he sits
    down with the skewer (AS_SitDown), roasts, stays sitting (AS_SitRest) and E is a bite (AS_SitBite, the jaw chews);
    moving gets him up with the meat in hand (AS_SitUp) and E sits him down again. After the last bite E lies him down by
    the fire (AS_LieByFire, AS_SleepByFire, eyes shut), the night passes, the fire is burnt down, he wakes (AS_WakeByFire)
    on day 2, 06:30: flag slept_by_fire. Not with infected after him, not where a tree is in the way.
  - the first day's clock (ASurvivalStory::TickFirstDay) follows what he has done, not the minutes: afternoon until the
    deer is cut up, the sun going down while he roasts, dark while he eats; from day 2 the usual clock (`daytest`).

14b. (2026-12-22, the owner) The straight boards the panels are tied from are SAWN out of pieces of wood, so the first task
    of the house is making a saw, also of stone, wood and rope.
15. (2026-12-22, the owner) After the house: fill the water bottle. He walks a little and finds a small pool of rain water;
    he brings the bottle, scoops water out of the pool and fills it.
16. Then the task of a wooden tank that collects rain water, to fill the bottle from.
17. After that the first infected appears, walking slowly. The task: get the bow and arrow. He hurries back for them and
    shoots it. Then he says he must make a fence that protects from attacks, and the fence building skill opens.
18. The player does these tasks in the order he likes (the fence first, or the tank).
19. Building the tank opens the skill of building a table: he makes one and puts the tank on top of it.
20. Then more tasks open, such as shelves: they hang on the walls and hold his things. Anything at all can be laid on the
    shelves and tables he makes: gear, weapons, wood, meat, ropes, stones.

21. (2026-12-22, the owner) Farming, at any time during the game: when he finds a fruit bush, the skill of planting that
    fruit opens; he can plant anything. First the ground has to be tilled, so he makes a tool of stone and wood that he
    holds and tills with; any tilled spot can be planted. A planted thing shows a meter of its need for water: as it runs
    low he waters it from the bottle, and when it has had enough the meter is green. Every while the plant grows bigger,
    stage by stage, and at the last stage it bears fruit.

22. (2026-12-22, the owner) Every while an infected comes and he kills it. Once he has fenced the whole place round him and
    made a gate in the fence, no infected can get through any more: they gather at the fence and he kills them there. (Changed since: in the night raid
    they do break the wooden fence; a length faced with stone they cannot break.)
23. (2026-12-22, the owner) Then he uses the animals' hide to make a primitive bag, to carry things like water, fruit and
    meat in.
24. (2026-12-22, the owner) Once he is settled and in control he decides to look for survivors, and stage one ends
    (changed 2026-12-25: it goes on over the light seen from the hill and Mia's rescue, and ends at Haven's gate). The
    name of stage one is "Building the Haven" (Arabic: bina' al-maladh), not "The Return" (al-'awda).

- (2026-12-22) Items 14 and 14b, the saw and the house by hand (day 2):
  - the saw: stone on stone chips a toothed blade, the axe whittles the handle, the vine rope ties them
    (HandCraft Knap / Whittle / Tie with ESurvivalHandTool::Saw; DA_Item_StoneSaw, 200 uses). Saw in hand, E on a cut log
    or firewood lying: he kneels and saws it lengthwise on two bearers (kind Saw, Blender AS_SawWood), slabs come off, the
    heap of sawdust grows, stacks of four boards are left (DA_Item_Planks: a thick log 4, a half 2, firewood 1);
  - the panel: rope carried to four stacks lying near each other ties them (kind Panel, DA_Item_Panel, carried in both
    arms). E sets it into the aimed place; right mouse held picks the piece. Foundation 4 panels, wall 4, doorway 3,
    window 3, roof 5, door 2, shutter 1: 26 for one room (replaced 2026-12-25 by the one plan of `SurvivalHousePlan`: a
    hall, two rooms and a porch, 15 x 12 m; the first piece of a kind built part by part, then one timber load a piece). Then rope to the piece and he lashes it (kind Lash): solid now;
  - meshes Tools/Building (house) and Tools/HandTools/make_stone_saw.py; the saw icon: `-- --icon`;
  - his only axe never snaps (it holds one use short and he is told), or there could never be another;
  - dev words: `sawtest` (making it), `sawtest sawfrom=1` (sawing and a panel), `housetest housefrom=N houseto=N`,
    `housesave`, `continue houseread`.
- (2026-12-22) Stage one is called "Building the Haven" in the game.
- (2026-12-22) Items 15 and 16, the rain pool and the tank: ASurvivalRainPool north of the camp (-253000, -32500; the
  bottle is laid in it, step `pool_filled`); the tank is built of four stacks of boards and a rope (HandCraft RainTank),
  its water rises with the rain under the open sky, the bottle is dipped in it. Dev words `bottlepool`, `tanktest`.
- (2026-12-22) Item 17, the first infected (step type `intruder`, ASurvivalZombie::MakeFirstInfected): a plain walker that
  only walks, out of the trees to the camp; bow in hand, then shot down (flags `bow_in_hand`, `intruder_down`); then
  `fence_known`. Dev word `firsttest`.
- (2026-12-22) The fence and its gate: two panels a length, set on the house's grid and following the ground, tied with
  vine rope; the ring is looked for from the house outward (USurvivalBuildSubsystem::IsFencedIn), closed with a gate in it
  = flag `fence_closed`. By day they beat on it and gather, unless there is a way round; in the night raid the wood breaks,
  and only a length faced with stone holds. Nobody is hit through
  the boards; none rises inside. The smallest ring round a one-room house is 12 lengths = 24 panels. Dev word `fencetest`.
- (2026-12-22) Item 18: with boards and rope in reach R (pad: left/right) chooses what they become, panel or tank; a step
  already done is passed over.
- (2026-12-23) Items 19 and 20, the table and the shelf (FSurvivalFurniture; DA_Item_Table, DA_Item_Shelf, both lie in
  the world like any other thing): built of stacks of boards and a rope (HandCraft Table, Shelf), the table opens with the
  tank, the shelf with the table. The shelf is hung by looking at a finished wall of the house. E lays what he carries, or
  the tool in his hand, where he looks on them; neither is lifted with things on it; the wall gone, it all falls. While the
  story still wants the tank on the table the rain stops at 6 drinks in it. Flags `table_made`, `tank_on_table`,
  `shelf_made`, `shelf_hung`, `shelf_used`, `table_used`. Dev word `tabletest`.
- (2026-12-23) Item 21, farming (ASurvivalCropBed): the first fruit bush picked = flag `farm_known`; the stone hoe (blade
  knapped, handle whittled, tied); E digs a bed, E plants the fruit he has, the bottle waters it (tap E; held he drinks);
  the meter over it turns green when it has enough; it grows in stages to a bush with fruit, picked bare it grows again.
  Beds are saved. Dev words `farmtest`, `farmsave`, `continue farmread`.
- (2026-12-23) Item 22, visitors (ASurvivalStory::TickVisitors, SendVisitor): from the first one's death on, every 4 to 7
  minutes one infected walks to the house from 42-56 m away, two at a time in the dark. Checked at the end of `fencetest`.
- (2026-12-23) Item 23, the hide bag: until he has one he has his pockets only (12 slots, story flag `pockets`). The rope in
  his hands and a deer hide lying before him, E: he kneels, folds the hide and sews it with the vine (HandCraft HideBag,
  AS_SewHide), then wears it at his left side on its vine strap (SK_HideBag_Eric / _Mia; fur outside) and has all 24 slots.
  Flags hide_bag_<survivor> and, for Eric, hide_bag (the quest step). While he has pockets only nobody else can use up the
  hide. Dev word `bagtest`. Meshes: Tools/Anim/make_hide_bag.py, Tools/HandTools/import_hide_bag.py.
- (2026-12-23) Item 24: he says he will look for survivors (SC_ERIC_SEEK). Since 2026-12-25 that comes after the raid, the
  wolves and the dream of the lake, and it is not the end: the hill, the scream, the arrow, the walk with Mia, Haven's gate.
- (2026-12-24) Rain and the campfire: under the open sky the rain wets a burning hand-built fire (40 s, a storm 20 s); it
  shrinks, smokes and goes out, its wood stays. Under a roof it burns on. Seeing it go out teaches the hearth (flag
  `hearth_known`, SC_ERIC_HEARTH). Wet wood takes no flame until it has dried (2 minutes). Dev word `raintest`.
- (2026-12-24) The indoor hearth (ASurvivalHearth, a campfire with a floor and three walls): inside his house, the axe in
  hand at a wall, E again and again chops a smoke opening high in it (ASurvivalBuildPiece::OpenVent, one a house, saved);
  then on the floor under it: six flat stones, clay, seven stones, clay, seven stones, clay. A stone in his hands, hold E,
  starts it; the stones are the ones he carried, turned and trimmed to fit. Clay: at the rain pool's rim with empty hands,
  E kneads a lump (DA_Item_Clay) while a hearth waits for it; with it at the hearth E daubs it on. The clay dries by
  itself, faster by the fire. Then wood, flame, cooking and sitting as at a campfire, only from its open front; no rain
  reaches it; thin smoke comes out at the opening. No open fire can be begun on the boards. Flags `hearth_vent`,
  `clay_made`, `hearth_built`. Clips: "the hearth" in Tools/Anim/make_story_anims.py, points in hearth_points.json; meshes
  Tools/HandTools/make_hearth_kit.py and Tools/Building/make_house_pieces.py. Dev words `hearthtest`, `hearthdone` (the finished hearth: wood, flame, rain, roasting), `claytest`, `smokelook` (the packs'
  smokes side by side; the FactoryDistrict chimney smokes are drawn as grey squares in 5.9).

## The new opening of the game (2026-12-22, the owner)
(Old: this wish became the film of 8 minutes, `Opening_v5_Final.md`, which is Eric's and Lily's story: she flees by the Citadel's
main door, he goes out by the same door and runs all night to this forest. The film is final.)
Replaces today's opening: the cinematic centred on Eric and the narrator's story about Harlow choking both go. It has to be
the strongest thing in the game, big and worked on, because the trailer is cut from it. The narrator explains, and every
single thing he explains is SHOWN as he says it:
1. The virus spreads: how people turn into infected; people fleeing through the city with the infected behind them.
2. It is brought under control by building air purification stations: the stations, and their control rooms.
3. Then the disaster: the areas are lost as order breaks down: gangs wrecking, shooting and looting.
4. At the end he says "and here our story begins": Eric in the forest, and the game starts.

## Known open points
- (2026-12-26) Closed since: the bed is made by hand (`bed_made`), the lines of the hunt and of the house are voiced, and
  whatever concerned co-op or Mia as the player no longer applies (Eric only).
- The house and the saw, not tested: first person.
- (2026-12-27) Closed: the scenes added on 25 and 26 December are voiced in both languages (see `Stage_One_Scenes.md`).
- The bow stave is 140 cm but the longest round in the world is 82 cm (pines): the pines want one long butt log
  (Tools/Trees/make_felling.py) so the stave really comes out of the piece.
- Arrows are counted in the inventory (the bow's ammunition) and still show in the bag: hide them from the bag view.
- The felled tree's look after the fall: check with the dev word `clearview` (felltest), which hides the trees round it.
- An axe left in the ground is not saved yet. Add it to the save, or give the axe back on save.
- Crafting still takes materials from the bag. The real tool making (queue item 3) replaces that for the prologue.

Looks (2026-12-21, the owner): everything made by hand looks exactly like what he made, in Blender from the same parts -
no Tripo/bought meshes for them: the rope is a coil of the vine (done: SM_VineCoil on DA_Item_Rope); the stone axe,
the stone cutter/knife, the bow and the arrows are built from the knapped stone, the whittled stick and the vine
rope ties he used (each made piece -> its own mesh, the finished tool = those pieces together).
The campfire too (2026-12-21, the owner): no ready campfire mesh - it IS the stones he carried and laid in the ring and
the wood pieces he laid in it, each where he put it.

Built 2026-12-21 (item 5, ring + wood + burning; World/SurvivalCampfire hand-built): hold E with a carried stone
starts a ring ahead of him; each stone after that, E: it is set in the free place nearest him (7 places, a long stone
fills two), kneeling Blender clip AS_SetStone. Closed ring: carried firewood, E: it is stood in the ring leaning on
the others (AS_LayWood), 3 at least (flag fire_laid; the ring: fire_ring). Lit: the pieces burn one after another
(180 s each, char black, shrink, gone), E with a carried piece puts it on the flames (AS_FeedFire), the last one
stays as a black stub when it burns out, and new wood can be laid again. The fire, its stones and its wood are saved.
The bag Campfire recipe, the shop listing and the story's "craft a Campfire" hint are gone. Dev word `ringtest`
(`ringsave` + `continue ringtest` checks the save).

Built 2026-12-21 (fire by friction, the only way to light it): clumps of dry golden grass in the clearing
(World/SurvivalDryGrass, Tools/WorldGen/places_prologue_grass.txt): E, he kneels and pulls one up by the roots
(Blender AS_PullGrass) and holds the tuft by its stems (item DryGrass, hand only; grows back in 20 min). The axe on
a piece of firewood lying whittles a thin 60 cm drill (HandCraft WhittleDrill, item FireDrill) when the story is at
the fire or every stone tool is made. The grass carried to another piece of firewood: he lays it flat as a board,
cuts the socket and notch and twists the grass into a nest against it (HandCraft Tinder -> World/SurvivalFireSet).
The drill carried to the board: kneeling, the drill between the flat palms in the socket (AS_HandDrill), E fast again
and again; the heat falls back when he slows, smoke comes from the socket from half way; full, an ember drops in the
nest: he cups it up to his face and blows three times (AS_BlowEmber) and it bursts into flame. E lifts the burning
nest on its board (both hands); it burns 45 s. At the laid wood E puts it under (AS_FeedFire) and the fire is lit; the
board stays in his hands for another time (saved as firewood). E at laid wood with nothing in hand only says it needs a
flame. Meshes from Blender (Tools/HandTools/make_fire_kit.py: SM_DryGrassClump/Tuft/Nest/Burnt, SM_FireDrill,
SM_FireBoard), import_fire_kit.py. Steps dry_grass, fire_drill, fire_board, fire_ember. Dev word `frictiontest`.
- (2026-12-22) Item 13, the water bottle: a big clear two-litre bottle with a torn label and a flip cap
  (Tools/HandTools/make_water_bottle.py, import_water_bottle.py; Items/SurvivalBottle.h, Player/SurvivalCharacterBottle.cpp),
  in his left hand from the start (quest step `bottle 10`). Its water is seen and stays level however it tips. Hold E: a
  drink (AS_DrinkBottle, 12 water, ten of them), and again while held; E stands it on the ground (AS_SetBottle) and takes
  it up (AS_TakeBottle). Empty it is kept (DA_Item_BigBottleEmpty); E at the river's edge fills it (AS_FillBottle), sea
  water is refused. Never in the bag; saved where it stands with its drinks. Wading, he fills it standing (no kneeling). Dev words bottletest, bottleriver, storykeys bottlestart, continue bottleread.
