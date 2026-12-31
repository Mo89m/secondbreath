# Tripo — اللوحات والقطع الميكانيكية

الصور المرجعية (منظر أمامي، أحجام حقيقية، وين كل فتحة):
- `02_Door_Lock_Panel.svg`: لوحة قفل الباب (40 سم)
- `03_Fuse_Box.svg`: علبة الفيوزات (60 سم)
- `04_Parts.svg`: كل القطع بنفس المقياس

## الطريقة الأحسن
1. البرومبت بـGemini (صورة) ← اختار الصورة اللي فتحاتها مثل الرسم.
2. Tripo: **Image to 3D** من الصورة (أدق من النص).
3. حط الموديل بالمشروع وگلّي وين، وأنا أركّب الفتحات والقطع والأضواء.

## إعدادات Tripo
| الموديل | الوضع | Topology | Polycount | ملاحظة |
|---|---|---|---|---|
| علبة الفيوزات | HD Model | Triangle | 10000 | |
| لوحة الباب | HD Model | Triangle | 8000 | |
| الفلتر، عجلة الصمام، الذراع | Smart Mesh | Triangle | 5000 | |
| الفيوز، البطارية، البورد، الوايرات | Smart Mesh | Triangle | 2000 | قطع صغيرة |

- **Quad** بس إذا راح تعدّل الموديل ببلندر. للعبة مباشرة **Triangle** أحسن.
- **Number of Generation:** 4، وتختار الأحسن (الفتحات واضحة وفارغة).
- **AI Model:** P2.0.
- **Texture:** شغّل PBR وأعلى دقة متوفرة (2K أو 4K للوحات، 1K للقطع الصغيرة).
- **T-Pose:** طفّيه (هذا للشخصيات بس).
- **Privacy:** خليه خاص.

## السطر اللي ينضاف لكل برومبت
```
game-ready asset, realistic PBR textures, clean topology, single object, centered, neutral grey background, no text, no logos, no people
```

## البرومبتات

### 02 لوحة الباب
```
Wall-mounted electronic door lock panel, steel box 25 cm wide and 40 cm tall, dark blank screen at the top, 12 blank rubber keypad buttons in a 3 by 4 grid, lower cover removed showing an empty small circuit board slot with rails, an empty 9-volt battery compartment, 3 screw terminals with wires pulled out and bare copper ends, 4 heavy screws at the corners, scratched brushed steel, scorched at the bottom edge, flat back, post-apocalyptic research facility, realistic, high detail
```

### 03 علبة الفيوزات
```
Old industrial wall fuse box, grey metal box 45 cm wide and 60 cm tall with its door hinged open to the left, inside 8 ceramic fuse sockets in two rows of four, six holding white cartridge fuses and two empty and blackened by fire, two copper bus bars below them, a big lever switch with a red knob on the right side, 3 thick black cables entering at the bottom through rubber grommets, rust stains, chipped paint, flat back, realistic, high detail
```

### القطع
```
Cylindrical cartridge fuse, white ceramic body with metal end caps, 6 cm long and 2 cm wide, slightly dirty, realistic
```
```
9-volt rectangular battery, plain dark body without any brand or text, two snap terminals on top, slightly scratched, realistic
```
```
Small green printed circuit board 9 by 6 cm, one black chip, a small grey heat sink, a row of gold pins on the bottom edge, slightly dusty, realistic
```
```
Green printed circuit board 15 by 10 cm, two black chips, a square aluminium heat sink, two brown capacitors, a row of gold pin connectors along one edge, solder marks, slightly dusty, realistic
```
```
Coiled bundle of thick black rubber insulated electrical cable, about 25 cm across, wrapped with a strip of grey tape, both ends stripped showing copper strands, realistic
```
```
Large industrial air filter cartridge, cylinder 20 cm wide and 50 cm tall, pleated off-white filter paper behind a metal mesh, black rubber seal rings at both ends, a curved carry handle on top, used and lightly ash-stained, realistic
```
```
Industrial pipe valve with a round red cast-iron handwheel 30 cm across with 4 spokes, flanged valve body with 4 bolts, short pipe stubs on both sides, chipped red paint, rust, realistic
```
```
Heavy industrial wall lever switch, metal base plate with a long handle and a black rubber grip, yellow and black hazard stripes on the base plate, worn, realistic
```

## اللي انحط باللعبة (2026-11-16)
42 موديل من `Downloads/tripo` صاروا بـ `/Game/Survival/Tripo/<Name>/SM_<Name>`، كل واحد بحجمه الحقيقي، النقطة بنص القاعدة،
ومادة `MI_<Name>` (من `M_TripoPBR`: basecolor + normal + metallic + roughness). الأحجام بـ `Saved/TripoFinish.txt`.
- تشوفهم كلهم: افتح `/Game/Survival/Tripo/Map_TripoShowroom`.
- السكربتات: `Tools/Imports/import_tripo_batch.py` (أول إدخال) ← `tripo_finish.py` (الحجم + المواد) ← `tripo_showroom.py`.
  الأسماء بـ `import_tripo_names.py`، الأحجام بـ `SIZE` داخل `tripo_finish.py`.
- موديل جديد: حطه بمجلد بـ Downloads/tripo، ضيف اسمه وحجمه، وشغّل الثلاث سكربتات.
- ملاحظات: A11 گيتار أمريكي، جدار التذكار عرضه 2.9 م مو 4، لوحة الأذرع طولها 2.3 م وية الأنابيب.
- انربطت بالقصة (2026-11-16): جدار التذكار (A1) + لوحة الأسماء عليه، فتحة التهوية بالمستشفى (A2)، خزان الترياق (A3)، الأذرع الثلاثة 7 و9 و4 + لوحتين عدّادات بيناتهم (A4)، الباب الدائري (A5)، حقيبة هوك (A7). صور: `Tools/Imports/spot_photos.py`.
- الباقي انحط (2026-11-16): الكرسي الأحمر (سطح البيت الأزرق)، گيتار دانيال، مسجل لورا (MIA2)، دفتر شون (ميز المستوصف)، سبورة ومقاعد مدرسة الملاذ، الرضيع بعيادة A2 (ينطلع بآخر C11_J والأم تبقى)، برج الماي مال أوين (HUNT1)، وقطع اللعبة: فيوز، بطارية 9 فولت، بورد، وايرات، فلتر الكمامة، الفلتر الكبير، التوت.
- بعدها بلا مكان: العدّة (مفك، مفتاح، زرادية، عتلة، صندوق، فاحص، كاوية)، المولّدة، اللوحة الشمسية، الصمام، الأنبوب، القاطع، علبة الوايرات، لوحة الباب، علبة الفيوزات، المختبر. أيقونات القطع بعدها القديمة.

## Web batches 5-7 (2026-11-28)
32 props from Downloads/Batch5..7 (prompts: 05/06/07_Web_Prompts_*.md), staged at Downloads/tripo_web57/<Name>, imported
headless with Tools/Imports/tripo_web57_import.py into /Game/Survival/Tripo/<Name> (sizes: SIZE table in tripo_finish.py,
log Saved/TripoFinish.txt, picture Saved/Tripo_Batch5_7_Props.png). Renamed: batch 6 OliveTree -> OliveTreeOld, batch 7
NoticeBoard -> NoticeBoardWood (the old names are batch 3/4 assets already placed). All in Map_TripoShowroom. NOT placed yet.
The 8 characters (EricMother, YoungLily, SarahChild, SilasArcher, MotherGrace, OneEyedZack, HectorCollector, BreatherZombie)
came WITHOUT a skeleton (plain mesh, 0 bones): rig them on the Tripo site (UE5 Mannequin skeleton, like AshGiant/LauraAsh)
and download again before tripo_char_prep.py / tripo_characters.py. Picture: Saved/Tripo_Batch6_7_Characters.png.
PLACED 2026-11-28: Tools/WorldGen/make_tripo5.ps1 -> places_tripo5.txt (folders Story/Tripo5*: A2 village hut/barn/well/
dry walls, Hawke's throne, citadel stockade (behind the kitchen) shackles/cot/second cell, C13 Heart pressure door/decon arch/pipes (blast-proof block at the foot of the C1 tower), D2 entrance hall
bed+stretcher, Group House workbench/mask rack/coat/purifier/TV/bookshelf/notice board, Haven infirmary lights + rain
collector, square workbench + candles, farm olives, west-road barricades, Carl's anvil, Nora's herb shelf, Echo's nest,
Ray's camp stove + crates, Hector's crates). The C12 north gate = CitadelGateFrame (x1.6) + 2 CitadelGateLeaf "northgate"
props (make_ch12.ps1). Complex collision for walk-through pieces: Tools/Imports/tripo_web57_collision.py. Every spot
photographed in the editor (spot_photos.py); not play-tested. Facing at yaw 0: front +Y.

## Set 10 crafting (2026-12-05)
31 models from the Tripo site as FBX (Downloads/tripo10, prompts 10_Crafting_Set.md). Pipeline: Blender
`Tools/Imports/tripo_fbx_prep.py -- <src> <out>` (cuts each to its FACES budget, copies the textures) -> Downloads/tripo10_prep
-> headless `tripo_set10_import.py` (import + finish) -> Blender `tripo_tool_frames.py` (handle line, grip, blade side of the
slanted tools, Saved/TripoToolFrames.json) -> headless `tripo_set10_items.py` (true-length resize, WorldMesh + HeldOffset).
Workbench was renamed CraftWorkbench (the batch 7 Workbench exists). Tripo lays tools on a slant: their SIZE is the bounding
box, so slanted tools were shrunk until the true length matches (hatchet 45, knife 25, arrow 75, bow 140 cm...).
In the game: 18 items use them (Fiber Rope Resin PitchGlue Charcoal Flint ScrapMetal MetalBar BlueprintMetalTools Arrow
Hatchet Knife Hammer Pickaxe SteelHatchet SteelPickaxe SteelKnife Bow); C++: workbench, forge (turned +90 in AdjustPlacement:
front on mesh +Y), fence = PalisadeWall (300 cm sections), standing torch, flying arrow (SurvivalArrow.cpp).
Not used yet: NettlePlant, Quiver, PlankFence, FenceGate, GravelPath (came out standing up; the path keeps its decal),
PlankWalk, WallTorch, Brazier. Weak shapes: StonePickaxe looks like a spear, SteelPickaxe like an axe, the bow is chunky.

## Set 12 last gaps (2026-12-07)
10 models from the Tripo site as FBX (Downloads/tripo12, prompts 12_Last_Gaps.md; Lily was not made). Pipeline as set 10:
Blender `tripo_fbx_prep.py -- <src> Downloads/tripo12_prep` -> headless `tripo_set12_import.py` -> headless
`tripo_set12_items.py` (WorldMesh). Items now on their own mesh + new icon (item_icon_shots bias=8.5 light=25, matte,
item_icons_import): AmmoPistol AmmoRifle AmmoShotgun AmmoSniper Antibiotic Painkiller OliveLeaves WildThyme WolfsTear.
GangBannerPole (7 m, rubble + tyre base 3.2 m wide, crossbar 2.9 m at 6.3-6.6 m along mesh X) = the pole of
ASurvivalGangBanner (turned yaw 90; the cloth hangs under the crossbar at (24, 0, 572)). Editor photo OK, not play-tested.

## Set 13 puzzle props (2026-12-07)
30 models (Downloads/tripo13, prompts 13_Puzzle_Props.md) -> tripo13_prep -> headless `tripo_set13_import.py`, real sizes
in tripo_finish SIZE. In /Game/Survival/Tripo/<Name>. NOT placed and not photographed: the puzzle quests
(Docs/Puzzle_Quests.md) are not built yet. No Shovel item exists yet (SM_Shovel waits for it).

## Set 15 combat props (2026-12-07)
19 models (Downloads/tripo15, prompts 15_Combat_Set.md; ArmoredRaider was not made) -> tripo15_prep -> headless
`tripo_set15_import.py`, real sizes in SIZE. NOT placed: the combat missions (Docs/Combat_Missions.md) are not built.
Items without a DA yet: Molotov, SmokeBomb, NoiseMaker, SignalFlare.

## Set 14 climbing pieces (2026-12-07)
13 models (Downloads/tripo14, prompts 14_Climbing_Set.md) -> tripo14_prep -> headless `tripo_set14_import.py`.
NOT placed: climbing (Docs/Climbing_Design.md) is not built. Weak shapes: ClimbCliffWall came out a squat block
(7.7 x 6.1 x 6 m, not a 1.5 m deep face), ClimbRockLedge a tall rock (3 m high), ClimbDrainPipe 1.7 m wide (brackets).

## Sets 14 + 15 in the world (2026-12-07, evening)
Every set 14/15 model is now used except SignalFlare (an item with no DA yet). Climbing pieces and most combat props came in
with the climbing places and the combat missions; the last six were placed as dressing at the Wolves' outpost (A2,
CM_OUT1) by Tools/WorldGen/make_combat_places.py: MountedMachineGun behind the left sandbags, SearchlightTower on the far
corner, HandCrankSiren by the watchtower, GasCylinders by the barrels, SpikeTrapFloor in the road, ClimbCliffWall up the
slope behind. Baked; seen in PIE photos (Saved/PlayTest/guards1, guards2). Dressing only: the gun and siren don't work.
