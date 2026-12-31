# الوثيقة التقنية (TDD) — Second Breath

> **النسخة 2.8 — 27 ديسمبر 2026** (الفلم النهائي باللعبة، الأصوات كاملة). **النسخة 2.7 — 26 ديسمبر 2026** (لاعب واحد بلا أونلاين، محرك 5.9، أنظمة المرحلة الأولى 7.2.1). **النسخة 2.4 — 16 ديسمبر 2026** (محطة تنقية على السطح بكل منطقة، الحفظ v4). **النسخة 1.1 — 12 ديسمبر 2026** (الصناعة على مراحل، الألغاز، التسلق، القتال، المشاهد وبلندر، أدوات التصوير). **النسخة 1 — 22 نوفمبر 2026.** شلون اللعبة مبنية من جوّه: المحرك، الكود، العالم، البيانات، الأداء، البناء، والاختبار.
> الـGDD يگول **شنو** اللعبة، وهذا يگول **شلون** تشتغل. الخطة: `Docs/Master_Plan.md`. القصة النهائية: `Docs/Story/01_Canon.md`.
> المصطلحات التقنية مكتوبة بالإنكليزي مثل ما هي بالكود.

---

## 1. نظرة عامة

| | |
|---|---|
| **المحرك** | Unreal Engine 5.9 (من 19 ديسمبر)، C++ (بلا Blueprint للمنطق؛ الـBP بس للأصول والإعدادات) |
| **المنصة** | Windows 64-bit، DirectX 12 (Steam لسه ما مربوط بالكود) |
| **اللاعبين** | **1**: فردي، بإريك وحده؛ ميا رفيقة ذكية (قرار 23 ديسمبر، انسوّى بالكود 24 ديسمبر) |
| **العالم** | خريطة وحدة `Map_World` بـWorld Partition، 4×4 كم (+ `Map_MainMenu`) |
| **الكود** | ~133 ألف سطر: موديول `Game` (~129.6 ألف، ويّا جداول `.inl`) + موديول محرر `SurvivalEditor` (~3.7 ألف) (26 ديسمبر) |
| **هدف الأداء** | 60 إطار على RTX 3060 بـHigh، 1080p، بالنسخة المطبوخة |
| **الحجم** | 42 GB هسه (Build59، نسخة Development؛ الهدف < 20 GB) |

### القيود الكبيرة
- **مطوّر واحد + مساعد ذكاء:** كل شي لازم ينبني بسكربتات تنعاد (توليد العالم، التصدير، الاختبار)، مو بإيد بالمحرر.
- **أصول من حزم:** أغلب الموديلات والحركات والأصوات من حزم Fab وغيرها. الكود يربطهم بالاسم (`LoadObject` بمسار) ← كل مجلد يحمّله الكود لازم يكون بقائمة الطبخ (القسم 12).
- **بدون Blueprint للمنطق:** أسرع للتعديل بالنص، والمراجعة بـgit، وما يخرب بتحديث الحزم.

---

## 2. تنظيم المشروع

```
Game.uproject
Source/
  Game/            ← موديول اللعبة (Runtime)
    Core/          ← GameMode, GameState, الحفظ، الإنجازات، قائمة الناجين (Roster)
    Player/        ← الشخصية، الكونترولر، الحركة، الكاميرا، الأنميشن، الإحصائيات، الأسلحة، الملابس، الرفيق
    Items/         ← الأغراض، الشنطة، الصناعة، الوصفات، اللقط، موارد الطبيعة، الدكاكين، السهام
    Building/      ← البناء الشبكي
    Enemies/       ← الرماديين، الحيوانات، المولّدات (Spawners)
    World/         ← الطبيعة، المناطق والهوا، الأبراج، الليل والنهار، الموسيقى، الأجواء، الأبواب، الحبال، الصنع بالإيد، النار، الموقد، السياج والعلب...
    Vehicles/      ← السيارات والدراجات والقوارب
    Story/         ← المهمات، الحوار، الراديو، شخصيات القصة، المشاهد السينمائية، المشاهد الحيّة، خطر الليل، التسجيلات، الحرّاس
    UI/            ← كل الشاشات بـC++ (UMG/Slate)، النصوص، الأزرار
  SurvivalEditor/  ← موديول محرر: أوامر الـBake، التأثيث
Content/
  Survival/        ← أصولنا (الخرائط، الأغراض، المواد، الواجهة...)
  Story/           ← Quests.txt, Dialogue.tsv, Dialogue_en.tsv (بيانات القصة، تنطبخ كملفات)
  <حزم>/           ← حزم Fab وغيرها
Tools/
  WorldGen/        ← سكربتات توليد العالم (PowerShell/Python) → places_*.txt
  Story/           ← تصدير الحوار، فحص القصة، جدول السكربت
  Imports/         ← سكربتات بايثون للمحرر (استيراد، تصوير، فحص)
  Audio/ Cinematics/ BuildIcons/
  package_build.ps1
Docs/              ← الوثائق (عربي)
Config/            ← إعدادات المحرك واللعبة
```

### الإضافات (Plugins) المفعّلة
ChaosVehiclesPlugin · AudioModulation (أصوات Lyra) · MetaHumanCharacter / MetaHumanGenerator · Soundscape · GPULightmass · ModelingToolsEditorMode · MovieRenderPipeline (تصوير الفلم) · ModelContextProtocol + EditorToolset + Terminal (أدوات المحرر بس). `RLPlugin` مطفي. إضافات Steam انشالت ويّا الأونلاين (24 ديسمبر)؛ ربط الإنجازات والحفظ السحابي يحتاج إضافة Steam ترجع بعد الـApp ID.
**قاعدة:** الإضافات الخاصة بالمحرر عليها `TargetAllowList = Editor` حتى ما تدخل نسخة Shipping (مراجعة B-22).

### تبعيات موديول Game
Core, CoreUObject, Engine, AnimGraphRuntime, InputCore, EnhancedInput, HairStrandsCore, Niagara, ProceduralMeshComponent, UMG, Slate, SlateCore, CoreOnline, AIModule, NavigationSystem, Landscape, Foliage, AnimationCore, MoviePlayer, ChaosVehicles, PhysicsCore, LevelSequence, MovieScene, RHI, RenderCore, Json, MediaAssets, AudioMixer.
`bUseUnity = false` (ملفات الـunity كانت تتصادم بأسماء محلية؛ البناء الكامل ~30–70 ثانية).

---

## 3. هيكل اللعب (Gameplay Framework)

| الصنف | المسؤولية |
|---|---|
| `ASurvivalGameMode` | يبدي الجلسة (جديدة = إريك / Continue)، الحفظ التلقائي بالخلفية، الرفيقة الذكية ميا (`UpdateCompanion`)، الموت والرجوع. (`PlayAs` بقى بالكود، وماكو مهمة تستعمله) |
| `ASurvivalGameState` | الساعة (الليل والنهار)، حالة العالم |
| `ASurvivalPlayerController` | الإدخال، الواجهة، **كلمات المطوّر** (القسم 10.1)، شاشة الحوار |
| `ASurvivalCharacter` | الناجي: الحركة، القتال، التفاعل (Focus + E)، الركوب، الإحصائيات، الموت. أكبر ملف بالمشروع |
| `USurvivalMovementComponent` | الركض والانحناء والانبطاح والمراوغة والسباحة |
| `USurvivalAnimInstance` | خلاط أنميشن مكتوب بـC++ (طبقات، كليبات بالاسم من الحزم، IK لليد اليسرى، ميلان التصويب) |
| `USurvivalStatsComponent` | الصحة، الأكل، الماي، الطاقة، الفلتر؛ الضرر وسبب الموت |
| `USurvivalInventoryComponent` / `USurvivalCraftingComponent` | الشنطة، الأزرار السريعة، المخازن، الصناعة |
| `USurvivalFirearmComponent` | التصويب، الإطلاق (Hitscan)، تبديل المخزن، الصوت والمؤثرات، الضوضاء للرماديين |
| `ASurvivalCompanionController` | ذكاء الرفيق: يمشي، يقاتل، يركب، يدل الطريق، يجيب أغراض |
| `ASurvivalStory` | مدير القصة: المهمات والعلامات (Flags)، يشغّل المشاهد والراديو |

### التفاعل (E)
كل شي ينضغط عليه يمر بـ`UpdateFocus` بالشخصية: يدوّر على الأقرب لاتجاه الكاميرا بهالترتيب: اللقط ← موارد الطبيعة ← الأبواب ← النار ← الأشياء الموضوعة (`ASurvivalPlaceable`) ← السيارات. الخادم يتأكد من المسافة قبل ما ينفذ (`ServerUsePlaceable` وغيرها).
**قاعدة لأي شي جديد ينضغط:** صنف من `ASurvivalPlaceable` بـ`Interact` و`GetPrompt` و`GetUsePoint`. أمثلة: السرير، الصندوق، الحبل (`ASurvivalZipline`)، أشياء القصة (`ASurvivalStoryProp`).

---

## 4. لاعب واحد (الشبكة انشالت)

- **قرار 23 ديسمبر 2026:** اللعبة فردية، بإريك وحده. ماكو أونلاين، ولا شاشة مقسومة، ولا اختيار شخصية، ولا تبديل لميا. الخطة والمراحل: `Docs/Plans/Single_Player_Plan.md`.
- **انشال من الكود (24 ديسمبر):** `SurvivalSessions`، إضافات Steam الأونلاين، شاشة اختيار الشخصية ومسرحها، الشاشة المقسومة. "لعبة جديدة" تبدي بإريك مباشرة: الفلم ثم الغابة.
- **اللي بقى عمداً:** الخصائص المكررة (Replicated) ودوال `Server*`/`Client*` وفحص `HasAuthority`. اللاعب الواحد هو الخادم، فتشتغل مثل قبل؛ شيلها مخاطرة بلا فايدة. **الكود الجديد ما يحتاجها.**
- **ميا:** `ASurvivalCompanionController` (تمشي، تقاتل، تداوي، تركب). المهمات توقّفها بمكان بـ`partnerat`، وتبعّدها بعلم `apart`، وتجيبها بعلم `together` (أول مرة: بعد السهم بآخر المرحلة الأولى).
- **الحبال** تحسب الموقع من وقت البداية (`GetServerWorldTimeSeconds`) بدل ما تكرره كل فريم: باقية لأنها أنعم.

---

## 5. العالم

### 5.1 الخريطة والتدفق (Streaming)
- `Map_World`: World Partition، Landscape من Heightmap مولّد (`Tools/WorldGen/Out/World_Heightmap_4081.r16`، 4081×4081، متر لكل بكسل).
- الإحداثيات: **متر الخريطة (hm)** = (سم العالم + 408000) / 100. كلمات المطوّر `goto=` تاخذ متر الخريطة.
- **الأشياء اللي تتحرك بعيد** (شخصيات قصة تنقلها `movenpc`، السيارات، الحبال): `bIsSpatiallyLoaded=False`، وإلا تختفي ويّا خليتها.
- **التحميل المسبق** (`USurvivalPreloadSubsystem`): يحمّل أصوات ومؤثرات الأسلحة والرماديين والموارد بشاشة التحميل؛ تحميلها وقت اللعب كان يجمّد التدفق 200–300 ms.

### 5.2 الطبيعة
- `ASurvivalNatureCell` + `USurvivalNatureSubsystem`: الشجر والصخور والنباتات HISM بخلايا؛ اللي يقرب منها اللاعب "تصحى" وتصير موارد تنقطع. أنواعها بـ`USurvivalNatureType`.
- الحشيش من Landscape Grass. ظلال الطبيعة `ShadowCacheInvalidationBehavior = Rigid` (وفّر ~6 ms GPU بالغابة).

### 5.3 المناطق والهوا
- `ASurvivalWorldBlocks`: 16 منطقة؛ لكل وحدة برج + محطة تنقية (لوحة غرفة التحكم)، ومالك (عصابة/ناس). `GetAirAt`، `CanZombiesRiseAt` (حسب `IsPurifierOn`)، `IsUnderground` (أوطى من الأرض بـ4 م: لترحيل الحفظ وأمان السقوط بس).
- `ASurvivalPurifier` (محطة التنقية العملاقة 108 م، شكلها من `USurvivalAirStationComponent` و`DA_AirStation`، و`GroupsOff` = الأجنحة اللي ما تنبني بهالساحة؛ ولوحة غرفة التحكم بكل محطة تنقية)، `ASurvivalStationLight` (يشتغل لما منقّي المنطقة شغّال)، `ASurvivalStreetLight`، `ASurvivalAirWave` (موجة الهوا المسموم).
- `ASurvivalSkyDirector`: الشمس والقمر والتعريض، وشكل الهوا الملوّث.

### 5.4 بناء العالم بالسكربتات (الـBake)
```
Tools/WorldGen/make_<شي>.ps1|py  →  places_<شي>.txt  →  Saved/SurvivalNatureBake.txt  →  المحرر ينفذ ويحفظ
```
- `SurvivalEditor/SurvivalNatureBake.cpp` يراقب الملف ويقرا أوامر سطر سطر. أهمها:
  - `place <Folder> <Asset|Class> x y p,y,r scale @z Prop=Value...` — يحط شي ويضبط خصائصه (حتى المصفوفات: `Path=((X=..,Y=..,Z=..),...)`).
  - `clearplace <Folder>` · `clearlabel` · `removeat` · `clearbox` — يمسح.
  - `instance <Folder>` — يدمج القطع بـInstanced Static Mesh.
  - `flatten <Place>` — يحوّل Blueprints البيوت لقطع مدمجة (وفّر تقطيع التدفق).
  - `naturecut` · `hole` · `naturalize` · `lootify` · `furnish` (`SurvivalFurnish.cpp`) · `meshcollision` · `exec` · `openmap` · `requiremap` · `save`.
- المجلدات تحت `Places/` بالـOutliner. كل سكربت يمسح مجلده أول (`clearplace`) فإعادة التشغيل آمنة.
- **قاعدة:** بيك كبير على محرر جديد (المحرر كرش بـD3D12 بعد PIE)، وcommit بعد كل بيك كبير.

### 5.5 التنقل (Navigation)
NavMesh ديناميكي ويّا Invokers على الرماديين والحيوانات. `SteerToward` احتياط لما الطريق ما ينلگى. أماكن تمنع التنقل (`navblock`) على البيوت المسطحة.

---

## 6. البيانات

| النوع | وين | شلون |
|---|---|---|
| الأغراض | `Content/Survival/Items/DA_Item_*` | `USurvivalItemData` (DataAsset): الفئة، الأداة، السلاح، الأكل، اللبس، الأيقونة، السعر |
| الوصفات | `DA_Recipe_*` | `USurvivalRecipeData` |
| الطبيعة | `NT_*` | `USurvivalNatureType` |
| **النصوص** | `Source/Game/UI/SurvivalStrings.inl` | جدول `{ "Key", English, عربي }`. `SurvivalText(this, "Key")`. **يحتاج بناء كامل** (Live Coding ما يحدّثه) |
| **المهمات** | `Content/Story/Quests.txt` | نص بخطوات (`talk`, `goto`, `kill`, `have`, `use`, `conv`, `radio`, `setflag`, `?flag`...). الصيغة بأول الملف |
| **الحوار** | `Content/Story/Dialogue.tsv` + `Dialogue_en.tsv` | **مولّد** من `Tools/Story/script/*.txt` بـ`export_script_dialogue.py`. لا تعدّله بإيدك |
| جدول السكربت | `Docs/Story/16_Game_Script.xlsx` | مولّد بـ`build_script_table.py` |
| التوازن | `Docs/Balance.md` | مرجع؛ الأرقام نفسها `UPROPERTY` أو ثوابت بالكود |

**مسار القصة:** `Tools/Story/script/*.txt` ← `export_script_dialogue.py` ← `Dialogue.tsv` · `lines_en.txt` ← `export_dialogue_en.py` ← `Dialogue_en.tsv` · `check_story.py` (بايثون المحرك `-I`) ← `Saved/story_report.txt` (سطور `!!` = خطأ بيانات).

---

## 7. الأنظمة الكبيرة (شلون مبنية)

### 7.1 الحفظ
- `USurvivalSaveSubsystem` (GameInstance) + `USurvivalSaveGame`. **حفظ واحد** (`SurvivalWorld.sav`): القطع المبنية، الأغراض المرمية واللي انلقطت، الموارد المقطوعة، إريك وميا (الموقع، الإحصائيات، الشنطة)، القصة (المهمات بالبصمة + العلامات)، الوقت، العصابات، السيارات، الحاويات (بالاسم).
- حفظ تلقائي بالخلفية (`ASurvivalGameMode::Autosave`) بدون تجميد.
- **رقم نسخة الحفظ** (`Version` + `GameVersion`): حفظ أحدث من اللعبة ← رسالة بالقائمة، واللعبة ما تكتب فوگه.
- **المرحلة الأولى تنحفظ كلها** (23 ديسمبر): الحجر المكسور، قطع الخشب، الجذع الطايح، الفأس المغروز، النار والموقد، الكوخ والسياج، الأدوات وين انتركت، الحقيبة، السهام، الحفر.
- **فخ:** `UPROPERTY` قيمته تساوي الافتراضي **ما تنكتب** بالحفظ (لهذا Version الافتراضي 0).

### 7.2 القصة
- `ASurvivalStory` (يتولد بـ`StartPlay`): مهمات وعلامات، يمشي الخطوات، `PlayConversation` ← `ClientPlayStoryConversation` بالكونترولر. الاختيار يحط علامة `<conv>=<حرف>`، والمهمة تخلص بـ`done_<id>`.
- `ASurvivalStoryNPC` (شخصيات القصة؛ `gone_<id>` يخفيها، `shot_<id>` يوقعها، وكلهن ينرجعن)، `ASurvivalStoryProp` (أبواب، أذرع، أبواب تنقل `bTeleport`، بوابات ثقيلة)، `ASurvivalTape` (24 تسجيل)، `SurvivalCinematic` (namespace: Level Sequences على الشخصية الحقيقية).
- كاميرا الحوار: لقطات تلقائية + كلمات كاميرا لكل جملة (`cu`, `two`, `react`, `push`...).
- **الأصوات:** كل جملة إلها ملف (`Content/Survival/Audio/Voice/AR` و`EN`)، الصوت يمشي ويّا لغة الواجهة، الموسيقى تنخفض وقت الكلام. الجملة بلا ملف تبقى نص: هسه بس جمل الاختيار الـ8 ووصفين مشهد (C15_1_010، C15_3_060). 27 ديسمبر: 1461 جملة، 1517 ملف صوت بكل لغة.
- **🆕 مشهد على أرضية يبنيها اللاعب (12 ديسمبر):** `SurvivalCinematic::Play` عنده جدول `FloorScenes` (هسه `LS_C15_School`): يلگى أساسات اللاعب بمكان المشهد، ويقيس الأرضية فوق الأرض، ويرفع المشهد كله بـ`TransformOrigin` (أقصى 2 م). الأيادي الآلية (`storyhands`) هسه تبني بيت التجربة **على** موقع البناء مو يمّه. وجدول `QuietScenes`: المشهد يخفي ناس العالم (`ASurvivalShopkeeper`) حول مسرحه (المدرسة: 25 م) ويرجّعهم بعده. ومقاعد `StoryShowSnap` تصعد فوق الأساس بس.
- **المشاهد السينمائية (Sequencer، 7 بالمهمات: سطح ف12 ×2، ف15 ×2، نهاية A+ ×2، نهاية B):** خطوة `cinematic <LS_...> [محادثة] [ثانية]` تشغّل Level Sequence على الشخصية الحقيقية (ملابسها). المشاهد تنبني بسكربتات (`Tools/Cinematics/make_*.py`)، والجمل تتوقت بـ`at=`. **السكربت يكتب فوق التعديل اليدوي.** `LS_C01_Meeting` و`LS_P_*` بقن بالمحتوى بس ماكو مهمة تشغّلهن (أول لقاء صار بالغابة).
- **الألغاز:** `ASurvivalStoryProp` بـ`NoteId=`/`Code=` + `USurvivalPuzzlePanel` (ورقة تنقرا + لوحة أرقام)، صفحة "أوراق" بالدفتر، `stuck` يطلّع تلميح. الأماكن تنبيك من `Tools/WorldGen/places_puzzles.txt`؛ الأغراض المربوطة ببنايات الملاذ تجي بـ`storyshow`.
- **مواقع البناء:** خطوة `site <id> x y r need=n...` + `USurvivalStoryStages` (يخفي الأكتورات المعلّمة `StoryShow:<flag>` لحد العلم؛ `snap` ينزّلها على أرضية اللاعب).

### 7.2.1 المرحلة الأولى (P_ERIC): فلم، صنع بالإيد، ومشاهد حيّة
- **الفلم:** خطوة `film <اسم> [محادثة]` ← `USurvivalFilmWidget` يشغّل `Content/Movies/OPEN_2.mp4` (النسخة النهائية، 536 ث = 8:56، 100 لقطة) والسطور فوقه بأوقات `at=`؛ Space مطوّل يتخطاه. ينبني من `Tools/Cinematics/opening_*.py` والجداول `Docs/Story/Opening_v5_Final.md`.
- **الكوخ (29 ديسمبر):** `SurvivalHut` يرفعه من خطوة/بداية اللعبة (مو محفوظ بالخريطة)، و`SurvivalChainLock` السلسلة. أعلامه تعبّر خطوات الصنع القديمة بـ`Quests.txt` لحد ما ينكتب النص الجديد.
- **الشغل بالإيد:** `ASurvivalHandCraft` (سيخ، مشعل، حبل علب؛ وصنع الأدوات والقوس والجنطة بعده بالكود وما ينستعمل)، `SurvivalFelling`، `ASurvivalCampfire` + `ASurvivalFireSet` (احتكاك)، `ASurvivalCarcass`، `ASurvivalRainPool`، `ASurvivalHearth`، `ASurvivalWallTorch`، `ASurvivalCanLine`، `SurvivalSkills` (المهارات ودليلها). خطوة `flag <علم>` تستنى الشي يصير.
- **البيت:** `SurvivalHousePlan` (تصميم واحد مفروض: صالة وغرفتين) + الظل الأخضر + كسوة الحجر بـ`ASurvivalBuildPiece`.
- **المشاهد الحيّة:** خطوة `livescene <اسم>` ← `SurvivalSceneDirector` (night، grave، wolves، hill، rescue1، rescue2) بلا Sequencer، والعالم حي وراها.
- **خطر الليل:** `TickNightAttack` و`TickWolves` بالقصة، و`USurvivalNightDanger` (اختبار الغروب).
- **النهاية المجانية:** `endcard 0` بعد همسة والتر. **ما موجود بعد:** علامة بناء توقف الديمو هنا؛ هسه نفس الملف يكمل لـ`JM1`.
- **ماكو سلاح ناري بالمرحلة الأولى:** مسدس والتر ينطي بـ`JM1`.

### 7.3 الرماديين والحيوانات والحرّاس
- `ASurvivalZombie`: أنواع (عادي، ضخم، متنفّس)، 6 أصوات، الحشد يعوي، يتبع الصوت. الحيوانات **نفس الصنف** بـ`bAnimal` (`SurvivalAnimal.cpp`).
- `ASurvivalZombieSpawner` (مساحة داخلية `IndoorExtent` للأماكن المسقوفة)، `USurvivalWildlifeSubsystem` (قطعان حول اللاعبين).
- الحرّاس: `SurvivalGuardBrain.cpp` (نظر، سمع، إنذار، قتال، بحث، رجوع). الارتجاج من الضربة: `SurvivalHitFlinch` (فيزياء جزئية على الجسم).
- **القتال البيئي:** `SurvivalCombat.cpp` (براميل تنفجر، مولوتوف، دخان، جهاز ضوضاء يجذب الرماديين، جرس، عش، حصار بموجات).

### 7.4 المركبات
- `ASurvivalVehicle` (Chaos Vehicles): 59 سيارة، وقود، لوحة، أضواء. **النائمة** تطفي تحديث التصادم والأنميشن (كانت تاكل 14 ms!).
- `ASurvivalRide` (دراجات، عربات صغيرة، قوارب): حركة مكتوبة بإيدنا مو فيزياء.

### 7.4.1 الحركة الخاصة (التسلق والحبال)
- `USurvivalMovementComponent` بـ`MOVE_Custom` (Climb، مثل السباحة والزبلاين): تعلّق، مشي جانبي، قفز، طلوع، سلالم (مجسّات كروية على 4 ارتفاعات). الحافات: تيغ `Climb` أو `ASurvivalClimbPath`.
- `ASurvivalHookRope` (الخطاف والحبل عبر النهر)، `ASurvivalZipline`.

### 7.4.2 الصناعة والمخيم
- `USurvivalCraftingComponent` + `USurvivalRecipeData` (47 وصفة): **التعلّم** (`known`، `item:<Blueprint>`، اكتشاف، قصة) ينحفظ؛ المحطات `ASurvivalCraftStation` (طاولة عمل، كور)؛ `SurvivalCampPieces` (سياج، طريق، مشاعل)؛ `ASurvivalPlaceGhost` يبيّن مكان القطعة قبل الوضع.

### 7.5 الواجهة
- كل الشاشات C++ (UMG + Slate): `SurvivalHUD`، `SurvivalScreens` (القوائم)، `SkillsUI`، `Film`، `InventoryUI`، `CraftingUI`، `MarketUI`، `MapUI`، `JournalUI`، `DialogueUI`، `ChapterCard`، `LoadingScreen` (MoviePlayer)، `PhotoMode`، `PadCursor`.
- **عربي من اليمين لليسار** بالواجهة، وإنكليزي كامل. الحجم 80–130%. تغيير الأزرار (`SurvivalKeys`).
- الإعدادات: رسوم (Scalability + كشف تلقائي + Render Scale Auto)، `FitTexturePool` حسب ذاكرة كرت الشاشة.
- **تصميم 30 نوفمبر – 1 ديسمبر:** الشاشات الكبيرة بلا شبابيك (العالم مضبّب ومعتّم وراها)؛ الإيقاف والشنطة والخريطة تحط `SetPause` (إلا وقت صناعة شي).

### 7.6 الصوت
`USurvivalMusicSubsystem` (أمزجة، انتقال ناعم، الخطر يرفع الصوت والحدة)، `USurvivalAmbienceSubsystem` (أجواء حسب المكان)، أصوات الرماديين والحيوانات بالتحميل المسبق.

### 7.7 الأنميشن
- إريك وميا **MetaHuman**. باقي الشخصيات من حزم (Survival_Bundle، حزم NPC).
- كل سكلتونات الحزم مضافة لـ`CompatibleSkeletons` حتى الكليبات تشتغل على الكل (Lyra للأسلحة، MC_* للحركات، AnimationsLibrary4/Romantic/Camp للمشاهد).
- الكليبات تنحمّل بالاسم وقت التشغيل ← مجلداتها لازم بقائمة الطبخ.
- **بلندر 5.2 بلا واجهة** (`Tools/Anim/`): الحركات اللي ماكو إلها حزمة تنسوّى على أجسام إريك وميا الحقيقية (مصدّرة FBX): `pairlib.py` (وضع الاثنين، retarget، IK للإيد، لف الأصابع لحد ما تلمس الجلد، فحص الدخول بالجسم)، ثم `cine_import.py` يستوردها لـ`/Game/Survival/Animations/Cinematic`. لكل مشهد: `export_<x>_refs.py` (من المحرر) ← `make_<x>_anims.py` (بلندر) ← `import_<x>_anims.py` ← سكربت المشهد. مثال الفصل 1: `make_c01_anims.py` يلگى أقرب مسافة لركوع ميا ويكتبها بـ`Out/numbers.txt`، و`make_c01_meeting.py` يقراها. **قواعد:** كل عظمة إصبع تنحط؛ الـrender يعيد قراءة الأكشن (اكتب الوضعية مفتاح قبل الصور)؛ الحكم على اللمس بالحجم الكامل باللعب؛ **الكوع مفصل** (12 ديسمبر): `P.measure_hinges(arm)` بالوضع الأصلي ثم `P.fix_arm(arm, s)` بعد كل IK للإيد — العضدين يندارن على طولهن حتى ينثني الكوع على مفصله بس، ولفة الكف (للفوك/للجوة) تروح لعظام `lowerarm_twist_01/02`، مو للساعد نفسه (اللفة على الساعد كسرت كوع ميا بالفصل 1). `hand_to()` بالمكتبة يسويها وحده. **فحص الحركات** (13 ديسمبر): `Tools/Anim/audit_batches.py run <batch>` يصوّر 64 حركة باللعبة (clipat بسرعة مبطّأة، بلا motion blur) ويقص ورقة 4x2 لكل حركة بـ`Saved/AnimAudit/`؛ clipat يلعبها للجزء الفوقاني بس، فالحبل والتسلق والركلات (تلعب نافذة بس) تتصوّر بـ`audit_live.py run <choke|knife|strikes|climb|gap>` (takedown= / stealthkill= / keyseq=). أشكال الإيد بـ`make_story_anims.py` (relaxed/open/reach/press) نسب من قبضة الملاكم (`_part_fist`). **الأسلحة** (14 ديسمبر): التعبئة IK على نقاط كل سلاح (مو كليب)، والانبطاح/الزحف/السحب وهو نايم كليبات بلندر (`prone_*` بـ`make_story_anims.py`). ملاحظة: `weapon=` يعطي مخزن مليان فلازم طلقة قبل R.
- الأسلحة: حمّالة البندقية والحزام والجراب مركّبة ببلندر (`make_gear.py`)، `UpdateGunStraps` بالكود.

---

## 8. الأداء

### 8.1 الأرقام (النسخة المطبوخة، 1080p)
| المكان | 3090 Epic | 3090 High + Auto | تقدير 3060 High |
|---|---|---|---|
| وسط البلد | 82 | 93 | ~65 |
| المول | 72 | — | — |
| المزرعة | 58 | 85 | ~53 |
| الغابة | 46 | 80 | ~45 |
| الملاذ | — | 85 | — |

**الغابة محدودة بالـGPU:** ظلال VSM (~5 ms)، Nanite raster، Lumen.

### 8.2 اللي سويناه
| المشكلة | الحل | الربح |
|---|---|---|
| 59 سيارة تحدّث تصادمها كل فريم | التحديث بس وقت الحركة؛ النائمة تطفي | ~14 ms |
| الريح تمسح ظل الطبيعة كل فريم | `ShadowCacheInvalidationBehavior = Rigid` | ~6 ms GPU |
| بيوت Blueprint بمئات القطع | `flatten` لقطع مدمجة | تقطيع 400 ← 133 ms |
| `LoadObject` وقت اللعب يجمّد التدفق | `USurvivalPreloadSubsystem` | 200–300 ms تقطيع |
| أول طلقة تجمّد ثانية | `WarmUp` للأسلحة بالتحميل | 1.2 ث |
| Lumen Hardware RT على High | مطفي بـHigh وما تحت | +0.7 ms |
| Render Scale ثابت | Auto حسب الدقة | كبير على الكروت الوسطى |
| Texture pool صغير | `FitTexturePool` حسب VRAM | بلا "Over budget" |

### 8.3 قواعد
- **القياس بالنسخة المطبوخة بس** (المحرر أبطأ مرتين، و`-game` بدون طبخ يحمّل على الخيط الرئيسي).
- أداة القياس: `exesweep.ps1` + كلمات `fps`، `cmd=`، `latecmd=ProfileGPU`.
- **الباقي:** الغابة على 3060، HLOD للمدينة، الحجم.

---

## 9. البناء والتغليف (Build & Packaging)

| الشي | الأمر / المكان |
|---|---|
| بناء المحرر | `Engine/Build/BatchFiles/Build.bat GameEditor Win64 Development -Project=...` (المحرر لازم مسدود، أو Live Coding للتغييرات الصغيرة — النصوص تحتاج بناء كامل) |
| نسخة Development | `RunUAT BuildCookRun ... -clientconfig=Development -build -cook -stage -pak -iostore -compressed` → `D:\SecondBreath\Build` |
| نسخة Shipping | `Tools/package_build.ps1 -Config Shipping` (~11 دقيقة بالطبخ المتراكم) |
| محرك 5.9 (الحالي من 19 ديسمبر) | `Tools/package_build.ps1 -Engine "C:\Program Files\Epic Games\UE_5.9" -Full -Stage D:\SecondBreath\Build59`: يقرأ `Build.version`؛ أي محرك غير 5.8 يرفض `-Stage D:\SecondBreath\Build` (نسخة الرجوع 1216) ويطبخ بـ`D:\SecondBreath\Cooked5<minor>\Windows` بدل `Cooked\Windows` |
| خط البناء (بلا خادم CI) | محلي على جهاز المالك: `Tools/Engine/upgrade_59_gates.ps1` (شروط البدء) ← `upgrade_59_prepare.ps1` (الوسم والفرع) ← `set_engine_version.py` ← `upgrade_59_build.ps1` (مشاريع VS 2022 + GameEditor/Game Development/Game Shipping + CompileAllBlueprints + check_story) ← `package_build.ps1` ← `perf_compare.ps1`. السجلات `Saved/Logs/Upgrade59`، والحالة `Docs/Engine_Upgrade_5.9_Log.md` |
| الخرائط المطبوخة | `Map_MainMenu` + `Map_World` بس (الحزم بيها ~488 خريطة عرض) |
| المجلدات المطبوخة دايماً | 77 سطر (`DirectoriesToAlwaysCook` بـ`DefaultGame.ini`): كل مجلد يحمّله الكود بالاسم |
| بيانات القصة | `DirectoriesToAlwaysStageAsUFS = Story` |

**فخاخ:**
- أي خطأ `LogBlueprint` بالطبخ يوقفه ← الأصول الخربانة تنقل لـ`Saved/RemovedAssets`.
- Game.exe جديد على طبخ قديم يكرش ← دايماً اطبخ من جديد.
- الـStaging يمسح `Saved` النسخة (الإعدادات ترجع افتراضية).
- كلمات المطوّر تشتغل بـDevelopment بس (`WITH_EDITOR || !UE_BUILD_SHIPPING`).

---

## 10. الاختبار

### 10.1 كلمات المطوّر (Dev Words)
ملف `Saved/SurvivalDevStart.txt` بأي تشغيل (محرر، `-game`، نسخة Development) يقراه الكونترولر وينفذ أوامره. أكثر من 120 كلمة، أهمها:

| الكلمة | شنو تسوي |
|---|---|
| `continue` / `pick` | يكمّل الحفظ / لعبة جديدة (دايماً إريك؛ `survivor=N` ينقبل وما يسوي شي) |
| `goto=X,Y[,Z]` + `landdelay=N` | ينقل لمتر خريطة (Z: يبدي البحث من هالارتفاع، للأماكن المسقوفة والعالية) |
| `quest=ID[:step]` `flags=a+b` | يبدي مهمة / يحط علامات |
| `storyhands` / `stricthands` | يكمّل القصة وحده (ينطي ويخلّي) / بلا غش (يكشف الـsoftlock) |
| `tapafter=N,M,K` | يدوس E بهالأوقات بعد الوصول |
| `cams=x,y,z,p,yaw;...` `snap=N` | صور من كاميرات ثابتة / صورة كل N ثانية |
| `fps` `cmd=` `latecmd=` | قياس الأداء وأوامر الكونسول |
| `wear=GasMask filter=9000` `noui` `noon` `purifier=on` | تجهيزات للتصوير والاختبار |
| `drivetest` `zipline` `animalrow` ... | اختبار أنظمة معيّنة |
| `rec=FPS recfrom=S recto=S` | يصوّر اللعب إطار بإطار (وقت ثابت مهما كان الجهاز بطيء) لـ`Saved/DevShots/Rec` ← ffmpeg يسوي MP4 |
| `followcam=D,H,YO;...` `clipat=Clip` `cine=N:LS_X` | كاميرات تمشي ويّا الشخصية / يشغّل أي كليب / يشغّل مشهد سينمائي بكاميراته (فحص الحركات) |
| `camptest` `camplist` `guardhit=` `ropeup` | اختبار المخيم والمحطات / الارتجاج / حبل الخطاف |

### 10.2 سكربتات الاختبار
- `gamerun.ps1` (سكراتش باد): ينسخ حفظ المستخدم، يشغّل `-game` بكلمات، يوقف على سطر بالسجل، يرجّع الحفظ **بالضبط**، ويجمع الصور.
- `storytest.ps1`, `exesweep.ps1`, `photos.ps1`: نفس الفكرة للقصة، والأداء، والتصوير.
- `check_story.py`: يفحص بيانات القصة كلها.

### 10.3 قواعد
- **احفظ نسخة من حفظ المستخدم قبل أي تجربة، ورجّعها بعدها** (اللعب يحفظ تلقائياً).
- **امسح `SurvivalDevStart.txt` بعد التجربة**، وإلا يخطف لعب المستخدم.
- **لا تجرّب والمستخدم يلعب** بالمحرر.
- `storyhands` يخفي الـsoftlocks؛ الإثبات بـ`stricthands` أو بلعب حقيقي.
- `-game` بدون طبخ: الملاذ والأماكن المسقوفة تتحمل ببطء ← استعمل `landdelay` ولا تحكم من أول صورة.

---

## 11. إدارة النسخ (Version Control)
- **Git + LFS**، المخزن على الهارد الخارجي `G:\GitStore\Game.git` (المشروع فيه ملف `.git` يأشّر عليه). ماكو Remote (قرارك: السحابة بعدين).
- `.gitattributes`: `* -text` (بايت ببايت، بلا تحويل نهايات السطور)، وLFS لـuasset/umap/صور/صوت/fbx/blend/r16/sav/zip/dll/exe.
- `.gitignore`: Binaries, Intermediate, DerivedDataCache, `Saved/*` ما عدا SaveGames وSaveBackup، `__pycache__`.
- **commit بنهاية كل جلسة وبعد كل بيك كبير.** بعد إعادة بيك مكان: `git add -u` حتى تنحسب الملفات اللي انمسحت.

---

## 12. قواعد الكود والفخاخ المعروفة

| القاعدة | ليش |
|---|---|
| **لا تحفظ أصل محمّل بمؤشر `static` عادي** — استعمل `TStrongObjectPtr` أو `AddToRoot` | الـGC يمسحه ← كراش (صار بصوت الصندوق والضربة) |
| مسار `LoadObject` جديد ← أضف مجلده لـ`DirectoriesToAlwaysCook` | وإلا يشتغل بالمحرر ويطلع فارغ بالنسخة |
| `ClearTimer` على مؤقت lambda لازم آخر سطر بيه | كان كراش بالنسخة المطبوخة بس |
| شخصية قصة تنتقل بعيد ← `bIsSpatiallyLoaded=False` | تختفي ويّا خليتها |
| خطوات القصة "انزل/ادخل" ← `use <باب>` مو `goto` | `goto` ثنائي الأبعاد |
| نصوص جديدة ← بناء كامل | Live Coding ما يحدّث الجدول |
| ملفات المصدر **مخلوطة** CRLF/LF ← عدّل بأداة Edit، لا `sed -i` | تخرب نهايات السطور وتطلع الملف كله بالفرق |
| PowerShell: المتغيرات ما تفرّق كبير/صغير (`$K` = `$k`)، دالة اسمها `H` تتغطى بالـalias | أخطاء صامتة بسكربتات العالم |
| سكربت PowerShell بيه عربي ← UTF-8 BOM | بدونه الأسماء العربية تخرب |
| بيك كبير بعد PIE ← محرر جديد | كراش D3D12 descriptor |
| `UPROPERTY` = القيمة الافتراضية ما تنكتب بالحفظ | أرقام النسخ والحالات تضيع |
| موديلات Tripo بعد إعادة الاستيراد بحجم جديد ← افحص التصادم | 86 موديل خلّوا غلاف تصادم ×100 (أعمدة مخفية لحد 100 م) — `tripo_fix_collision.py` |
| المحرر يفتح على `Map_MainMenu` بعد إعادة التشغيل | أوامر البيك تحتاج `openmap /Game/Survival/Maps/Map_World` أول |
| بعد أي PIE رجّع ملفات الحفظ من Git | الاختبار يكتب فوق حفظ المستخدم |

---

## 13. الديون التقنية والمخاطر

| الشي | الخطورة | الخطة |
|---|---|---|
| المرحلة المجانية ما تنوقف بنهايتها (ماكو بناء ديمو) | متوسطة | `Demo_Design.md`، المرحلة E |
| بقايا اللعب لاثنين بالكود (`PlayAs`، تصويت الحوار) | منخفضة | مراحل 4–6 من `Plans/Single_Player_Plan.md` |
| `ASurvivalCharacter` و`ASurvivalPlayerController` كبار جداً (آلاف السطور) | متوسطة | تقسيم لـComponents وقت ما نلمسهم (مو تقسيم شامل) |
| كلمات المطوّر بنص الكونترولر | منخفضة | تنفصل لملف `SurvivalDevCommands` يوم من الأيام |
| كراش Chaos نادر بتعليق السيارات | متوسطة | مراقبة؛ تقرير الكراش بالمرحلة D |
| الحجم 42 GB | متوسطة | تنظيف الطبخ بالمرحلة D |
| الغابة على 3060 | متوسطة | المرحلة D |
| هارد واحد للنسخ | منخفض – كارثي | نسخة ثانية |
| تقارير الكراش من اللاعبين | — | نضيفها قبل Playtest (R-02) |
| ~~الـexe ما انطبخ من 1 ديسمبر~~ | ✅ | النسخة السادسة انطبخت وانجرّبت 16 ديسمبر (`Docs/Playtest/Exe_1216.md`) |

---

## سجل التغييرات
| النسخة | التاريخ | التغيير |
|---|---|---|
| 2.8 | 2026-12-27 | `OPEN_2.mp4` النهائي (480 ث) بالمشروع؛ الأصوات كاملة بلغتين. |
| 2.7 | 2026-12-26 | لاعب واحد (القسم 4 انكتب من جديد: الأونلاين والشاشة المقسومة واختيار الشخصية انشالن)، المحرك 5.9، الإضافات والتبعيات من ملفات المشروع، القسم 7.2.1 أنظمة المرحلة الأولى والفلم، المشاهد السينمائية المستعملة 7، الأرقام من الكود والبيانات. |
| 2.6 | 2026-12-20 | ترحيل الحفظات القديمة انشال بطلب المالك (كل نسخة جديدة تبدأ لعبة جديدة): حُذف `SurvivalLegacyIds` (.h/.cpp/.inl) و`LegacyFingerprint` ورجوع الصوت لاسم `V_` القديم؛ يبقى فقط حذف مفاتيح الناجين الخارجة عن القائمة عند التحميل. `hero_ids.py` نُقل إلى `Tools/Story/Retired`، و`hero_ids.json` باقٍ لحارس `check_story.py` |
| 2.5 | 2026-12-18 | أدوات ترقية المحرك في `Tools/Engine` (gates/prepare/set_engine_version/build/perf_compare)؛ `package_build.ps1` يقبل `-Engine` و`-Cooked` ويحمي نسخة 1216؛ المحرك ما زال 5.8.4 لأن شروط البدء غير محققة (`Docs/Engine_Upgrade_5.9_Log.md`). |
| 2.4 | 2026-12-16 | محطات التنقية على السطح: `ASurvivalPurifier` = برج + لوحة غرفة التحكم بمحطة التنقية؛ `ASurvivalStationLight` يتبع منقّي المنطقة؛ الحفظ v4 (يرجّع الحفظات القديمة للسطح)؛ `IsUnderground` بس للترحيل والسقوط. |
| 1.8 | 2026-12-14 | فحص الحركات: `StandForAction` (يكوم من الكعدة للحركة ويرجع)، `PlayStoryClip(Name/Path, Rate, Toward)`، `PlayRespawnGetUp`، `IsHandsOnWorld`، `bUseHidHeld`، `DropDeadFromClimb`؛ الأنيم: `StandToCrouch/ProneToCrouch/CrouchToProne`، مقاعد القارب/السيارة (`AS_RowIdle/RowLoop/BoatTiller` rate 0، `CarEnter`، `SeatPassenger`)، `DeathChoice` حسب `DeathCause`، `SwimTired`، `LandHard`، `GunAnimsFor(Gun, bFemale)`؛ الزومبي `DeathFall`/`bBurning` + `AnimSet.Burn`؛ `LoadStoryAnim` يدوّر بـStory/Cinematic؛ ملفات `Tools/Anim/clips/*.py` تنقرا من `make_story_anims.py`. |
| 1.9 | 2026-12-14 | `drivetest` يبدي بعد ما ينزل `goto` بـ1.5 ث (`GDevLandedReal`) ويقبل السباحة؛ مشاهد audit_live: الأسماء بـ`AS_`، `cliptest`، مواقع rowboat/carenter؛ تصوير 46 حركة باللعب |
| 2.0 | 2026-12-14 | `ASurvivalVehicle` bDriverLeaving/GetLeaveTime (الخروج يلعب بالمقعد ثم Exit(true))؛ مقاطع الوقت (CarEnter/CarExit/RideMount/SwimClimbOut/ZipGrab) بـ`ScrubClip` بدل PlayClip غير المتكرر (كان يرجع لأول فريم)؛ `ClimbOutLeft` + `bSwimJumpDown` بالحركة؛ `ASurvivalZipline::GetGrabAlpha` (GrabTime 0.47)؛ `ASurvivalBed::LayDown`؛ `PlayStoryClip(.., StartTime)`؛ dev: bedtest=, pierbox= |
| 2.1 | 2026-12-14 | الطلوع من الماي: `GetClimbOutRootZ()` يرفع SwimLift حتى جذر المقطع = الحافة-145؛ `EClipId::SwimClimbOut` خاص (ApplySwimPelvis يدوّر كل طبقة SwimIdle 90°)؛ باب السيارة ينفتح ببداية bDriverLeaving |
| 2.2 | 2026-12-14 | الوجه: post-process `ABP_Face_PostProcess` على وجوه Dwight/Eva (`Tools/Face/face_postprocess.py`)؛ `ASurvivalCharacter::PlayFaceClip/GetFaceCurves` (رمش + فك من العلو)، `FSurvivalAnimInstanceProxy::ApplyFace` يكتب منحنيات CTRL_expressions بمخرج الـDriver (الوجه ينسخها CopyPoseFromMesh)؛ `FaceMouthGain` 1.3؛ مقاطع `/Game/Survival/Animations/Face/{AR,EN}/FA_<LineId>` من `Tools/Face/make_face_clips.py` (UMetaHumanPerformance AUDIO)؛ `USurvivalDialogueWidget::StartFace/StopFace/OnVoiceEnvelope` (OnAudioSingleEnvelopeValue)، أول لاعب محلي فقط، بلا Radio/حلم/ميت؛ `ASurvivalShopkeeper::SetVoiceLoudness` → فك `CC_Base_JawRoot` حول محور الراس الجانبي، `JawOpenSign=-1`؛ dev: face=, facegain=, faceclip=, npcjaw=, playconv=ID@scene/@bark |
| 2.3 | 2026-12-14 | `USurvivalFaceAnimInstance` (Player/SurvivalFaceAnimInstance.*): وجه الميتاهيومن بدل ABP_Face — `FAnimNode_CopyPoseFromMesh` (bUseAttachedParent، bCopyCurves، bUseMeshPose) عبر `GetCustomRootNode`، ثم مقطع الوجه/الرمش/الفك؛ يلگى الناجي بسلسلة AttachParentActor؛ بلا ناجي (القائمة) رمش فقط `ASurvivalCharacter::FaceBlink`؛ ApplyFace انشال من الـDriver؛ وحدة AnimGraphRuntime؛ يشتغل بالمشاهد (Sequencer يبدل أنيميشن الـDriver فقط)؛ dev: shoot facecine/facecine2 (cine= + faceclip=) |
| 1.7 | 2026-12-14 | الأسلحة: نقاط `MagazinePoint/ActionPoint/LoadPoint` بـ`USurvivalItemData` (من مفاصل الـSKM، `gunpoints` ← `Tools/Anim/set_gun_points.py`)؛ التعبئة = مسار الإيد اليسرة `ELeftPath::Reload` (`StartReloadPath`: مخزن / بالمقبض / طلقات+مضخة)، أصابعها من `AS_HandFist` بـ`LeftCloseWeight`، والسلاح ما يتجمّد بالتعبئة (`bOwnReload`). الانبطاح: `AS_ProneRifle/PronePistol/ProneRifleCrawl` بـ`UpdateGunLocomotion`، `ProneEquip` + `GetStowClip(Gun, bProne)`، الـpitch محصور -15..20؛ `GunLowerPitch` بالركض. أدوات: `audit_live.py` (gunrifle/gunpistol/rl<gun>/prone<gun>/pronedraw/gunsprint/guardhit/npc)، `live_grid.py`، `audit_strip.py`، dev `swapat=`. |
| 1.6 | 2026-12-13 | معرّفات ERIC/MIA/EM/HUNT (`Tools/Story/hero_ids.py` → `hero_ids.json` + `SurvivalLegacyIds.inl`)، ترحيل الحفظ `SurvivalLegacyIds::Migrate` بكل تحميل (نسخة الحفظ 3) + `LegacyFingerprint` للخطوات، صوت V_ ينرجع للاسم القديم إذا ما لگاه؛ `BP_Survivor_Eric/Mia` + CoreRedirects؛ حارس بـ`check_story.py` |
| 1.5 | 2026-12-12 | حضن القائمة ببلندر (`make_menu_anims.py`): نفس زوج حزمة Romantic، الأرجل نازلة، الإيدين بـ IK (إيد إريك على كتفها مثبتة، الثانية بس على الفخذ إذا قريبة)، ميلان راسها بالتنصيف على مسافة الشعر 1.8 سم (يستثني إيده)، الترتيب: إيدينه، الميلان، إيدينها، إيدينه مرة ثانية؛ مقعد الجذع: رفع + 30 سم لورا بـ numbers.txt → BodyOffset؛ `menu_capture.ps1` يصوّر القائمة بـ PrintWindow |
| 1.4 | 2026-12-12 | مشهد والتر ببلندر (`make_walter_anims.py`): `pairlib.pawn` لجسم غير الأبطال (CC rig)، retarget للعظام اللي أبوها مو بالكليب، عظام اللف `cc_base_*_forearmtwist`؛ البندقية تتربط بوالتر وتنكي كل لقطتين من `gun_walter1/2.json` (فضاء الميش، UE)؛ مسافة المصافحة تنقرا من `numbers.txt`؛ زوايا الدوران بالمشاهد تنفك (180→-164 جان يلف 344°). |
| 1.3 | 2026-12-12 | الكوع مفصل: `measure_hinges`/`fix_arm` بـ`pairlib` لكل مشاهد اللمس (الفصل 1، المدرسة، سطح 12 و15). |
| 1.2 | 2026-12-12 | المشهد يرتفع فوق أرضية اللاعب (`FloorScenes`)؛ الأيادي تبني على الموقع؛ الفأس بالبداية. |
| 1.1 | 2026-12-12 | الكود 76.5 ألف سطر؛ الأصوات والمشاهد والألغاز ومواقع البناء (7.2)؛ القتال البيئي والارتجاج (7.3)؛ التسلق والحبال، الصناعة والمحطات (7.4.x)؛ الواجهة الجديدة؛ بلندر للحركات والحمّالات (7.7)؛ كلمات `rec=`/`cine=`/`clipat=`...؛ فخاخ جديدة؛ ديون: الـexe. |
| 1 | 2026-11-22 | أول وثيقة تقنية: المحرك، التنظيم، هيكل اللعب، الشبكة، العالم والـBake، البيانات، الأنظمة، الأداء بالأرقام، البناء، الاختبار، النسخ، القواعد، الديون. |
