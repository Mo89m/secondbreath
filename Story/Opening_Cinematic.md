# SECOND BREATH: NEW OPENING, SHOT LIST (103 s, 20 shots)

> **قديم:** أول فلم بداية (`OPEN_1`). حلّ محله الفلم المعتمد `Opening_v5_Final.md` (`OPEN_2`)، والمرجع الأعلى للقصة `01_Canon.md`. يبقى للتاريخ بس؛ co-op واللعب بميا المذكورين هنا انلغوا، والطول (103 ث) والقصة هنا مو قصة الفلم الحالي (8 دقائق: ليلي والفلاشة، وإريك يركض الليل كله للغابة).

I opened nothing in Unreal and played nothing. Every asset path below exists on disk; anything marked NEW does not. I read the ModernCityMap01 coordinates out of the map file (4,416 placed objects with position and mesh), so the street geometry is real. Its look, frame rate and sign texts are unseen.

## 1. DIRECTOR'S DECISIONS

**One street, seen three times.** Shots 1-17 happen in one new map, `/Game/Survival/Maps/Map_Opening`, a copy of `/Game/Environment/Buildings/ModernCity/ModernCityEnvironment01/Maps/ModernCityMap01`. The street is alive, then saved, then wrecked. The viewer understands the fall without words.

**One human thread.** A father, a mother, their little girl and her teddy bear. The father is the man who turns. The bear lies in the road in shot 9 and again in shot 14.

**One clear cause.**
- The virus travels in the air, so stations that clean the air stop it.
- When order breaks, armed men shoot a control room and the towers go dark.
- That is the player's goal, shown before he touches a key: bring the towers back.

It also keeps most of the present canon: the towers were built "six years ago" to stop the first wave, and they went dark on Ash Day two years ago.

**Delivery: shots 1-17 rendered to a film, shots 18-20 live.**
- Shots 1-17 are rendered in the engine and played as a video. Crowd size stops mattering, there are no streaming holes, and the forest loads behind the film.
- Shots 18-20 are a live Level Sequence on the real Eric, so play starts from the last frame.
- Narration is not baked into the film. It runs as `at=` lines over it, so one picture serves Arabic, English and subtitles.
- Frame 2.39:1, masked in the picture. Gameplay opens to full frame when control returns.

### Map_Opening geometry (cm, road surface z about 20)

| Place | Coordinates |
|---|---|
| **East avenue** (the big run) | Road centre x 3620, bollards at x 3270 and 3970 every 5 m (y 1550/2050 to 7050), y -8780 to 10720 = 195 m. From y 7800 to 10360 it is a canyon: tower-block wall at x 3040, facades at x 4310 |
| **Middle avenue** (the family) | Road centre x -1600, bollards x -2166 and -1030, facades x -2620. Closed at the north by awning shops at y 7920 |
| **Cafe corner** | Tables at (-730,7570) and (-730,7220) |
| **Crossing** | Traffic lights at x -2159/-1082 and y 1263-1311. Cross street centre y 970, 155 m long |
| **Park between the avenues** | x -570 to 3000, y 1500 to 6500. Centre (835,3475) = the TOWER SITE |

Changes to make in the copy:
- **Delete:**
  - `BP_MMetroEntrance` at (1380,5220) and its lower-level cameras
  - `SM_MCObelisk01`/`03` in the park
  - the three `BP_ConstructionTruck` skeletal actors, if they are in frame
- **Add round the edge:** `/Game/Environment/Buildings/ModernCity/SkyScrapersPack01/StaticMeshes01/SM_SkyScraper01Mesh01` and others, 250-600 m out.
- **Tower:** stack the plant modules exactly as `ASurvivalPurifier::OnConstruction` does. The parts are `/Game/Survival/World/PurifierPlant/` TowerBase, TowerFilterStage x2, TowerFanStage, TowerCatwalk, TowerTop, with `TowerFanRotor` keyed to spin. Height about 27 m. **(Replaced 2026-12-26: the giant 108 m station, `ASurvivalAirStationActor`, see `Docs/Tripo/17_Giant_Tower.md`.)**
- **Second towers:** 5 copies at 150-450 m, for shots 13 and 17.
- **Control room set:** build at (-10500,5000), floor z 20, on the empty paved field to the west. Size 12 x 9 x 4.5 m.
  - Walls: `/Game/Environment/Buildings/ModernCity/Warehouse/Meshes/SM_Wall_4x2m_01`
  - Lamps: `SM_FluorecentLamp_03` (same folder)
  - From `/Game/Survival/World/PurifierPlant/`: 3 x `SM_PlantControlDesk`, 1 x `SM_PlantMimicBoard` (centre wall), 8 x `SM_MonitorCRT`, 3 x `SM_PlantRelayCabinet`
  - 2 x `/Game/Survival/Tripo/ServerRack/SM_ServerRack`
  - Chairs: `/Game/Environment/Buildings/CityBuildings/Hospital/Meshes/Interior_Elements/Furniture/SM_Office_Chair_01`
- **Three data layers:** ST_A clean, ST_B saved (tower lit, lamps on, masks), ST_C wrecked.

### Cast

| Role | Mesh |
|---|---|
| Father | `/Game/Characters/NPCs/CasualPackV2/Characters/Man2/Meshes/SK_Man2_UE5` |
| Mother | `/Game/Characters/NPCs/CasualPackV1/Girl_002/Meshes/SK_Girl2_UE5` |
| Girl, about 7 | `/Game/Characters/NPCs/CasualPackV1/Kid_001/Meshes/SK_Kid1_UE5` |
| Bear | `/Game/Survival/Tripo/TeddyBear/SM_TeddyBear` |
| Officer | `/Game/Characters/NPCs/Service/Characters/Officer/Meshes/SK_Officer_UE5` |
| Operator | `/Game/Characters/NPCs/Business/Characters/Woman5/Meshes/SK_Woman5_UE5` (also used as Laura in LS_FN_AP1, so check the likeness or use Woman2) |
| Control room staff | Service Worker, Mechanic and Security; Business Man4 |
| Crowd | The rest of the 50 people |
| Infected | `/Game/Characters/Zombies/MegaBundle/Mesh_UE5/UE5_Skeleton/Presets/SKM_Zombie_*_UE5`, including Medic01, Police01 |
| Gang | `/Game/Characters/NPCs/Quantum/Mesh/Male/Preset/Characters/SKM_Character_NN` + `SKM_Character_Body_NN`, with `/Game/Weapons/Rifles/AK_Quantum/Rifle_AK/SM_AK_Black` and `/Game/Weapons/Rifles/AK_Quantum/Weapons_Melee/SM_Bat`, `SM_Hammer_Sledge`, `SM_Crowbar` |

### Clip folders used below

| Short | Folder |
|---|---|
| ST | `/Game/Survival/Animations/Story/` (NEW clips go here too) |
| V2 | `/Game/Animations/Locomotion/MC_Core_Motion/Animations/LocomotionV2/` |
| ZU | `/Game/Characters/Zombies/Modular/Animation/MocapOnline/UE5/In_Place/` |
| HK | `/Game/Animations/Library/AnimationsLibrary4/UsefulAnimsBundle4/HackerAnimations/Animations/` |
| CS | `/Game/Animations/Library/AnimationsLibrary4/OriginalAnimsBundle5/ChaseAndShootAnims/Animations/` |
| LY | `/Game/Characters/Shared/Mannequin/Animations/` |
| UB | `/Game/Audio/SFX/Library/UltimateBundle/wav/` |
| RF | `/Game/VFX/Fire/RealisticFirePack/VFX/FX/` |
| GF | `/Game/VFX/Weapons/GunFX/NiagaraSystem/` |

## 2. SHOT LIST

Sensor 36 x 20.25. Camera keys are (x,y,z) looking at (x,y,z).

### PART 1: THE VIRUS (0-44 s)

**1. An ordinary morning | 0:00-0:06 | Middle avenue, ST_A, 08:30, clear, low sun**
- **Who:** the family crosses from (-2300,1500) to (-1000,1450). The girl walks between her parents with the bear. 12 passers-by.
- **Clips:** `V2/am_Walk/am_Loco_Walk_Fwd_NoRM`, `V2/af_Walk/af_Loco_Walk_Fwd_NoRM`; `ST/AS_HoldHandR` and `AS_HoldHandL` as a starting point for the hands. `HK/AS_WorksOnPhone` on one man.
- **Camera:** 35 mm, height 95 (the child's eye), tracks sideways with them (-2250,900,95) to (-1300,900,95), looking at the girl.
- **Cars:** 3 moving `BP_MCar01-03` on the cross street.
- **Sound:** `/Game/Audio/Ambience/CityNature/WAV/WAV_Crowd_Mall_ambience` very low, birds, one horn. No music.
- **Narrator:** none.
- **Out:** a passer-by wipes across the lens, cut on the black.

**2. The cough | 0:06-0:10 | Cafe corner**
- **Who:** father at the table (-800,7300), mother and girl opposite. He coughs into his fist, looks at his palm.
- **Clip:** NEW `AS_OpenCough`.
- **Camera:** 85 mm, height 155, (-1150,7050,155) to (-1110,7080,152) on his face. Focus on, f/2.
- **Sound:** the street thins out until only the cough is left. T4 `/Game/Assets/MusicList/T4_The_Last_Turn_of_the_Key` enters.
- **AR (at 7.6):** «بدأ الأمر بسعال.»
- **EN:** "It began with a cough."
- **Out:** a second cough, off screen, from someone else. Cut on that sound.

**3. He falls | 0:10-0:14.5 | Road beside the cafe, (-1300,7150)**
- **Who:** father staggers out, knees, ground. The girl takes one step to him and the mother holds her back. The bear stays in her hand. 6 people stop and look; two of them cough.
- **Clips:** NEW `AS_OpenTurn` 0-4.5 s. Onlookers: `HK/AS_WorksOnPhone`, plus NEW `AS_OpenCough` offset by 0.6 and 1.3 s.
- **Camera:** 40 mm, height 35, on the asphalt (-1300,6650,35), slow push 60 cm. His face falls into frame; mother and girl stand soft behind.
- **Props:** clear `SM_Garbages_Mesh04` (-1470,7370) and `SM_Barrier06` (-1650,7210).
- **AR (at 11.0):** «فيروسٌ في الهواء، لا يراه أحد.»
- **EN:** "A virus in the air. No one could see it."
- **Out:** his hand scratches the asphalt and stops. Match cut to the same hand.

**4. The turning | 0:14.5-0:20.5 | Same place. The key image**
- **Who:** the father only. The hand jerks, the back arches, the head comes up wrong. The eyes are pale. He looks at the lens.
- **Clip:** `AS_OpenTurn` 4.5-10.5 s.
- **Skin:** on his own mesh, animate material parameter "Base Color Tint" to grey over 2.5 s. For the eyes use a second copy of the texture set on a hidden twin mesh and swap at the frame when the head is down.
- **Camera:** 65 mm, height 25 rising to 120 as he rises, distance 180, never cutting. Low handheld noise.
- **Sound:** all ambience off. Bones, cloth, a wet breath. Own infected voice (`/Game/Survival/Audio/Zombie`, Gurgle) at 19.0.
- **AR (at 15.2):** «من تنفّسه لم يمت... بل تغيّر.»
- **EN:** "Those who breathed it did not die... They changed."
- **Out:** he lunges past the lens, black for 3 frames, hard cut.

**5. The first bite | 0:20.5-0:24 | Middle avenue (-1600,5600)**
- **Who:** the father hits the officer who came to help; both go down behind the bonnet of `BP_MCar02`. Behind them people first freeze, then run.
- **Clips:** NEW pair `AS_OpenTackle_A` / `AS_OpenTackle_V`. Runners start with `V2/af_Run/af_Loco_Run_Fwd_Start_NoRM` and `V2/am_Run/am_Loco_Run_Fwd_Start_NoRM`.
- **Camera:** 28 mm, height 160, handheld, whips left 40 degrees to follow the tackle. (-1450,5050,160).
- **Effects:** no visible bite. One `/Game/VFX/Blood/RealisticBlood/Splash/Niagara/NS_BloodSplash_Low` on the bonnet, 6 frames.
- **Sound:** a woman's scream (NEW sfx). Music jumps to G7-b `/Game/Assets/MusicList/G7-b_Concrete_and_Bone`.
- **Out:** cut on the scream.

**6. HARLOW RUNS | 0:24-0:31.5 | East avenue, sun low behind them, 18:30. The poster shot**
- **Who:** 60 people in 5 lanes, x 3340, 3480, 3620, 3760, 3900. Never on x 3270 or 3970: the bollards are there. They start between y 4300 and 8600 and run toward -y. 25 infected start between y 7800 and 10300 and gain on them. Three people are pulled down in the crowd.
- **Human clips:**
  - `V2/am_Run/am_Loco_Run_Fwd_NoRM`, `V2/af_Run/af_Loco_Run_Fwd_NoRM`
  - `/Game/Animations/Locomotion/MC_Core_Motion/Animations/Locomotion/am_Loco_RunFast_01_NoRM`
  - NEW `AS_OpenLookBack` on 10 of them
  - retargeted Motifect `run_panic_Anim`, `stumble_recover_Anim`
- **Infected clips:** `ZU/UE5_Zombie_HyperChase_1_Loop_IPC`, play rate 1.6. Its natural speed is only 272 cm/s, so key it at 435 cm/s. Take human speeds from the root-motion twin of each clip.
- **Camera:** 50 mm, height 115, pulls back from (3620,2600,115) to (3620,450,150), slower than the crowd, so they overrun the lens on both sides. Handheld noise grows.
- **Set:** 6 stopped `BP_MCar*` between the lanes, doors open (`SM_MCar01_FL_Door`). `/Game/AbandonedCars/Vehicles/Blueprint/BP_Ambulance` across the road at y 9600, light flashing. `RF/12_LargeScaleFire/NS_LargeScaleFire_03` behind at y 10500, `NS_Plume03` above it.
- **Sound:** near and far panic (NEW), `UB/Police_Siren_Loop`, `/Game/Audio/SFX/Zombies/wav/07-Horde_Charge/Zombie_Horde_Aggro_Pull_01`.
- **AR (at 25.2):** «في يومٍ واحد، هربت المدينة من أهلها.»
- **EN:** "In a single day, the city was running from its own people."
- **Out:** a runner's shoulder hits the lens; cut on the blur.

**7. The girl | 0:31.5-0:36 | East avenue, y 6000 to 3700**
- **Who:** the mother drags the girl, who looks back. The bear drops. The father, turned, is 9 m behind among others.
- **Clips:** NEW pair `AS_OpenPull_A` / `AS_OpenPull_V`. Father: HyperChase, after the skeleton step in section 3.
- **Camera:** 65 mm, height 100, side-tracking on the pavement x 4180 at their speed, bollards strobing in the foreground. The last second stays on the falling bear.
- **Sound:** the girl's breath (NEW, no scream), music under.
- **Out:** the bear leaves the bottom of frame; cut upward.

**8. From above | 0:36-0:40 | East avenue / crossing**
- **Who:** the same crowd assets, 90 bodies, splitting round the jam at (3620,970).
- **Camera:** 24 mm, (3620,-600,4200) looking at (3620,3200,0), slow forward drift 400 cm. High but tilted, because a flat top view shows the clones.
- **Effects:** at 37.6 a car hits the jam and burns: keyed `BP_MCar03`, cut to `RF/08_ExplosionToFireBurst/NS_ExplosionToFireBurst_High` + `RF/06_BurningObjects/NS_BurningObject_High`. Lights go out block by block.
- **Sound:** `UB/Explosion_Deep_Long-001`, `UB/Car_Horn_Long` held and dying.
- **Out:** the smoke fills the frame, dissolve.

**9. What is left | 0:40-0:44 | East avenue (3620,3700), dusk**
- **Who:** the bear on the road. Four pairs of infected feet pass, slowly.
- **Clip:** `/Game/Characters/Zombies/Modular/Animation/MocapOnline/UE4/In_Place/Zombie_Walk_F_1_Loop_IPC`.
- **Camera:** 50 mm macro feel, height 12, locked, focus on the bear.
- **Sound:** music cut dead. Wind `/Game/Survival/Audio/SFX/RuinsWind`.
- **Out:** fade to black in 0.8 s; over the black, a machine starts.

### PART 2: THE STATIONS (44-64 s)

**10. The tower rises | 0:44-0:49 | Park (835,3475), night, floodlit, fog**
- **Who:** 5 workers in masks. TowerTop is lowered onto the stack on a hoist, 120 cm in 5 s. One man guides it with his arms.
- **Clips:** `ST/AS_UseValve`, `ST/AS_UsePanel`.
- **Masks:** `/Game/Characters/NPCs/Quantum/Mesh/Male/Face_Modul/Gas_Mask/SM/SM_Gas_Mask`, attached to the head.
- **Camera:** 24 mm, (-300,2300,90), tilts from the men up the 108 m station (it was framed for the old 27 m tower: the film's shot lists have the new framing).
- **Effects:** 4 spot lights, `/Game/VFX/Smoke/SmokePack/Niagara/EnvironmentSmokes/FogCards/NS_Fogcard`, sparks `GF/ImpactFX/Electric/NS_Impact_Electric_High`.
- **Music:** S8 `/Game/Assets/MusicList/S8_Morning_Sun_Above_the_Iron_Gate`.
- **AR (at 45.2):** «فبنينا محطاتٍ تُنقّي الهواء.»
- **EN:** "So we built stations to clean the air."
- **Out:** the top locks with a clang; cut on it.

**11. The control room | 0:49-0:54.5 | Set (-10500,5000)**
- **Who:** 7 staff. The operator stands at the centre desk, Man4 sits, a worker reads a tablet, security at the door.
- **Clips:** `HK/AS_TypingStanding`, `HK/AS_WorkingOnPC` (the pelvis sits about 57 cm high, 27 cm behind the root), `HK/AS_WorksOnTablet`, `/Game/Animations/Library/AnimationsLibrary4/AnimationsBundle3/DetectiveAnimations/Animations/AS_OfficerRadiosIn`.
- **Camera:** 28 mm, height 165, a slow push down the middle, (-10500,5420,165) to (-10500,5120,160), toward the mimic board.
- **Screens:** NEW emissive material `M_OpenScreen`: a moving line and the painted Harlow map from `/Game/Survival/UI/Map`, grey turning green. No letters.
- **Sound:** `UB/Computer_Science_Lab-001`, `UB/Radio_Noise-001`, relays.
- **AR (at 50.0):** «وسهر عليها رجالٌ ونساء، ليلًا ونهارًا.»
- **EN:** "Men and women kept them alive, day and night."
- **Out:** the operator looks at the lever; cut on her look.

**12. The lever | 0:54.5-0:58 | Set, then tower**
- (a) 1.8 s: 85 mm, her hand, `ST/AS_UseLever`, lamps change from red to green across her face.
- (b) 1.7 s: 35 mm from below, the fan rotor starts, light through the blades.
- **Sound:** `/Game/Survival/Audio/SFX/PurifierStart`, ST3 `/Game/Assets/MusicList/ST3_First_Breath_Above` on the first turn.
- **Out:** the turning blades cut to:

**13. The first breath | 0:58-1:04 | Park edge (-300,2100), dawn**
- **Who:** 20 people looking up; mother and girl in front. The mother takes the girl's mask off, then her own. The girl breathes in.
- **Clips:** NEW `AS_OpenMaskOff`; the rest Lyra idles at different offsets.
- **Camera:** 50 mm, height 105 on the girl, then rises and widens to 24 mm at height 900, showing the tower and three more towers with green lights in the distance.
- **Effects:** key fog density from thick to thin over 3 s; `M_AirWave` (`/Game/Survival/World/Air/M_AirWave`) dome growing from the tower.
- **AR (at 59.4):** «فعاد الناس يتنفّسون.»
- **EN:** "And people could breathe again."
- **Out:** hold on her breath. A single gunshot. Hard cut.

### PART 3: ORDER IS LOST (64-86 s)

**14. The first shot | 1:04-1:08 | Same park gate, overcast, ST_B turning to ST_C**
- **Who:** a queue for filters. A gang man has fired one shot into the air and people drop to the ground. The bear, older and dirty, under his boot.
- **Clips:** `ST/AS_DeathKnees` first 0.8 s for people dropping, `LY/Locomotion/Rifle/MM_Rifle_Idle_ADS` with the arms raised in Sequencer.
- **Camera:** 28 mm, height 20, boot and bear in front, crowd behind.
- **Effects:** `GF/MuzzleFlashes/AR/NS_Muzzle_AR_01`.
- **Music:** T5 `/Game/Assets/MusicList/T5_Command_Of_The_Iron_Gate`.
- **AR (at 65.0):** «لكنّ الخوف لا يُنقّيه شيء.»
- **EN:** "But nothing can filter out fear."
- **Out:** the boot steps out of frame; cut on the step.

**15. The street is taken | 1:08-1:14.5 | East avenue, y 4500 to 1500, ST_C, dusk, fires. One take**
- **Who:** 10 gang men. The pickup (`/Game/AbandonedCars/Vehicles/Blueprint/BP_Pickup`) rolls at 350 cm/s with a man firing from the back. Two smash a shopfront at (4310,2640). Two carry crates. One man is beaten down.
- **Clips:**
  - `CS/AS_ShootingThroughHatch`, `CS/AS_ShootingFromAssaultRifle`
  - `ST/AS_MeleeBatSwing`, `ST/AS_MeleeOverhead`
  - `LY/Locomotion/Rifle/MM_Rifle_Jog_Fwd`
  - `/Game/Animations/Locomotion/MC_Sample/Animations/Fight/am_Ready_Fight_02_Kickdown_A` / `af_Ready_Fight_02_Kickdown_B`: use men for BOTH roles, both from the 50 people
- **Camera:** 28 mm, height 170, handheld, walks backward in front of the pickup, pans to the window, returns.
- **Effects:** pane swap + `GF/ImpactFX/Glass/NS_Impact_Glass_High`; `RF/06_BurningObjects/NS_BurningObject_Med` on `/Game/Environment/Buildings/Assetsville/Meshes/StreetProps/SM_wreck_01`; muzzle flashes.
- **Banner:** `/Game/Survival/World/Haven/Signs/MI_Shop_Gang_Citadel`.
- **Sound:** `/Game/Survival/Audio/SFX/WeaponPack/GunFire/SW_GunFire_01` to `08`, `UB/Explosion_Glass-001`.
- **AR (at 69.0):** «سقط القانون، وصار الحكم للسلاح.»
- **EN:** "The law fell, and the gun took its place."
- **Out:** the shooter turns his rifle to the lens; muzzle flash = white frame.

**16. The control room dies | 1:14.5-1:19 | Set, EXACTLY the camera of shot 11**
- **Who:** the door is kicked in, security falls, 3 men fire into the desks. The operator crawls under the desk; no one shoots a woman on screen.
- **Clips:** `/Game/SampleAnimationPack/Animations/Door/AS_M_Tense_Unarmed_OpenDoor_QuickTimeKick`, `ST/AS_ShotFallBack`, `LY/Actions/MM_Rifle_Fire`. The kicker is one of the 50 people, because Quantum bodies do not take this clip.
- **Effects:** `NS_Impact_Electric_High` on 5 screens, screens to black one by one, only the red lamp is left.
- **Narrator:** none. The guns speak.
- **Out:** the last screen dies = black for 6 frames.

**17. The towers go dark | 1:19-1:26 | High over the park, night**
- **Camera:** 35 mm, (-1500,-1200,2600) looking at (835,3475,1800), very slow pull back.
- **Action:** the near fan slows and stops, its lamp dies. Then the five far ones, 0.7 s apart. The fog comes back over the streets.
- **Sound:** each tower dies with one low hit, `PurifierHum` running down. `/Game/Survival/Audio/SFX/TowerAlarm` once, broken off.
- **AR (at 80.4):** «وانطفأت المحطات... واحدةً بعد أخرى.»
- **EN:** "And the stations went dark... one after another."
- **Out:** the fog fills the frame, white-grey, then black. Film ends at 85.0; 1.0 s black in silence with wind only. This covers the handover to live.

### PART 4: ERIC (86-103 s, LIVE, `LS_OPEN_Forest`, Map_World)

**18. The forest | 1:26-1:32 | Round (-248000,-26000), ground about z 2260, clock 6.15, light fog**
- **Camera:** 35 mm. Starts in mist between trunks at height 420, (-246800,-26900), glides down to height 60 at (-247650,-26250). No people. A shape lies in the grass.
- **Sound:** birds from `/Game/Environment/Sky_Weather/UltraDynamicSky/Sound/Environment/Forest_Example/Waves/Birds/`. S1 `/Game/Assets/MusicList/S1_The_Long_Cold_Between`, solo cello.
- **Out:** the glide ends on his back; cut on his breath.

**19. He opens his eyes | 1:32-1:36.5**
- **Who:** the REAL Eric (binding name `Eric`) on his left side. `ST/AS_SleepByFire` looping.
- **Camera:** 85 mm, height 28, distance 110, locked, dew and grass in front. The eyes open at 1:34.4.
- **AR (at 93.0):** «وهنا... تبدأ قصتنا.»
- **EN:** "And here... our story begins."
- **Out:** he pushes up; cut on the movement.

**20. Alone | 1:36.5-1:43**
- **Who:** Eric, `ST/AS_WakeByFire` (3.3 s, ends standing), then 3 s of looking round. Bottle `/Game/Survival/HandTools/SM_BigBottle` beside his left hand.
- **Camera:** 28 mm behind him, rises with him from height 50 to 190 and ends EXACTLY on the gameplay camera's place, angle and field of view. The bars open to full frame in the last second.
- **Title:** SECOND BREATH / النَّفَس الثاني at 1:38.5-1:42, in the ChapterCard lettering.
- **Out:** no cut. The player has control.

### Script rows
Conversations `NAR_OPEN` (ids NAR_OP_010 to 100, `at=` as above) and `NAR_OPEN_END` (NAR_OP_110, `at=7` from the start of the live sequence).

The shot 17 line starts at 80.4 because the voice must finish before the black. All times are my estimate from the present narrator pace, about 1.6 words a second. Record first, then lock the picture to the real lengths.

**Mia's version:** the same film (shots 1-17), then «وهنا... تبدأ قصتنا» over a 5 s shot at the head of `LS_P_MIA_Boiler`.

## 3. NEW CLIPS TO MAKE IN BLENDER (6 jobs, 8 files)

`Tools/Anim/make_story_anims.py`, Lyra skeleton, every finger posed. Clips on the Lyra skeleton play on the 50 people, the gang bodies and Eric/Mia.

| Clip | What the body does | Length |
|---|---|---|
| `AS_OpenCough` | Standing. Two dry coughs from the chest, right fist to the mouth, shoulders jump. Opens the hand, looks at the palm, closes it | 3.5 s |
| `AS_OpenTurn` | 0-4.5: staggers 2 steps, hand to the throat, knees, onto his side, one hand clawing the ground, still. 4.5-10.5: hand jerks, back arches off the ground, elbows bend the wrong way out, up on all fours, head last, stands crooked, lunges | 10.5 s |
| `AS_OpenTackle_A` / `_V` | A runs in and drives his shoulder into V's chest; V goes back over his heels with his forearm under A's chin; both down, A on top. `Tools/Anim/pairlib.py`, one shared origin | 3.5 s |
| `AS_OpenPull_A` / `_V` | Loop on the female run. A's left arm stretched back and down; V (child height) runs with the right arm up, body leaning back, head over the shoulder, bear in the left hand | 1.2 s loop + 1.5 s bear drop |
| `AS_OpenLookBack` | Run cycle with the head and chest turned back over the shoulder for 0.8 s, arms wider. Male and female from the MC runs | 2 s |
| `AS_OpenMaskOff` | Mother kneels, both hands to the child's mask, lifts it, then her own; shoulders drop in a long breath out | 4 s |

**Skeleton step, lower risk than the scouts proposed.** The UE5 set of infected clips (`UE5_Zombie_*`) sits on `/Game/Characters/Zombies/Modular/Demo/Characters/Mannequins/Meshes/SK_Mannequin`, a copy of the standard mannequin. The 50 people already list several other packs' copies of that skeleton.
- Add this one to their CompatibleSkeletons instead of the UE4 one. The father can then run as an infected.
- It is not in the lists I read (CasualPackV2 Man2, CasualPackV1 Kid_001). Not tested.

**Retarget** (`Saved/SurvivalRetarget.txt`): `/Game/Fab/Motifect_Locomotion_Motion_Pack/run_panic_Anim`, `stumble_recover_Anim`; `/Game/Fab/Motifect_Combat_Motion_Pack/knockdown_fall_Anim`.

**New sounds** (`Tools/Voice/game_sfx.txt`): crowd panic near; crowd panic far; woman's scream x2; child's scared breath; human cough x2 (the library only has a goblin cough); car crash; shopfront break; tower power-down; bones and cloth for the turn.

**Other new assets:** `M_OpenScreen`; a glass pane mesh; a grey-skin, pale-eye texture copy for Man2. His three materials p1-p3 are single atlases, and I did not check which one is the head.

## 4. CODE TO WRITE FIRST

1. **Quest step `film <Name> [Conversation]`:**
   - Plays `Content/Movies/OPEN_1.mp4` full screen through a media player. This needs the MediaAssets module in `Game.Build.cs`; it is not there now.
   - Starts the bark when the picture really starts, not when the step does.
   - Freezes and protects the survivor. Loads the forest behind it.
   - If the file is missing, logs it and goes on.
2. **Skip** for `film` and `cinematic`: hold Space / pad bottom button, hint after 4 s, modelled on `USurvivalEndCredits`.
   - It must stop the picture, the bark and the server's `CinematicEnds`.
   - `storykeys` and `freeplay` must press it, or every new-game test waits 100 s.
   - In co-op, both must hold it.
3. **Eyes shut** as a value the sequence can switch for shot 19. The sleeping code already shuts them in play.
4. **`tools/Cinematics/cinelib.py`:** the `Scene` class once, plus `crowd()` (lanes, seed, clip, offset, speed), `burst()` (a Niagara system at second N), `mat()` (material parameter key), `shake()`.

Quest lines, P_ERIC (P_MIA the same with its own condition and ending):
```
clock 6.15
?!pro_mia film OPEN_1 NAR_OPEN
startat -248000 -26000 2260 180
stats 45 35 40
cinematic LS_OPEN_Forest NAR_OPEN_END 0.1
bottle 10
conv SC_ERIC_P1
```
- Take out `bark NAR_ERIC_P` and `fade 6.15 3`. The first tells Eric's secrets before the story does.
- `ERIC_P_010` "Where am I?" then answers the film naturally.
- For the rest of the removal, use the pipeline scout's list.

## 5. RISKS AND HOW TO AVOID THEM

| Risk | Answer |
|---|---|
| ModernCityMap01 looks wrong or old when opened | Day 1: open it and take 6 stills at the camera keys of shots 1, 2, 6, 8, 13, 17. Fallback: `/Game/Environment/Buildings/ModernCity/ModernCityEnvironment01/Maps/ModernCityMap_Night` for more shots, or a dressed hospital scene at D2 |
| Shop signs with real brands or a religious shape | Read all 14 `SM_ShopSign*` textures in the stills; hide or repaint |
| Clones in the crowd | 50 people, 60 seats: no twin within 8 m. Random offset, rate 0.92-1.08, scale 0.96-1.04. Smoke and backlight |
| Feet slide | Measure each run's speed from its root-motion twin; one number per clip in `cinelib` |
| The turn looks cheap | It carries the film. Make it first and show the owner. If it fails, stay on the hand and the shadow and show the face only for the last 12 frames |
| Tackle bodies pass through each other | Camera behind the car bonnet, contact covered; never film it from the side |
| Quantum gang bodies do not take MC or Sample clips | Only `ST`, `CS` and `LY` clips on them, as listed; the rest go to the 50 people |
| Quantum people are two meshes | Spawn both on the same transform with the same clip and offset; the leader-pose link does not exist in a sequence |
| Movie Render Queue is unproven here | Test 5 s first. Fallback: the proven `rec=` frame dump; it needs the game running in this map |
| Visible join from film to live | 1 s of black, wind running through it, and the live part held on black until the cells round Eric are ready |
| Film quality | Render 2560x1440 at 30 fps. About 85 s at 25 Mbit/s is about 265 MB |
| Music is four tracks glued together | Cut with the listed tracks, then order one custom 103 s piece. Confirm the Eleven Music licence before the trailer |
| Rating | No blood on people, no child hurt, no bite seen, no woman shot |
| Canon | «يوم الرماد» stays true as the day the towers died. Fix `00_Story_Bible.md` section 3 so the first wave comes BEFORE the towers. Lines NAR_C06, C13, C14 and C15 can stay. NAR_C13 "here the Ash was born" stays true only if the Ash is not the same thing as the first virus |

## 6. ORDER OF BUILDING

1. Owner says yes to: virus before the towers; film + live; the father turning in front of his daughter.
2. Copy the map, clean it, take the stills. **Stop if the street does not hold up.**
3. Skeleton list, retargets, one body check each.
4. `cinelib.py`, then a 6 s test of shot 6 with 20 people + 8 infected. **This is the second gate.**
5. `AS_OpenTurn`, `AS_OpenCough`; build shots 2-4; show the owner. **Third gate.**
6. Record the 11 lines in both languages; put in the real lengths.
7. Build a grey version of all 17 shots, stand-in clips allowed, with voice and temporary music. Lock the cut.
8. The other clips; tower and control-room set; shots 10-13 and 16-17 (static, safe).
9. Shots 1, 5, 7-9, 14-15 at full quality.
10. `LS_OPEN_Forest` live; match its last frame to the gameplay camera.
11. Code of section 4: skip first, then film step.
12. Final render, sound mix with ffmpeg from a cue sheet, final music.
13. Remove NAR_INTRO and its voices; `check_story.py`; new game as Eric, as Mia, and in co-op; packaged build.

## 7. TRAILER SHOTS

- **First choice:** 6 (the poster), 4 (hook: end on his eyes), 13, 17, 19-20.
- **Second:** 8, 11 cut against 16 (same frame, alive and dead), 15.
- **A 12 s teaser from these alone:** 2, 4, 6, 17, 19.
- **Render these six again without the 2.39 mask** for vertical and store crops: 4, 6, 8, 13, 15, 17.
- **Caution:** `Docs/Trailer_Script.md` asks for real gameplay only. Shots 1-17 are made in the engine but in a map nobody plays. Use at most 20-25 s of them and put play footage early.

## 8. WHAT DOES NOT EXIST TODAY

- Map_Opening
- The six clip jobs, the film step, the cinematic skip
- A media player in the game
- Letterbox in cinematics, timed effects in the builder scripts
- Moving screens
- Human coughs, crowd panic, women's screams
- A helicopter (I left it out)
- Pale-eyed versions of the 50 people

---

# WHAT THE PROJECT ALREADY HAS (scouting, 2026-12-23)

# pipeline
- PRESENT OPENING: it is not a Level Sequence | C:/Users/moham/Documents/Unreal Projects/Game/Content/Story/Quests.txt lines 87-106 (quest P_ERIC, 'prologue 0') | Running order: setflag pro_eric_on; 11 setflag gone_* (Hank and the villagers); line 88 `?!pro_mia dream NAR_INTRO`; line 89 `bark NAR_ERIC_P`; `startat -248000 -26000 2260 180` (a quest header saying where he spawns, not a timed step); `fade 6.15 3`; `stats 45 35 40`; `bottle 10`; `conv SC_ERIC_P1` (Eric wakes: ERIC_P_010, 012, 035); `bark SC_ERIC_N1`. No LS_* asset plays before the player gets control. The 'cinematic centred on Eric' is the dream's automatic camera on Eric standing in the forest.
- The same opening is also in Mia's prologue | Content/Story/Quests.txt lines 309-316 (quest P_MIA, 'prologue 1') | `?!pro_eric dream NAR_INTRO`, then `bark NAR_MIA_P`, `startat -100367 -246350 1547 180`, `fade 7 3`, stats, GasMask, filter, `dream SC_MIA_P1`, `cinematic LS_P_MIA_Boiler SC_MIA_P2 0.5`. The conditions ?!pro_mia / ?!pro_eric stop a replay when the story moves a solo player into the other prologue. With two players both prologues run at once, each scoped to its own survivor (ASurvivalStory::ScopeFor / InScope), so each would start its own copy of a new opening.
- Narrator conversation NAR_INTRO (to go) | Source: Tools/Story/script/3_story_a.txt lines 3-9; English: Tools/Story/english/lines_en.txt lines 154-159; exported: Content/Story/Dialogue.tsv lines 201-206 and Dialogue_en.tsv lines 201-206 | Six lines, NAR_IN_010..060, speaker الراوي: Harlow was choking and Horizon promised air; sixteen 'Breeze' towers; 14 March explosion, ash, all towers dark; those who breathed it rose grey; a soldier sealed a hospital gate with a nurse behind it; two years later two strangers. Older working copies: Tools/Story/msa/3_story_a_1.txt and msa/dirs_1.txt lines 155-156.
- Voices of the present opening | Content/Survival/Audio/Voice/AR and /EN: V_NAR_IN_010..060.uasset; WAV sources Assets_Source/Voice/AR and /EN: NAR_IN_010..060.wav | Arabic lengths 6.0, 6.7, 11.0, 4.2, 9.2, 9.6 s (46.7 s); English 5.4, 5.5, 9.8, 3.9, 7.8, 8.6 s (41 s). In a scene or dream each line waits for a key press (Space/E/click); nothing advances by itself. The follow-up intros NAR_ERIC_010..030 and NAR_MIA_010..030 are voiced in both languages too.
- Code that plays the dream | Source/Game/Story/SurvivalStory.cpp about 578-592 (case Conv/Radio/Dream); Source/Game/Player/SurvivalPlayerController.cpp: ClientPlayStoryConversation_Implementation (~6834), UpdateSceneCamera (~6455-6825), SetDreamFx (~6283); haze and letterbox in Source/Game/UI/SurvivalDialogueUI.cpp BuildUI (~279) | A dream runs as a Scene with bDream: one 'cu push' slide of 16 s onto DreamRememberer (or the player's own survivor, as here, because only the narrator speaks), saturation 0.45, warm gain, bloom 2.2, vignette 0.95, grain, f/2 focus, a warm haze widget and muffled effects. This code is shared: `dream SC_MIA_P1` and the FB_* memories use it, so it must stay.
- Only one C++ reference to NAR_INTRO | Source/Game/World/SurvivalMusicSubsystem.cpp line 51, table SceneMusic[] | { NAR_INTRO -> S1 } = Content/Assets/MusicList/S1_The_Long_Cold_Between.uasset (90 s). Stinger ST10 also plays for every Dream. Docs mention NAR_INTRO at Docs/Puzzle_Quests.md lines 195 and 200. SW_Stinger_StartGame plays in HideCharacterSelect just before the opening.
- Clean removal list | Files above | (1) Quests.txt: replace line 88 and line 309 (keep the conditions) and decide on line 89 `bark NAR_ERIC_P` / line 310 `bark NAR_MIA_P`; fix the comment on line 87. (2) Remove the NAR_INTRO block from script/3_story_a.txt and its rows in english/lines_en.txt, then run Tools/Story/export_script_dialogue.py and export_dialogue_en.py: the TSVs are generated, do not edit them by hand. (3) Remove SurvivalMusicSubsystem.cpp line 51 (needs a build). (4) Delete the 12 V_NAR_IN_* assets and 12 WAVs, otherwise they still cook (/Game/Survival is in DirectoriesToAlwaysCook). (5) Run Tools/Story/check_story.py (it writes Saved/story_report.txt). Quests.txt, Dialogue*.tsv, 1_eric.txt and lines_en.txt already carry uncommitted work.
- Old saves survive the change | Source/Game/Story/SurvivalStory.cpp ASurvivalStory::RestoreState (2465) | Each saved quest keeps a step fingerprint (StepPrint). When Quests.txt changes, the step is found again by its content; if it is gone, it goes back to the nearest earlier waiting step with a marker, else to step 0.
- How a new game reaches the opening | SurvivalGameMode.cpp SpawnSurvivorFor (129); SurvivalStory.cpp GetPrologueStart (2064), OnSurvivorJoined (2076); SurvivalPlayerController.cpp HideCharacterSelect (~5788); UI/SurvivalLoadingScreen.cpp BeginArrival / Tick | Character select -> survivor spawned at the prologue's startat -> StartQuest(P_ERIC or P_MIA). The loading screen stays until preload, streaming around the survivor and ground are ready (180 s limit). It waits only for the survivor's place, not for any distant opening location.
- The owner's written brief for the new opening | Docs/Story/Prologue_Survival_Chain.md line 138, '## The new opening of the game (2026-12-22, the owner)' | Same four parts: the narrator explains and everything he says is SHOWN; the last words are 'and here our story begins' over Eric in the forest. Docs/Trailer_Script.md (v1.2) is a separate 85 s, 25-shot trailer list; its rule is real in-game footage only, 75-90 s, hook in the first 5 s, no logo first.
- The `cinematic` quest step | Parsed at Source/Game/Story/SurvivalStoryData.cpp 478-484; run at SurvivalStory.cpp 824-922; header comment in Story/SurvivalCinematic.h | `cinematic <LS name> [conversation] [seconds]`. Waits up to 30 s for World Partition cells within 40 m of the survivors, then sends ClientPlayCinematic to every player in scope; the conversation starts as a Bark after the given seconds; the step ends at sequence length + 0.2 s; then the player is turned toward the next step that has a marker. If the asset or a living player is missing it logs 'skipped' and goes on.
- SurvivalCinematic::Play | Source/Game/Story/SurvivalCinematic.cpp 58-318 | Loads /Game/Survival/Cinematics/<Name>. Creates a ULevelSequencePlayer: no movement or look input, HUD hidden, ForceKeepState on finish. Bindings named exactly Eric / Mia / Star are swapped for the real survivors via SetBinding; one not in the world keeps its stand-in. Everything ends by one world timer of the sequence's length: Stop, EndCinematic, HUD back, actor destroyed, view back to the pawn. Per-scene tables are hard-coded: FloorScenes (LS_C15_School) and QuietScenes (hides shopkeeper-class people within a radius; LS_C15_School and LS_C01_Meeting, both 2500 cm).
- What happens to the survivor's body | Source/Game/Player/SurvivalCharacter.cpp BeginCinematic (7285), EndCinematic (7307); SurvivalStatsComponent.cpp ~265 | Only a bound survivor gets BeginCinematic: third person, mesh moved to the actor pivot (feet), capsule collision off, movement disabled, gas mask hidden, no bad-air damage. EndCinematic stands him where the mesh was left. If the new opening binds no Eric, the player's pawn in the forest is NOT frozen or protected; it only loses input and the HUD.
- SKIPPING: does not exist for cinematics | SurvivalCinematic.cpp, SurvivalStory.cpp (searched for 'skip') | No key, no hint, no code skips a Level Sequence. Talk scenes and dreams can be pressed through. The only model for a skip is UI/SurvivalEndCredits.cpp: hint 'Space — skip' after 4 s, Space / Enter / gamepad bottom button, then PC->ServerCreditsDone. A skip for cinematics must stop the sequence and its done timer, clear CinematicEnds on the server, end the bark conversation, and deal with co-op.
- The sequences that exist | Content/Survival/Cinematics/ | LS_C01_Meeting 51.9 s, LS_C12_RoofUp 10, LS_C12_RoofKiss 39.5, LS_C15_Roof 60, LS_C15_School 53, LS_FN_AP1 17.5, LS_FN_AP2 14, LS_FN_B2 35, LS_P_ERIC_Light 15.5, LS_P_ERIC_Tower 26.5, LS_P_ERIC_Walter1 17, LS_P_ERIC_Walter2 39.5, LS_P_MIA_Boiler 21.4, LS_P_MIA_Sun 26, LS_MenuPush (menu camera, 80 s loop). None shows an outbreak, a crowd fleeing, a working station with staff, or gangs wrecking. LS_P_ERIC_Tower and LS_P_MIA_Sun are built by 'make_openings.py' but play LATER in the prologues (Quests.txt lines 269 and 342); they are not the game's opening.
- How sequences are built | Tools/Cinematics/: make_openings.py, make_light.py, make_walter.py, make_c01_meeting.py, make_c12_roof_kiss.py, make_c15_roof.py, make_c15_school.py, make_fn_ap.py, make_fn_b2.py, make_p_mia_boiler.py; heroes_in_sequences.py renames bindings in place | Editor Python. make_openings.py has the fullest helper class, Scene(name, end, centre): person(), prop(), prop_keyed(), camera(), light(), cuts(), and loops()/ahead()/deg(). 30 fps. Each script copies the helpers; there is no shared module. The script DELETES and recreates the asset, so hand edits in Sequencer are lost. The menu scene is a level build: Tools/WorldGen/make_menu_scene.py (not in Tools/Cinematics), run in the editor on Map_MainMenu.
- People and clips in a sequence | make_openings.py Scene.person() | A SkeletalMeshActor spawnable with a transform track for the feet (yaw + MESH_YAW taken from BP_Survivor_Eric) and a skeletal animation track with clips on alternating rows; each section needs params.force_custom_mode = True because the survivors' anim instance is native. Extra cast use whole meshes such as /Game/Characters/NPCs/CasualPackV2/Characters/Kid2/Meshes/SK_Kid2_UE5 and .../Old2/Meshes/SK_Old2_UE5. Walk clips are no-root-motion (am_Loco_Walk_Fwd_NoRM), so position keys must match the stride (140 cm/s used for walking). There is no crowd helper.
- Props, guns, fire, light | make_openings.py prop_keyed(); make_walter.py; make_light.py fx() and EXPO_BIAS | Held things: StaticMeshActor spawnable + MovieScene3DAttachTrack to the person's binding (hand_r, or the mesh with keys from a Blender JSON). Fire: NiagaraActor spawnable, e.g. /Game/VFX/Fire/RealisticFirePack/VFX/FX/03_Campfire/NS_Campfire_High. Point lights in lumens. Exposure per camera through post_process_settings.auto_exposure_bias.
- Track types actually used | All LS_*.uasset scanned, and all Tools/Cinematics scripts | Only transform, attach, skeletal animation, spawn and camera cut tracks. There is NO audio, fade, event, sub-sequence/shot, camera shake or time-dilation track in any sequence. Anything like that would be the first here, although SurvivalCinematic.h says props, sounds and fades play as made.
- Camera conventions | make_openings.py Scene.camera(), cuts() | CineCameraActor spawnables, one per shot, keys (time, position, look-at point) turned into rotation; focal lengths 26-50 mm in make_openings.py (85 mm for the far fire in make_light.py); sensor 36 x 20.25 (16:9); focus method DISABLED (no depth of field in cinematics); slow pushes, no shake; one CameraCut track. Lessons in memory survival-cinematics.md: over-the-shoulder cameras need 100+ cm and 45 degrees; aim 85-110 cm high for kneeling or seated people.
- Lines, subtitles and voice in a cinematic | Script field 5 `at=<seconds>` in Tools/Story/script/*.txt -> Dialogue.tsv column 8 'Shot'; UI/SurvivalDialogueUI.cpp (ShowAt ~400, PlayVoice 106); SurvivalPlayerController.cpp IsTimed (~6847) | Lines are not in the sequence. The conversation runs as a Bark; each `at=` line appears at that second of the bark (after the step's start delay), in both languages, on the world clock. Voice asset by line id: /Game/Survival/Audio/Voice/{AR|EN}/V_<LineId>; the subtitle stays at least voice length + 0.35 s. Timed conversations take the place of a line already on screen. A sequence rendered by itself therefore has no voice and no subtitles.
- MUSIC GOTCHA: a cinematic's conversation does not start its scene music | SurvivalMusicSubsystem.cpp OnConversationStarted (518-526) | Barks return at once, and the cinematic step always plays its conversation as a Bark. So SceneMusic entries for cinematic conversations (SC_ERIC_P4 -> T2, SC_C01_A -> S2, SC_MIA_P5 -> T9 ...) do not fire there. UI/SurvivalEndCredits.cpp shows the way round: call Music->OnConversationStarted(name, Scene) directly and OnConversationEnded at the end; otherwise use an audio track in the sequence.
- Faces | Player/SurvivalFaceAnimInstance.h; Tools/Face/make_face_clips.sh; SurvivalDialogueUI.cpp StartFace | Eric and Mia: a Speech2Face clip per line, /Game/Survival/Animations/Face/{AR,EN}/FA_<LineId>, plays inside cinematics when that speaker is found. Casual/Business pack NPCs: jaw by loudness only, driven on world NPCs (ASurvivalShopkeeper), not on a sequence's own spawnables. A narrator drives no face. Nothing exists for fear, screaming or a 'turning' face.
- Contact animation rule | Memory feedback-cinematics-in-blender.md; Tools/Anim/pairlib.py, cine_import.py, make_<scene>_anims.py; clips in Content/Survival/Animations/Cinematic (29 clips: C01, C12, C15, Menu, School, Walter) | The owner requires every clip where people touch each other or a thing to get a Blender pass on the real bodies. Set the clip's retarget_source_asset to the body it was made on; the FBX armature must be named exactly 'root'.
- World streaming during a cinematic | Engine PlayerController.cpp GetStreamingSourceLocationAndRotation (3714); SurvivalStory.cpp 830-850 | The streaming source is the current view target, and the pre-roll wait covers only 40 m round the survivors. Project lesson (memory, 2026-11-29): a camera about 1 km from the player filmed an UNLOADED world, with no tower and Niagara/lights culled. The game has no own streaming source: SurvivalStory.cpp uses only a query. So city, station and gang shots cannot simply be cut to from the forest (B4) start.
- Existing way to change place between shots | Quests.txt lines 1223-1227 (LS_FN_AP1 -> place -> LS_FN_AP2); `place` step in SurvivalStory.cpp (~1542, HoldUntilFloor) | `place x y yaw [z]` moves the players under kept black until the floor has streamed in, then the next cinematic plays. `fade keep` and `timecard` are the other blacks; a timecard's black lasts 7.6 s but its step ends at 7 s, so `wait 1` is needed after it.
- Checking tools: stills | SurvivalPlayerController.cpp dev words (snap= line 966, cine= 1653); SurvivalCinematic.cpp 'cineshots' | Words go in Saved/SurvivalDevStart.txt. `cine=N:LS_Name` plays a sequence N s after landing with its cameras (it does not start the conversation; add `playconv=ID@bark` as audit_live.py does). `snap=2` = a picture every 2 s, `cineshots` = the last frame and one after play resumes. cinerun.sh and cinerun2.sh are not in the repo, only in an old temp folder: C:/Users/moham/AppData/Local/Temp/claude/d738445886ea84ec/1ac61fd8-82ae-4cf5-86cd-a5a9378fa13a/scratchpad/.
- Checking tools: film | SurvivalPlayerController.cpp 837-965 (`rec=FPS recfrom=S recto=S`); Tools/Anim/audit_live.py (shoots facecine, facecine2 film a cinematic); Tools/Video/capture_short_bridge.py | rec= slows game time and saves every frame without UI to Saved/DevShots/Rec/Rec_NNNNN.png; ffmpeg makes the MP4. No sound and no subtitles. capture_short_bridge.py launches UnrealEditor.exe Map_World -game at 2560x1440 this way. Leave out followcam= so the sequence's own cameras are used. MovieRenderPipeline is enabled in Game.uproject (line 102), but no Movie Render Queue script exists in the project.
- Gotchas when building | Memory survival-cinematics.md, feedback-cinematics-in-blender.md; comments in Tools/Cinematics | Scripts that trace the ground must run in the open editor with Map_World loaded (bake request `exec py <path without spaces>`; make_light.py reads the heightmap instead). A spawnable's spawn-track keys do not hide it: keep it under the ground until it enters. Camp pack clips face 180 degrees the other way. unreal.Rotator(a,b,c) is roll, pitch, yaw. Hold jump keys CONSTANT. The editor pose preview without PIE does not animate. import_story_anims.py deletes and re-imports AS_* clips, so sequences using them must be rebuilt. World NPCs are unreliable extras: use the scene's own spawnables and hide the world's people.
- Gotchas when testing | Memory anim-audit-recipe.md, survival-cinematics.md; SurvivalPlayerController.cpp 4709-4725, 5369 | A 'pick' run overwrites Saved/SaveGames/*.sav (restore them) and SurvivalDevStart.txt must be deleted afterwards. `storykeys` presses only through scenes and dreams, so an unskippable opening would make every new-game test wait through it; `freeplay` / `skip=P_ERIC` jump the quest to its end 2 s in, but nothing there stops a sequence already playing. quest=X:N can start before the place streams in: add a temporary `wait 60 # TESTWAIT`. In PIE cinematics once ran at about 2.4 fps.
- Time of day and light | Quest steps `clock`, `fade <hour>`, `timecard <hour>`; ASurvivalGameState::SetTime | The clock belongs to the game, not the sequence: no sequence keys the hour or weather. Shots at different hours need separate cinematic steps with the clock moved under black, or new code. Night faces need little exposure bias (0.5; 1.5 or more looks like day).
# places
- There is one real game level | /Game/Survival/Maps/Map_World (World Partition, actors in Content/__ExternalActors__); title scene in /Game/Survival/Maps/Map_MainMenu | The city, 16 plants, lab, hospital, citadel, gang places and Eric's forest are all in Map_World, 4 x 4 km. World cm = heightmap metres (hm) x 100 - 408000; north = small y, east = large x. Dev word goto= takes hm metres, cams= takes world cm. No cinematic-only map exists. The old Map_Survival is archived in G:/GameArchive.
- World Partition ranges (decoded by me from the bytes of Map_World.umap, not read in the editor) | Content/Survival/Maps/Map_World.umap; memory/survival-performance.md | Main partition: cell 128 m, loading range 512 m. HLOD partition: cell 512 m, loading range 1024 m. The performance note says 0 HLOD actors are built, so beyond about 512 m from the streaming source buildings are simply absent. A true long-distance skyline of the whole city is therefore not available today.
- Camera jumps between far places will show unloaded world | Source/Game/Story/SurvivalStory.cpp:824-849 (step Cinematic); memory/survival-cinematics.md (LS_P_ERIC_Light) and survival-city.md | Before a cinematic the step waits at most 30 s, and only for cells within 40 m of the SURVIVORS, not the cameras. Nothing preloads the next camera place in the middle of a sequence. Notes: a camera about 1 km from the player filmed an unloaded, washed-out world; town/city areas took about 40 s to stream after landing in PIE; packaged downtown is faster, but teleports still hitch. No WorldPartitionStreamingSourceComponent is used anywhere in Source/Game. The A+ ending was split into two sequences (LS_FN_AP1, LS_FN_AP2) with a `place` step under black for exactly this reason.
- Polluted look follows the pawn, not the camera | Source/Game/World/SurvivalSkyDirector.cpp:134-150 (GetAirAt with Local->GetPawn()), UpdateSmog, PoisonGrade | Yellow grade, vignette and heavy fog depend on where the player's pawn stands. With Eric in B4 (clean) a camera in the city gets the clean grade; with the pawn in B2/D2 it gets the poison grade. Underground check and snow also use the pawn. The per-block smog volumes show over every block whose purifier is off and are kept level with the pawn's height.
- Time and weather control exist | Source/Game/Core/SurvivalGameState.h: SetTime, SetPace, GlideTo, SetWeather(kind, bHold, blend; 0 = instant), ReleaseWeather; quest steps `clock <hour>`, `fade`, `weather <Kind|auto> [seconds]` | 8 weathers: Clear, PartlyCloudy, Cloudy, Overcast, Fog, LightRain, Rain, Storm. Map_World uses Ultra Dynamic Sky + Ultra Dynamic Weather, and SurvivalSkyDirector writes Time of Day and weather overrides every tick, so a Sequencer track on UDS/UDW would probably be overwritten. The clock is global: one shot cannot be day and the next night without calling SetTime between them. UDW ash/dust: a Dust override is driven only by the poison level.
- Ruined city grid and crossings | Tools/WorldGen/make_city.ps1, places_city.txt, Out/City_Preview.png | 260 crossing tiles, streets every 144 m. Tile origins at x = -295000 + 14400*i and y = -382400 + 14400*j; tiles are 16 m, origin at a corner. B2 Downtown (skyscrapers) x -291900..-210200, y -294300..-212800. Usable downtown crossings: (-251800,-252800), (-266200,-238400), (-237400,-267200), (-223000,-224000). B1 Old Quarter y -381000..-299000; B3 suburbs of whole houses x -291500..-210200, y -207800..-126600; C3 Riverside x -205300..-55500, y -208000..-126600. Ground about z 1370-1450. The B2 plant square is x -258140..-252074, y -248650..-244650, beside the first crossing.
- What the city looks like now | Docs/Steam/Screenshots/01_poisoned_city.png (viewed) | Buildings are Ruined_Modern_Buildings shells, solid inside, no working interiors or lit windows; roads are dark cracked asphalt with moss and puddles (MI_HighwayRoad); about 1,355 wrecks, 4,900 debris props, rubble heaps, barricades, curbs, lamps. At street level inside the citadel it reads wide, flat and empty. It suits 'after the fall' and fog, not 'before'. Two places are whole: the lab campus and hospital use intact ModernCity buildings.
- No intact or clean city street exists in Map_World | places_city.txt, places_lab.txt, make_hospital.ps1 | Nearest clean things: B3 suburb houses (ResidentialHouses, 188), Haven village, country roads. A block could be dressed, but every road tile, wreck, decal and ruin of that block would have to be replaced or hidden, and those same actors are the playable world. Better on a separate map.
- Best clean city street: ModernCityMap01 and its night version | Content/Environment/Buildings/ModernCity/ModernCityEnvironment01/Maps/ModernCityMap01.umap (16.8 MB), ModernCityMap_Night.umap (28.9 MB), OverviewMap01.umap | Checked by reading asset references and applying the project's CoreRedirects: 150 (day) and 148 (night) references exist; the single 'missing' one (SM_Bush) may be an artefact of my text scan. Contains BP_MBuilding01-05, BP_MCar01-03, SK_ConstructionTruck01FullyRigged, shops with signs and awnings, cafe tables, phone boxes, ATMs, traffic lights and signs, benches, trees, bins, CineCameras and a LevelSequence. It also references BP_MMetroEntrance, which must be hidden (no underground stations). I did not open it, so size, look, frame rate and shop sign texts are unchecked.
- Intact skyscrapers for a skyline | Content/Environment/Buildings/ModernCity/SkyScrapersPack01 (12 towers per Docs/World_Fill_From_Unused.md; AssetPreviewMap01.umap) | Meshes and materials are present, 689 MB. The pack's city sample map is gone (only SampleMap01_BuiltData remains). Can be put round ModernCityMap01 as a background.
- Other pack maps with city streets or public places | Content/Environment/... | Landscape/Brushify/Maps/Urban/UrbanBuildings.umap (72.8 MB; BP_CityBlock_LowBuildings_01-03, S_Road; all references found; simple background blocks). Buildings/ResidentialHouses/Maps/ResidentialHouses.umap + SubLevels (clean American suburb with roads and crossroads; about 12 possible missing). Buildings/ModernCity/USCapitol/Map/SampleMap.umap (a recognisable real landmark, wrong for Harlow). Buildings/ModernCity/Diner/Maps/Demonstration_01 and _02, RestaurantScene/Maps/Showcase, BankBuilding/Maps/Showcase01_Night, BowlingAlley/Levels/Showcase, Classroom/Maps/Classroom01 (interiors for turning scenes). CityBuildings/Hospital/Maps/Demonstration and CityBuildings/ShoppingMall/Maps/Demonstration (clean hospital and mall with real interiors and road outside).
- Industrial / wrecked pack maps | Content/Environment/Buildings/Industrial/FactoryDistrict/... | AbandonedFactory/Demo/Maps/Warehouse_02_old_street/Street_01_P.umap (old street with Morning, Night and Red lighting sublevels), Warehouse_01/Main_Warehouse_01_P, UrbanDistrict/Demo/Maps/Main/UADistrict_01_P (industrial yard, garages, covered cars, day and night sublevels), Gate/Gate_01_01_P, WarehouseMap/Demo/Maps/FactoryDistrictBundle_P, ConstructionSite maps. After redirects nearly all references exist; Warehouse_01_environment shows 146 not found (mostly brick textures in my scan) and needs a look. Memory says the FactoryDistrict demo is mostly blank backdrop boxes with one real hall. ModernCity/Warehouse/Levels/Showcase: complete industrial hall, 0 missing.
- Pack maps for halls and control rooms | Content/Environment/Buildings/Industrial/TreatmentStation/Map/TreatmentStationDemo.umap; SciFi/DeepWaterStation/Maps/DemoMapScalabilityEpic.umap and ...Cinematic.umap; Lab/Maps/Scene.umap; ModernCity/Modern_Office/Maps/L_Showcase.umap; ModernCity/LeartesStudiosOffice/Levels/LeartesOfficeProject.umap | TreatmentStationDemo is the industrial plant already copied into the lab. DeepWaterStation has SM_ScreensA01/A02 and SM_Terminal01, 88 references and 0 missing, but it is an undersea base (portholes, sea). Lab Scene: clean white laboratory, 0 missing. No pack map is a true plant control room. SubwayEnvironment/Levels/ShowcaseEnvironment exists but must not be used (underground).
- 16 purifier plants, exact coordinates | Tools/WorldGen/places_plants.txt (built by Tools/Plant/make_plants.py); assets /Game/Survival/World/PurifierPlant/ | Filter tower positions x,y (floor z). A1 -355775,-334650 (16738); B1 -252874,-334650 (1395); C1 -159534,-334650 (1526); D1 -99874,-334650 (1369); A2 -342874,-245350 (8200); B2 -252874,-246650 (1371); C2 -159874,-246650 (1400); D2 -97374,-246650 (1447); A3 -342534,-147650 (1997); B3 -252874,-147650 (1385); C3 -159874,-147650 (1291); D3 -97374,-147650 (1338); A4 -342534,-68650 (1798); B4 -252874,-68650 (1600); C4 -159874,-68650 (800); D4 -97374,-68650 (600). The control desk is about 2933 cm west of each tower (e.g. B2 -255807,-246650; C2 -162807,-246650; D4 -100307,-68650).
- What a plant looks like inside | Tools/Plant/make_plants.py; Docs/Steam/Screenshots/06_dead_plant_hall.png and 10_filter_tower_night.png (viewed) | Hall 20 x 12 x 8 m. Control room only 5 x 12 m: one SM_PlantControlDesk, SM_PlantMimicBoard, SM_PlantRelayCabinet, one lamp. Generator hall 15 x 12 m with one large detailed generator; roller door; diesel tank, transformer and pipe rack outside; the giant station beside it, 108 m, with 24 big fans (until 2026-12-26 a 27 m tower of 6 modules; both pictures still show that one). Walls are peeling OvergrownFactory concrete, so it reads as derelict even when on. Lamps: ASurvivalStationLight, red emergency lamp when off. No plant staff exist. D2's control room is Mia's den, with bed and drawings: do not film it as a working station. Spare unused props: SM_MonitorCRT, SM_ControlModule, SM_IndicatorLamp, SM_MasterKeySwitch, SM_BasementBoiler, /Game/Survival/Tripo/ServerRack/SM_ServerRack.
- The plant can visibly start up | Source/Game/World/SurvivalWorldBlocks.cpp:191 SetPurifierOn; World/SurvivalAirWave; quest step `setpurifier <block> on|off` | Switching on gives a clean-air wave out from the tower (8 s), lamps go on, smog volume over the block goes. Panel start-up in play takes about 90 s. At game start only A2, C2, D3, B4, C4 and D4 are on. The change is saved world state, so the opening must restore it. Docs/Steam/Screenshots/09_purifier_day.png still shows the OLD Tripo tower and is not a valid picture of today's plant.
- Lab and power station (C1) | Tools/WorldGen/make_lab.ps1, places_lab.txt; world x -207500..-166500, y -378000..-342000, ground z about 2200 | Intact glass tower BP_MBuilding05 at -183855,-367000, two BP_MBuilding01 at -187150,-360150 and -174350,-370850, south gate at about -179000,-344000, quarantine tents, army nests. West: whole TreatmentStation industrial plant (x -204600..-195400, y -370500..-356500), the largest real industrial set in the game world: tanks, pipes, walkways and an empty hall 36 x 36 x 18 m (x -203860..-200280, y -360030..-356450, floor 2220) holding two furnished white laboratories at about -202800,-358200 and -201350,-358200. CH13 'Horizon interior' at x -210000..-203400, y -368000..-357000.
- Hospital (D2) | Tools/WorldGen/make_hospital.ps1, make_portmercy.ps1; grounds x -106200..-79000, y -281600..-254400 | Four-storey CityBuildings hospital with real dirty interiors (x -96000..-89700, y -271300..-267400; front doors -93100,-267463; north entrance -92075,-270890; demo z0 = 1427). Triage tents, 12 parked ambulances at the front, a 28-car jam with ambulances outside the south and west gates, army checkpoint at the south gate at about -93400,-254600, floodlights, QuarantineZone signs. Best ready-made 'outbreak' place in Map_World. The clean twin of the same building is the Group House east of Haven, centre -69000,-75000.
- Malls, bridges, highways | places_citymall.txt, places_malls.txt, places_city.txt | Greenfield mall x -277400..-269300, y -289800..-276500; three smaller malls around (-244700,-290400), (-129400,-362400), (-129400,-232800). Four modern river bridges: (-279800,-157882), (-236600,-177476), (-193400,-185916), (-150200,-182327). No multi-lane highway, interchange or overpass exists: only 16 m city streets, a ring road and 2-lane country roads.
- Citadel (C2) and the gang places | make_city.ps1 Citadel(), places_gangs.txt, make_citadel_barracks.ps1 | Citadel centre -164600,-253600, octagon radius about 130 m, two-high container wall with razor wire, 4 gates, floodlights, gang cars, market, barracks, tents, HQ skyscraper. Banners at (-177900,-252300), (-163300,-240500), (-165600,-252600). Others: A2 Wolves mountain village, banners (-350000,-243900) and (-345200,-246200); D3 collectors (-84200,-188800); B4 Battalion 41 (-249000,-70700); C4 Harvesters farm (-169900,-77300). Guards are always-loaded actors with rifles, but they shoot only players; a gang wrecking scene must be staged with sequence actors.
- Eric's forest start (B4) | Content/Story/Quests.txt, quest P_ERIC: `startat -248000 -26000 2260 180`, then `fade 6.15 3` | Dense clean-air forest thickened by places_prologue_forest2.txt; axe stump -250800,-26500; camp fire -252000,-25900; stones -251250,-24750. Nearest buildings 400+ m north (B4 plant, Battalion tents), so nothing man-made is close. The present opening hook is `?!pro_mia dream NAR_INTRO` followed by `bark NAR_ERIC_P`; NAR_INTRO is 6 narrator lines (NAR_IN_010..060) in Content/Story/Dialogue.tsv.
- Distances between places (single map) | computed from the coordinates above | Forest start to B2 crossing about 2.3 km; to hospital about 2.9 km; to lab about 3.3 km; to citadel about 2.4 km. All far outside the 512 m range.
- Cooking | Config/DefaultGame.ini lines 18-21 | MapsToCook = Map_MainMenu and Map_World only; /Game/Survival is always cooked. A pack map used at runtime must be added, or its layout saved as a new map under /Game/Survival. Rendering to a video avoids shipping the maps. MovieRenderPipeline is enabled in Game.uproject; Content/Movies does not exist, so no video opening has been shipped so far.
- Archived maps outside the project | G:/GameArchive/Content/... | Downtown_West/Maps/Demo_Environment.umap (American main street, day/night sublevels), AssetsvilleTown/Maps/Demonstration.umap, SurvivorBase/Maps/Demo*.umap, IndustryPropsPack6/Maps/Showcase.umap, PostApocalypticCity/Levels, PostABundle/Maps, UndergroundTunnel/Maps/Demonstration.umap (not wanted). Many Downtown_West building meshes are still in Content/Environment/Props/Urban/DowntownWest/Assets (building_a, b, d, e, f, awnings, walkways). Restoring maps needs the owner's OK and the redirects.
# people
- Ordinary people: 50 different whole-mesh characters, the best crowd for shot 1 | C:/Users/moham/Documents/Unreal Projects/Game/Content/Characters/NPCs/{Business,CasualPackV1,CasualPackV2,Service} ; look table PackLooks in Source/Game/World/SurvivalShopkeeper.cpp (line 331) | Business: 6 men, 6 women in office clothes. CasualPackV1: 4 girls, 4 men, 4 kids, 2 old. CasualPackV2: same mix. Service: Bartender, Chef, Doctor, Firefighter, Mechanic, Nurse, Officer, Security, Waitress, Worker. Mesh pattern: Business/Characters/Man1/Meshes/SK_Man1_UE5, CasualPackV1/Man_001/Meshes/SK_Man1_UE5, CasualPackV2/Characters/Girl2/Meshes/SK_Girl2_UE5, Service/Characters/Officer/Meshes/SK_Officer_UE5. Each has its own skeleton, plus an SK_*_UE4 twin mesh. One mesh per person. CC faces have a jaw bone (CC_Base_JawRoot) and the NPC jaw is driven by voice loudness. The Firefighter, Officer, Security, Doctor, Nurse, Chef, Bartender and Waitress bodies have no entry in PackLooks, so they are probably unseen in the game.
- Kids: 8 different (4 girls, 4 boys) | CasualPackV1/Kid_001..004 and CasualPackV2/Characters/Kid1..4 (SK_Kid*_UE5) | Girls: V1 Kid_001 and 003, V2 Kid1 and 2. Boys: V1 Kid_002 and 004, V2 Kid3 and 4. ApplyLook puts them at scale 1. Child clips in AnimationsLibrary4/AnimationsBundle3/ChildrenAnimations/Animations: AS_Crying, 2, 3, AS_SmallChildRunning(RM) 19 s, AS_RunningAround(RM) 15-23 s, AS_HideAndSeek, AS_ChaseGame. The running clips are playful, not frightened. No child being dragged or carried exists.
- Survivor/gang bodies: 100 dressed presets (60 male, 40 female) | /Game/Characters/NPCs/Quantum/Mesh/Male/Preset/Characters/SKM_Character_01..60 + SKM_Character_Body_NN ; /Game/Characters/NPCs/Quantum/Mesh/Female/Presets/SKM_F_Character_01..40 + SKM_F_Character_Body_NN | Two skeletal components per person (body leads, outfit follows by leader pose), one shared skeleton per gender. No face bones: do not film them talking in close-up. The survivor/tactical look suits gangs (shot 3), less so the day of the outbreak. Used through Look=N and bFemale on ASurvivalShopkeeper / ASurvivalStoryNPC.
- Gangs and soldiers in the game | Tools/WorldGen/make_gangs.ps1 (lines 92, 148-153), places_gangs.txt, make_ch6.ps1, make_eric1.ps1 ; Source/Game/Story/SurvivalGuardBrain.cpp | Five gangs: Zack's Wolves (A2), Hawke's Air Guards (C2), Hector's collectors (D3), Battalion 41 (B4), Harvesters (C4), with banner materials /Game/Survival/World/Haven/Signs/MI_Shop_Gang_*. There is NO dedicated soldier mesh: soldiers are Quantum presets Look 16, 18, 19, 20, 21, 22 named Soldier. For city police or guards the only uniforms are the Service Officer and Security.
- Guns | /Game/Weapons/Rifles/AK_Quantum/Rifle_AK/SM_AK_Black (gang rifle, SurvivalGuardBrain.cpp line 48), SM_AK_Wood, SM_AKSU_Black, SM_AKSU_Wood ; /Game/MarketplaceBlockout/Modern/Weapons/Assets/... | 29 modern static-mesh guns: 6 rifles, 6 SMGs, 4 shotguns, 4 pistols, 2 revolvers, 4 snipers, 3 LMGs. Melee for wrecking in AK_Quantum/Weapons_Melee: SM_Bat, SM_Bat_Nails, SM_Crowbar, SM_Hammer_Sledge, SM_Axe_Fire, SM_Machete, plus grenades. The guard brain attaches the AK to hand_r with a tuned grip transform; that grip is not tuned for other guns on guards.
- Infected kinds and bodies | Source/Game/Enemies/SurvivalZombie.h (ESurvivalZombieVariant: Walker, Runner, Brute, Breather), SurvivalZombie.cpp lines 71-330 | Modular pack: /Game/Characters/Zombies/Modular/Meshes ZombieM01, M02, F01, F02, two heads each, separate clothes. Mega bundle: 32 ready presets /Game/Characters/Zombies/MegaBundle/Mesh_UE5/UE5_Skeleton/Presets/SKM_Zombie_<Name>_UE5 (20 normal incl. Medic01/02, Police01, Professor01/02, Builder_01-03, Explorer01; 12 fat/muscled) plus separate pieces for random dressing. Also the boss SK_AshGiant. None of the infected is an infected version of one of the 50 people, so a person seen turning must be cut away from or covered by a material change.
- Infected clips (30 distinct, in place and root motion, UE4 and UE5 versions) | /Game/Characters/Zombies/Modular/Animation/MocapOnline/{UE4,UE5}/{In_Place,Root_Motion}/ | Run: Zombie_Chase_1_Loop 2.6 s, Zombie_HyperChase_1_Loop 1.9 s (sprint), Zombie_Stand_To_Chase_1 1.0 s. Walk: Zombie_Walk_F_1_Loop 4.5 s, Stand_Walk_F_1. Attack: Atk_Loop_1 6.4 s, Atk_Arms_3_SHORT_Loop 1.7 s, HyperAttack_1_SHORT_Loop 2.2 s, Reach_1_Loop 5.9 s, Stand_To_Atk_1 4.4 s. Crawl: Crawl_1_Loop, Crawl_Attack_1_Loop, Crawl_2_to_Stand 9.1 s (a body getting up), Stand_to_Crawl_1 4.6 s. Death: Death_Back_Mid_1, Death_Hit_Back_1. Burning: OnFire_2A_SHORT 4.1 s. Suffix _IPC = in place, no suffix = root motion. The game uses only about 9 of them.
- The only turning clip | .../MocapOnline/UE4/In_Place/MOB_Stand_to_Zombie_Idle_1_v2_IPC (also Root_Motion, and UE5_ prefixed versions) ; reverse: Zombie_Idle_1_v2_to_MOB_Stand | A plain standing person sagging into the infected idle, only 1.5 s, in no code or tool. It is a posture transition, not a painful transformation. A second building block is Zombie_Crawl_2_to_Stand (9.1 s) for the dead rising.
- Infected eating a body exists, unused | /Game/Animations/Locomotion/MC_Sample/Animations/Undead/am_UndeadFours_Eat_01 (9.3 s), am_UndeadFours_Eat_02 (4.5 s), am_Undead_Trans_UndeadFours (4.3 s), am_UndeadFours_Trans_Undead (7.0 s) | On all fours, eating, with get-down and get-up. Made on skeleton SKM_MCUE5v2_Skeleton. The infected skeletons do not list it: add it to SK_Zombie_Skeleton_UE5 (Mega bodies), retarget for the UE4 Modular bodies. The 50 people's skeletons do list it.
- Fleeing clips | /Game/Characters/Shared/Mannequin/Animations/Locomotion/Unarmed/{MM,MF}_Unarmed_Jog_Fwd (+Start, Stop, Pivot, Left, Right) ; /Game/Animations/Locomotion/MC_Core_Motion/Animations/Locomotion/am_Loco_Run_Fwd, am_Loco_RunFast_01, af_Loco_Run_Fwd (+turn starts 45-180 deg, stops, _NoRM in place) ; /Game/Fab/Motifect_Locomotion_Motion_Pack/run_panic_Anim | Good ordinary runs, male and female. The one real panic run is Motifect run_panic_Anim (6.0 s), and also run_sprint, start_sprint, direction_change_sharp, stumble_recover (5 s), vault_obstacle. Every Motifect clip sits on its OWN skeleton: it plays on nobody without retargeting. The quality of run_panic was not viewed.
- Falling, being hit, dying | AnimationsLibrary4/OriginalAnimsBundle5/ChaseAndShootAnims/Animations ; /Game/Survival/Animations/Story ; MC_Sample/Animations/{Injured,Fight} ; Fab/Motifect_Combat_Motion_Pack ; FunnyAnimations | AS_Death..5 (4.5-6.8 s), AS_DeathBackwards 1.6 s; own clips AS_ShotFallBack, AS_ShotFallFront (1.2 s), AS_DeathBack, AS_DeathFall, AS_DeathKnees (2.1 s), AS_KnockedDown, AS_GetUp; am_InjuredBelly_DropToFloor 5.5 s; Lyra MM_Death_*; AS_AlmostFell/AS_Slipped (comic). Motifect needing retarget: knockdown_fall, knocked_to_knees, stagger_backward. Memory survival-npc-life: AS_Death* and Lyra MM_Death_* do not end lying on NPC bodies; the game plays the first ~1 s then loops AS_Victim / AS_Victim2 (DetectiveAnimations).
- Ready beaten-up pairs for gang violence | /Game/Animations/Locomotion/MC_Sample/Animations/Fight/am_Ready_Fight_01_Knockdown_A + af_Ready_Fight_01_Knockdown_B (25 s), am/af_Ready_Fight_02_Kickdown_A/_B (13.3 s) | Two-person mocap: one beats the other to the ground. The names suggest A = man, B = woman (a man beating a woman: consider the rating). Also AnimationsLibrary4 AS_Fight(RM), AS_Fight2(RM), AS_DrunkFight, AS_SmashAndStab(RM) 15 s, all of BoxingAttacks, Assassin AS_MassiveAttack, AS_SilentKill.
- Shooting clips | ChaseAndShootAnims and /Game/Characters/Shared/Mannequin/Animations/{Actions,Locomotion/Rifle} | Performances: AS_ShootingFromAssaultRifle 20.7 s, AS_ShootingFromShotgun 6.5 s, AS_ShootingFromGun 7.5 s, AS_ShootingFromGun3 12.3 s, AS_ShootingBackward 7.1 s, AS_ChootingBackward2 10.6 s, AS_DriverShoot(s), AS_ShootingThroughHatch 1-3 (from a moving vehicle), AS_DriverDriving 24.8 s. Lyra: MM_Rifle_Idle_ADS, Rifle Jog/Walk in all directions, MM_Rifle_Fire, Reload, GrenadeToss, Melee, same for pistol and shotgun. All play on the 50 people and the 100 Quantum bodies.
- Consoles, control rooms, medical work (shot 2) | AnimationsLibrary4/UsefulAnimsBundle4/HackerAnimations/Animations ; OriginalAnimsBundle4/HospitalAnimations/Animations ; /Game/Survival/Animations/Story | Standing: AS_TypingStanding 22.7 s. Seated: AS_TypingOnKeyboard 21.3 s, TypingOnKeyboard2, AS_WorkingOnPC (24.8 s), 2, 3, AS_WorksOnLaptop. Others: AS_WorksOnTablet, AS_WorksOnPhone, AS_SwipeKeyCard, AS_OfficerRadiosIn 20.9 s. Own: AS_UseLever, AS_UseValve, AS_UsePanel, AS_UseKeypad, AS_KnockWall. Hospital: stretcher carrier pairs and carried patient, HeartMassage, Defibrillation, Injection. MC_FixBuild: wrench, drill, hammer. Workers: Service Worker, Mechanic, Doctor, Security and Business bodies. AS_WorkingOnPC already used seated in LS_FN_B2: pelvis z ~57 cm, 27 cm behind the root (memory).
- Looting and wrecking | /Game/Animations/Interaction/Loot/Animations (198 assets, incl. BodyFloor, Chest) ; MC_Core_Motion VendingMachine/am_Vend_Fail_HitMachine ; SampleAnimationPack .../AS_M_Tense_Unarmed_OpenDoor_QuickTimeKick and _QuickTimeShoulder ; AS_MeleeBatSwing, AS_MeleeOverhead, AS_MeleeAxeChop | Kneeling search of a body, opening and searching chests, taking and pocketing things, kicking or shouldering a door, bat and overhead blows. Loot, MC and Sample clips are accepted by the 50 people but NOT by the Quantum gang skeletons.
- Fear, grief, injury | DetectiveAnimations (AS_Crying, AS_Injured 30.3 s, AS_Victim, AS_Witness) ; MC Emotions/am_Stand_Emotion_Frustrated_01_GrabHead 2.5 s, am_Stand_Emotion_Sad_01 ; MC_Sample Injured/am_InjuredBelly_* ; SampleAnimationPack AS_M_Unarmed_Injured_Walk_F_Loop ; Motifect idle_alert, back_to_wall | am_InjuredBelly_Idle and Loco_Walk_Fwd (bent, hand on the belly) can stand in for a sick person staggering. No clip named cough, scream, panic (except run_panic), cower, convulse, faint or bite exists anywhere in Content.
- Do clips play without retargeting? The 50 people: yes, all of the packs | CompatibleSkeletons read from all 50 *_UE5_Skeleton.uasset files | All 50 list Lyra SK_Mannequin, AnimationsLibrary4, MC Core (MCPaul), MC Sample, Loot and Boxing; the ones read in full also list Camp, Romantic, Seated, FixBuild, Motorbike, SampleAnimationPack and both Quantum skeletons. Not included: the UE4 or UE5 infected skeletons, and Motifect. Eric and Mia (/Game/MetaHumans/Common/Female/Medium/NormalWeight/Body/metahuman_base_skel) take the same packs, also without the infected clips.
- Quantum bodies (gangs): fewer packs | /Game/Characters/NPCs/Quantum/Mesh/Male/SK_Male_Quantum_Skeleton, Female/SK_Female_Quantum_Skeleton | They list only Lyra SK_Mannequin, AnimationsLibrary4, Romantic, Camp and Boxing. No MC Core, MC Sample, Loot, Sample or infected clips. Own Blender clips (Survival/Animations/Story) are on Lyra's skeleton, so they play.
- Infected bodies: only infected clips | /Game/Characters/Zombies/MegaBundle/Mesh_UE5/UE5_Skeleton/SK_Zombie_Skeleton_UE5 ; /Game/Characters/Zombies/Modular/Skeleton/UE4_Mannequin_Skeleton | The Mega skeleton (UE5 bones) lists only UE4_Mannequin_Skeleton and plays the UE4 clips well in game today. The Modular skeleton has no compatible list. So a human cannot play the turning clip, and an infected cannot play Lyra or MC clips, until a list is extended. The Mega precedent (UE5 body, UE4 clips) suggests that adding UE4_Mannequin_Skeleton to the 50 people's lists would work; not tested.
- Tools for skeleton lists and retargeting | Tools/Imports/npc_pack_skeletons.py, Tools/Imports/anim_pack_skeletons.py ; Source/SurvivalEditor/SurvivalEditorModule.cpp (reads Saved/SurvivalRetarget.txt at editor start) | The scripts add compatible skeletons headless (-run=pythonscript). The editor module auto-builds IK rigs and batch-retargets (prefix RT_, target SKM_Manny). Motifect already went through it: 9 RT_ clips in /Game/Survival/Animations/Combat and 3 in Climb; run_panic, stumble_recover, knockdown_fall, stagger_backward, choke_grab have not. RT_ clips land on Lyra's skeleton and so play on everyone except the infected.
- How many at once: never measured; largest scripted group is small | Source/Game/World/SurvivalCombat.h (ASurvivalSiege Waves 3, PerWave 8), SurvivalCombat.cpp line 968 ; SurvivalZombieSpawner.h Count 4, NightExtra 4 | Siege waves are 8, 10 and 12 infected; spawners in the places files have 2, 3, 4 or 9. Each infected is an ACharacter with AI, RVO and several mesh parts; each NPC is a ticking actor. No crowd test, no crowd fps number and no 30+ scene appears in the memory notes or docs I searched.
- Cost of the people meshes | Asset tags read from the .uasset files | All 50 people, all 200 Quantum meshes and all 32 Mega infected have LODs = 1 and NaniteEnabled = False: full detail at any distance. Only the 8 Modular infected bodies have 6 LODs. Mesh file size: people 8-14 MB, a Quantum pair about 60 MB, Mega infected ~3.6 MB. The code has no update-rate optimisation, animation budget or vertex-animation crowd; only OnlyTickPoseWhenRendered.
- Frame budget background | memory survival-performance.md | RTX 3090, packaged, 1080p, High+Auto: Downtown 93 fps (gpu 7.6 ms), Haven 85, Forest 80; earlier Epic Downtown 82. Game thread packaged 6-9 ms. RTX 3060 estimated at about half. My estimate, not a measurement: 25-40 one-mesh people as plain SkeletalMeshActors in Sequencer near the camera is realistic live; 60-100 needs LODs or Nanite skeletal meshes plus update-rate optimisation; hundreds needs vertex-animation instances or an offline render.
- Offline render is possible | Game.uproject: plugin MovieRenderPipeline enabled | With Movie Render Queue the crowd size stops being an fps matter: the opening could be a rendered film, also the trailer source. The cost is file size, a seam before the live forest, and two subtitle languages kept as overlay. The project's existing cinematics are all real-time Level Sequences.
- How existing cinematics put people in | Tools/Cinematics/make_openings.py, make_fn_b2.py, make_walter.py ; Source/Game/Story/SurvivalCinematic.cpp ; /Game/Survival/Cinematics | Spawnable SkeletalMeshActors with animation sections, built by Python from the scripts; extras already come from the 50 people (Walter = CasualPackV2 Old2, Hailey = Kid2). This same route scales to a crowd without AI. Gotchas in memory: Camp clips face 180 deg the other way; Python cannot set section easing; a spawnable's spawn track does not hide it, so park it under the floor until its moment.
- Blender pipeline for missing clips | Tools/Anim/make_story_anims.py, import_story_anims.py ; pairs also Tools/Anim/pairlib.py and make_c01_anims.py, make_kiss_anims.py | Headless Blender 5.2, input Assets_Source/Anim/SKM_Manny.fbx, output AS_<clip>.fbx, imported to /Game/Survival/Animations/Story on Lyra's skeleton, so clips play on all 50 people, the 100 Quantum bodies and Eric/Mia. Poses by two-bone IK with real finger poses; PAIRS supports two people (TakedownChoke + Victim). It is key-posed, good for short 1-5 s acting; not a source of natural run cycles.
- Existing grab/choke pair that can become a bite | /Game/Survival/Animations/Story/AS_TakedownChoke + AS_TakedownVictim (3.3 s), AS_TakedownKnifeVictim (1.7 s), AS_TakedownTripVictim ; pair offset 32 cm in make_story_anims.py | Attacker behind the victim with the arm round the neck. A ready base for an infected grabbing from behind, but the infected bodies do not take Lyra clips yet.
- Story conflict to settle | Docs/Story/00_Story_Bible.md section 2 (lines 68-101) | In the bible there is no virus: the ash kills whoever breathes it and raises the dead; Runners are the recently dead; people call them the Grey Ones, and dialogue must not say zombie. Ash Day begins with a lab explosion, and the towers were already standing. The owner's new order (virus, then purification stations, then gangs) differs from this.
# fx-sound
- Present opening: narration conversation NAR_INTRO | Content/Story/Quests.txt lines 88 (P_ERIC) and 309 (P_MIA): '?!pro_mia dream NAR_INTRO' / '?!pro_eric dream NAR_INTRO'; followed by 'bark NAR_ERIC_P' and 'bark NAR_MIA_P'. Text: Tools/Story/script/3_story_a.txt lines 3-9 -> Content/Story/Dialogue.tsv rows 201-206; English: Dialogue_en.tsv | Six narrator lines NAR_IN_010..060, all recorded and imported. Measured seconds AR/EN: 010 6.0/5.4, 020 6.7/5.5, 030 11.0/9.8, 040 4.2/3.9, 050 9.2/7.8, 060 9.6/8.6 (about 47 s AR, 41 s EN). It is a 'dream' step (haze and drained close-up of the survivor), not a Level Sequence. P_ERIC then continues: startat -248000 -26000 2260 yaw 180, 'fade 6.15 3', stats, bottle, conv SC_ERIC_P1.
- Narrator voice | Tools/Voice/voices.txt (speaker الراوي) and Tools/Voice/voices_en.txt | Arabic: ElevenLabs 'Tareq Alharbi', id LvGZo8HAarKT1pAjwlhx (MSA, mature, cinematic). English: 'Adrian', id eQ3CIG9xw3bKocVQVkg2. Memory says the user picked/approved both. Settings: eleven_v4, pcm_24000, stability 0.5, similarity 0.75, style 0.3, speed 1.0. 34 narrator assets V_NAR_* exist in each of /Game/Survival/Audio/Voice/AR and /EN.
- How a new story line gets its voice | Tools/Story/script/*.txt -> Tools/Story/export_script_dialogue.py -> Content/Story/Dialogue.tsv; Tools/Story/english/lines_en.txt -> Dialogue_en.tsv; Tools/Voice/elevenlabs_voice.py; Tools/Voice/import_voice.ps1 | Script row format: ID | speaker | text | direction | shot. Then 'py -I Tools/Voice/elevenlabs_voice.py --ids X,Y' (also --scene, --speaker, --redo, --dry, --lang EN) writes Assets_Source/Voice/AR|EN/<id>.wav, raised to -16 dBFS RMS. import_voice.ps1 (-Lang EN for English) imports as V_<id>; it refuses to run while UnrealEditor is open. Key = env var ELEVENLABS_API_KEY. Direction words (همس, هادئ, بطيء, حزين...) become voice tags. Choice lines are not voiced.
- Line timing against a cinematic | Quest step 'cinematic <Name> [Conv] [sec]' (Source/Game/Story/SurvivalStory.cpp ~line 853); 'at=<s>' in the Shot column | The conversation plays in Bark mode; each at= line waits for that second, so one picture serves both languages. If the narration is instead placed as audio tracks inside the sequence, language choice, subtitles and music ducking are all lost.
- Cinematic player | Source/Game/Story/SurvivalCinematic.cpp Play(); assets in /Game/Survival/Cinematics | Needs a living survivor ('Star'), but the sequence does not have to bind him. Hides the HUD (PC SetCinematicHud), gives movement back at the end. I found no skip in this file. It has a QuietScenes list (hides world NPCs within a radius) that a new scene must be added to by name. 15 LS_* exist; none is an outbreak, station or gang scene.
- Letterbox | Source/Game/UI/SurvivalDialogueUI.cpp (TopBarHeight = 56, BarColor; built only when bScene) | Bars belong to the dialogue widget in Scene mode. A cinematic's lines run as Bark, which takes the other branch: subtitles above the hotbar, no bars. So an opening played as a cinematic has NO letterbox today; it needs a small code change or a 2.39:1 camera filmback/crop.
- Title, time cards and fades | Source/Game/UI/SurvivalChapterCard.cpp (ShowFor, ShowTimeCard); quest steps 'timecard [hour] "ar" "en"' and 'fade'; ASurvivalPlayerController::ClientStoryFade in SurvivalPlayerController.cpp ~7025 | Chapter card timeline: black in 0.5 s, words from 1.0 s (1.6 s in), hold 4.0, out 1.2, black 0.4, back 1.4. P_ERIC's card is 'بناء الملاذ / Building the Haven'. The game name exists only as text: string GameTitle = 'SECOND BREATH' / 'النَّفَس الثاني' (Source/Game/UI/SurvivalStrings.inl line 5). I found no animated title sequence or logo reveal; Docs/Trailer_Script.md section 5 lists the logo as missing.
- Sequence-building scripts to reuse | Tools/Cinematics/make_openings.py and make_light.py (class Scene: person, prop, prop_keyed, camera, light, cuts; make_light.py also fx() for Niagara) | fx() spawns a NiagaraActor as a spawnable, held for the whole scene. No script in Tools/Cinematics creates audio, fade, event, or Niagara life-cycle tracks, so timed bursts (muzzle flash, explosion at second N) and sound cues need new helper code. Known traps (survival-cinematics memory): spawn-track keys do not hide a spawnable (park it under the floor); a camera ~1 km from the player films an unloaded world and culled Niagara, so put the scene's own effects near the lens and stream the player there first (place step).
- Fire effects (realistic, cooked) | /Game/VFX/Fire/RealisticFirePack/VFX/FX/ | 06_BurningObjects/NS_BurningObject_Low|Med|High (fits a burning car), 07_GroundFire/NS_GroundFire_Ring_*, 08_ExplosionToFireBurst/NS_ExplosionToFireBurst_Low|Med|High, 09_Aftermath/NS_Aftermath_*, 11_FoliageBurning/NS_FoliageBurning_*, 12_LargeScaleFire/NS_LargeScaleFire_01..06 (burning buildings). Folder is in DirectoriesToAlwaysCook. Also /Game/VFX/FactoryDistrict/UrbanDistrict/Fire_01/ns_Fire_01_01, ns_Fire_01_03_Small (used in game).
- Explosions | NS_ExplosionToFireBurst_* (above); /Game/VFX/Magic/MegaMagicVFXBundle/VFX/MagicalExplosionsVFX/VFX/FlameBlast/Systems/N_FlameBlast; code Source/Game/World/SurvivalCombat.cpp ASurvivalExplosiveBarrel::PlayBlast | The game's own barrel blast uses N_FlameBlast (from a magic pack) + smoke + grenade sounds, mesh /Game/Survival/Tripo/ExplosiveBarrel. For realism NS_ExplosionToFireBurst_High looks the better candidate by name and pack; I have not seen it rendered.
- Smoke, polluted air, gas, dust | /Game/VFX/Smoke/SmokePack/Niagara; /Game/VFX/Smoke/PostApocalypticCity; /Game/VFX/FactoryDistrict/*; /Game/EasyFog; Source/Game/World/SurvivalSkyDirector.cpp UpdateSmog | Plumes: EnvironmentSmokes/Plume/NS_Plume01..08 + BP_PlumeSmokeSpline_01. Ground smoke NS_EnvironmentSmokes_01..29, NS_Fogcard, VehicularSmokes/NS_VehicularSmokes_01/02, ImpactSmokes_01/02. NS_Smoke_01 and NS_Fire_01 (PostApocalypticCity). ns_ChimneySmoke_01_01..03, ns_Mist_01_*, ns_SteamFast_01_01, ns_VehicleDust_01_01, ns_Rubble_01_01(_shot). The live dead-air look is code: one local fog volume per block whose purifier is OFF plus thicker height fog, so switching a block's purifier (setpurifier) changes the air; the Ash cloud itself has no dedicated asset. ASurvivalAirWave::Launch (M_AirWave dome) shows clean air sweeping out from a tower: ready-made for part 2.
- Muzzle flashes, tracers, impacts, sparks | /Game/VFX/Weapons/GunFX/NiagaraSystem/ (cooked); /Game/VFX/Sparks/Platformer/NiagaraSystems/Sparks_FXS | MuzzleFlashes/AR/NS_Muzzle_AR_01..03, Pistol 01..03, SMG 01..03, Shotgun 01..02, Sniper 01..03; BulletTrails; Ejections; ImpactFX for about 30 surfaces incl. Glass, Concrete, Metal, Electric (NS_Impact_<Surface>_Low|Med|High). Tracer code: USurvivalFirearmComponent::PlayTracerAt, also used by guards (SurvivalGuardBrain.cpp 395).
- Blood | /Game/VFX/Blood/RealisticBlood/*/Niagara; /Game/VFX/Weapons/GunFX/NiagaraSystem/ImpactFX/Flesh/NS_Impact_Blood_Low | NS_BulletHit_*, NS_Splatter_Directional_01/02_Decal, NS_BloodSplash_*, NS_Dripping_*, NS_Stab_*. RealisticBlood is NOT in DirectoriesToAlwaysCook; a sequence in /Game/Survival that references a system should pull it in.
- Vehicles available | /Game/AbandonedCars/Vehicles/Blueprint (BP_Ambulance, BP_Hatchback, BP_Pickup, BP_PostVan, BP_StationWagon; Drivable/BP_Drivable_*); /Game/Environment/Buildings/Assetsville/Meshes/Vehicles; .../Assetsville/Meshes/StreetProps/SM_wreck_01, SM_wreck_02; /Game/Environment/Buildings/PostApocalyptic/Meshes/SM_Sedan03, SM_SUV01 | Assetsville has 18 rigged SK_veh_* incl. SK_veh_PoliceCarSUV_01, SK_veh_PoliceCarSedan_01, trucks, van, sedans, plus SM_carSiren_01. AbandonedCars parts have separate doors/trunk (and _W variants). SM_wreck_* already stand in the city, e.g. SM_wreck_01 at -286034,-354047 and -289107,-325904; SM_wreck_02 at -292268,-311529 (Tools/WorldGen/places_city*.txt).
- Crashing and destruction | Source/Game/Vehicles/SurvivalVehicle.cpp ~1016-1040 (PlayCrash); Source/Game/World/SurvivalBreakable.cpp | A drivable car hitting something plays Metal_Impact_*_Cue only; there is no deformation, fire or explosion. No GeometryCollection asset (GC_*) and no geometry-collection reference in Source were found. A crash in the opening must be keyed in Sequencer (car path, cut on impact, swap to wreck + fire + glass/spark burst).
- Helicopter | sound only: /Game/Audio/SFX/Library/UltimateBundle/wav/Helicopter_Loop (6.7 s) and cue/Helicopter_Loop_Cue | A file-name search of Content for heli/chopper/aircraft/blackhawk/airplane found no helicopter or aircraft mesh, only a helipad prop and decals. Heard overhead, or a searchlight beam from above, is possible now; a visible one needs a new model.
- Sirens and alarms (measured length) | /Game/Audio/SFX/Library/UltimateBundle/wav (cooked); /Game/Survival/Audio/SFX/TowerAlarm | Police_Siren_Loop 4.5 s, Police_Siren_Loop_Fast 4.7, Police_Siren_One_Shot 3.6, Ambiance_Street_Police_Siren_Loop 25.5, Remembrance_Day_Siren_Ambiance 67.7, Ambiance_Alarm_Loop 10.5, Futuristic_Alarm 10.7, TowerAlarm (air raid, single wind-up) 3.0, Car_Horn_Long 7.0. Mesh: /Game/Survival/Tripo/HandCrankSiren, /Game/Survival/Tripo/AlarmBell.
- Human fear and crowd sounds | UltimateBundle/wav Human_Male_*; /Game/Audio/Ambience/CityNature/WAV/WAV_Crowd_* | Male only: Human_Male_Fear-001..013, Fear_Long-001..012 (001 is 4.2 s), Cry-001..012, Death-001..012, Death_Long, Emote_Man_*. Crowd beds are cheering, applause, school, parade, Mall_ambience (58.9 s, good for the normal city BEFORE), Ambience_Resturant_Crowded_Loop 21 s. By name search there is NO panicked crowd, no screaming crowd and no female or child scream.
- Infected, gunfire, explosions, wind, machinery sounds | /Game/Audio/SFX/Zombies/wav; /Game/Survival/Audio/Zombie; /Game/Survival/Audio/SFX; /Game/Audio/SFX/Explosions | Zombie_Horde_Aggro_Pull_01..06, Zombie_Horde_Ambient_Idle_Close|Far; own voices Rasp, Gurgle, Shriek, Brute. SFX/WeaponPack/GunFire/SW_GunFire_01..08, SW_Explosion_01/02, Rifle_Gunshot_A/B, Explosion_Far_A (6.3 s), Explosion_Deep_Long-001 (14.7 s), Explosion_Glass-001..003, Explosions_Grenade_* sets. RuinsWind 15 s, Ambiance_Wind_Street_Loop 76 s. PurifierStart 5 s, PurifierHum 8 s, Drone_Hacked_Computer_Screen_Loop 18 s, Computer_Science_Lab-001..003, Radio_Noise-001..003. Guard shouts in Survival/Audio/Barks (AR/EN, 17 lines x 3 voices).
- Making missing sounds | Tools/Voice/game_sfx.txt + 'elevenlabs_barks.py --sfx' + 'import_voice.ps1 -Dir SFX' | One row 'name | seconds | description' makes /Game/Survival/Audio/SFX/<name>. This is the route for crowd panic, women's screams, helicopter pass, car crash, glass storefront. The header says the script appends 'no music, no voices' except where voices are wanted, so check that exception for screams.
- Music, part 1 (outbreak, flight) | /Game/Assets/MusicList; prompts Tools/Music/music_prompts.txt; lengths Saved/music_trim.txt | T4_The_Last_Turn_of_the_Key 157.7 s: the 'day the ash fell' theme, low strings, distant booms, 55 BPM (best fit for the build). Then G7-b_Concrete_and_Bone 90.1 s: 'fleeing infected creatures', starts at full energy, 145 BPM. S12_Iron_Siege 89.4 s (chaos, old Gemini version). Hits: ST5 11.1 s, ST1 9.3 s.
- Music, part 2 (stations, control regained) | /Game/Assets/MusicList | ST3_First_Breath_Above 8.2 s (made for a tower switching on), S8_Morning_Sun_Above_the_Iron_Gate 87.1 s (dark C minor turning to C major hope, 60 BPM), E2_The_First_Clear_Sky 148.2 s (towers turn on one after another; written for the ending, so using it here spends the finale's music early). Cold corporate shade: T6_After_Hours_Protocol 86.4 s.
- Music, part 3 (gangs) and part 4 (Eric) | /Game/Assets/MusicList | Gangs: T5_Command_Of_The_Iron_Gate 88.4 s (warlord march, 80 BPM), G9_Concrete_Line_of_Sight 89.9 s (firefight with gangs, 130 BPM), G8-a_Steel_Against_The_Tide 98.9 s. Eric: S1_The_Long_Cold_Between 85.5 s (solo cello, alone after the ash; now tied to NAR_INTRO), T1_Across_the_Broken_Bridge 167.9 s (guitar love theme), G2-a_Where_the_Green_Returns 118.5 s (forest).
- How music is triggered | Source/Game/World/SurvivalMusicSubsystem.cpp SceneMusic[] line 51: { NAR_INTRO, S1 }; ducking USurvivalUISubsystem::SetVoiceDuck | One conversation maps to one track (plus optional Then). A four-mood score synced to cuts does not fit this table. The memory notes say SC_Music drops to 0.3x while a voice plays, and that barks do not trigger scene music, so a bark-timed cinematic would not start S1 or any scene track by itself.
- New music | Tools/Music/music_prompts.txt, elevenlabs_music.py, import_music.ps1, then the editor bake 'musictrim /Game/Assets/MusicList' + 'save all' | One continuous 90-150 s piece with the four turns can be ordered as a new row (about 825 credits per minute, i.e. roughly 1,250-2,100 credits). The notes give the credit reset as 2026-12-27. The script forces instrumental: no vocals, choir, organ or bells.
- Control room set | /Game/Survival/World/PurifierPlant (PlantControlDesk, PlantMimicBoard, MonitorCRT, PlantRelayCabinet, IndicatorLamp, TowerFanRotor...); layout Tools/Plant/make_plants.py | Every surface plant has a control room: control panel actor (bControlPanel) at local -700,0, mimic board on the west wall, relay cabinet, lamps that burn while the block's purifier runs. More set dressing: /Game/Survival/Tripo/LabControlDesk, LabTerminal, ServerRack, StationPanel, PipeDiagramBoard.
- Screens that show data | MonitorCRT and PlantMimicBoard have only BaseColor/Metallic/Normal/Roughness style material sets; other monitors: Hospital SM_Monitor_01, SM_Health_Monitoring_01..03, SM_Plasma_TV_01/02 (Inst_Monitor_Screen_01..04); ShoppingMall SM_Monitor_01..04 (Inst_Computer_Screen_01/02); DeepWaterStation/Meshes/SM_ScreensA01/A02; Tripo OldCRTTV | I found no live data display: no render-target or widget screen, no news broadcast, no air-quality map, and no video file (no Content/Movies, no mp4). Mimic board is deliberately without letters. Moving graphs, a Harlow map turning grey, or a news report need a new emissive/flipbook material on a screen mesh. /Game/Survival/UI/Map holds the painted world map that could be reused.
- Trailer output | Game.uproject (MovieRenderPipeline enabled); dev word 'rec=30 recfrom=S recto=S'; ffmpeg 9.1; Docs/Trailer_Script.md | The rec word writes one PNG per frame to Saved/DevShots/Rec (about 20 min for 25 s per the notes). The existing trailer script is 75-90 s and requires in-game footage only, so an in-engine opening can supply shots. No Movie Render Queue render has been recorded in the notes.
