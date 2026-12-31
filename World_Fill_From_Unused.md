# ملء العالم بالمحتوى غير المستخدم

**التاريخ:** 2026-12-19 · **الفرع:** engine/5.9
**المصدر:** `Docs/Content_Audit.md` + `Saved/ContentAudit/{classification.json, folders.tsv, packages_unused.tsv}` + وثائق العالم (`Level_Design.md`, `World_Fill_Plan.md`, ملاحظات الكتل والأماكن) + أربع قوائم اقتراحات (مبان، دعائم، طبيعة، حياة) + تقرير ناقد طُبّقت تصحيحاته كلها.

> **ملاحظة 26 ديسمبر 2026:** القصة النهائية في `Story/01_Canon.md` فوق هذه الخطة: اللعبة فردية بشخصية إريك، وMia لا تُلعب (تدخل القلعة في الفصل 12 وحدها ولا يراها اللاعب). غابة B4 حول بيت إريك تبقى خالية من المباني والناس والسلاح الناري. القوائم اقتراحات، لا شيء منها يعني أنه وُضع في العالم.
>
> **الفكرة:** نحو 200 GB من المحتوى المشترى لم يُطبخ في النسخة 1216. قال المالك: "هناك أشياء كثيرة لا نستعملها، أريد أن أملأ العالم بها". لذلك هذا المحتوى **مادة بناء للعالم، لا نفايات**. هذه الوثيقة تربط كل حزمة صالحة بمكان محدد في الخريطة، وبالأداة (Tools script) التي ستضعه.
>
> للقراءة والقرار فقط. لم يُنقل ولم يُحذف أي ملف.

**قواعد المشروع المطبّقة على كل سطر:** العالم أمريكا (لا لافتات عربية أو عراقية)، **لا رموز دينية** (لا صلبان ولا أهلّة ولا كنائس أو مساجد، والطب = قلب + نبض)، **لا أماكن تحت الأرض** (حُذفت المحطات والأنفاق عمدا)، الأسماء أمريكية، والطابع واقعي بعد الكارثة (الخيالي والفضائي والسحري والكرتوني لا يصلح إلا إذا أُعيد استعماله بشكل معقول).

**العلامات في الجداول:**
- **جديد** = مكان غير موجود اليوم.
- **(إعادة استعمال)** = قطعة من حزمة لا تناسب الطابع كاملة، تُستعمل منها أجزاء فقط أو بعد تغيير اللون أو المادة.
- **الملاءمة:** ممتاز / جيد / يحتاج عمل.
- **MB:** حجم الحزم غير المستخدمة على القرص. الحجم بعد الطبخ أصغر بكثير، لأن الخامات ستُخفَّض إلى 2048 أو أقل (القسم 5).

---

## 1. الملخص

| البند | GB تقريبا |
|---|---:|
| مجموع غير المستخدم (من تدقيق المحتوى) | **199.6** |
| **له مكان مؤكد في العالم** (بعد تصحيحات الناقد) | **~58** |
| له مكان **بشرط** (يحتاج عمل أو فحص أولا: DeepWaterStation وأرضيات FactoryDistrict ودعائم UndergroundTunnel ومباني PostApocalypticCity وغيرها) | **~26** |
| **نفايات حقيقية** (خرائط عرض، خارج الطابع، نسخ مكررة) | **~64** حزم + **11.5** ملفات خام Brushify |
| **للاحتياط** (لا مكان الآن، ويبقى في المشروع أو الأرشيف لوقت لاحق: بقية شخصيات F_MegaBundle، وبقية ألوان YI، وحزم صغيرة لم تُفحص) | **~50** |

**أرقام مهمة:**
- ما يُطبخ فعلا من الـ 58 GB بعد تخفيض الخامات إلى 2048 يقدَّر بـ **6 إلى 10 GB** فقط. الـ exe الآن 38 GB.
- أغلب الوزن خامات 4K و8K. الشبكات (meshes) نفسها خفيفة.
- أكبر الحزم التي تحصل على مكان: `Brushify/DistanceMeshes` (أفق الجبال، 6 GB صالحة من 17.7)، `Downtown_West` (B1)، `FactoryDistrictBundle` (الميناء وC1)، `ModernCityBundle` (البنك والمدرسة والمطعم والبولينغ وشقة Daniel)، `SurvivorBase`، وألوان `YI_ModularZombies` و`Survival_Bundle`.

**تغيير في خطة الأرشفة:** أي شيء له مكان هنا **لا يُؤرشف** حتى لو كان في `Content_Audit.md` تحت "أرشفة مؤكدة". أهم الحالات: `Brushify/DistanceMeshes` (الجبال الصالحة فقط)، و`ModernCityBundle` (Bank وClassroom وBowlingAlley وWillsRoom وSkyScrapersPack01 وRestaurantScene)، و`Downtown_West/Assets`، و`PostApocalypticCity/Meshes/Buildings`، و`SD_Art` (الممرات والسلالم فقط)، و`YI_ModularZombies` (لونان إضافيان لكل نوع). أما القسم 4 فهو قائمة ما يمكن حذفه أو أرشفته فعلا.

---

## 2. حسب المكان (بترتيب الخريطة)

### كل الكتل: محطات التنقية الـ 16 (`Tools/Plant/make_plants.py`, `make_outside_props.py`)

قرار الناقد: حزمة واحدة متناسقة، لا خمس حزم. يجب أن تبقى صناديق الفيوز والصمامات **الزخرفية مختلفة في الشكل** عن قطع التصليح الحقيقية التي يأخذها اللاعب.

| الحزمة | ماذا | كيف وأين | القيمة | الملاءمة | MB |
|---|---|---|---|---|---:|
| `OvergrownFactoryENV/Meshes/Props` | مولدات ديزل، مضخات، لوحات كهرباء، رافعة برجية | 1-2 مولد ومضخة ولوحات في قاعة كل محطة (جدرانها من الحزمة نفسها ومطبوخة) | المحطة تُقرأ كآلة تعيد تشغيلها | ممتاز | 1264 |
| `PostABundle/Models/Structure` (أنابيب، خزانات، فتحات تهوية) + `electric_box` + `industry_light` | خزانات أرضية، أعمدة أنابيب، علب كهرباء | خزانان ورف أنابيب بين المبنى والبرج، وعلب على جدار غرفة التحكم بجانب `SM_PlantControlDesk` | أماكن معقولة لمهمات التصليح | ممتاز | 245 |
| `SurvivorBase/Meshes/Electric` + 4 قطع `IndustryPropsPack6` | 6 صناديق فيوز، مولد صغير، راديو | بنك فيوز على الجدار (هدف خطوة "اقلب القواطع" في الكتل الـ 12 البسيطة) | جو + خطوة تصليح جاهزة | ممتاز | 10 |
| `SD_Art/Industrial_Infrastructure` (**الممرات والسلالم فقط**) | ممرات معدنية، سلالم بقفص | حلقة ممر حول المولد وسلم إلى برج الفلتر، بـ ISM عبر 16 نسخة | أرض عالية للهرب من الرماديين | جيد، أو يُحذف | ~1000 من 3421 |
| `LensFlareVFX/Materials` (~6 مواد، خامات 512) | توهج | توهج أخضر/أحمر/كهرماني على مصباح البرج (`ASurvivalPurifier`) وأعمدة الإنارة (`ASurvivalStreetLight`) | Pillar 1: ترى من بعيد أي كتلة شغّالة | جيد | ~30 |

### كل العالم: الأفق والطرق والأعداء والصوت

| الحزمة | ماذا | كيف وأين | القيمة | الملاءمة | MB |
|---|---|---|---|---|---:|
| `Brushify/DistanceMeshes/{Mountain_Generic_01-04, Generic_Erosion_01-04}` | جبال بعيدة ضخمة | **جديد** حلقة أفق غرب وشمال الخريطة، 8-12 نسخة على بعد 0.6-2 km، دائمة التحميل. أداة جديدة `Tools/WorldGen/make_horizon.ps1` → `places_horizon.txt` | الحد يُحل بالفن لا بجدار خفي (Level_Design 1.2.1) | ممتاز | 5014 |
| `Brushify/DistanceMeshes/Moorland_01-04` | تلال عشبية منخفضة | **جديد** أفق الجنوب خلف A4/B4/C4/D4، 4-6 نسخ | يغلق الحافة الجنوبية "المنسية" | ممتاز | 953 |
| `YI_ModularZombies/Textures` + MIs غير المستعملة | ألوان جلد وملابس للزومبي | جدول لكل كتلة في `ASurvivalZombie::BuildLook` (`SurvivalZombie.cpp`): عمال بقمصان السلامة في C1، قبعات صوف في D1، بولو في B3، جلد محترق في B1، جلد شاحب في D2. لونان إضافيان لكل نوع فقط | أكثر عدو يراه اللاعب يصبح متنوعا. لا draw calls إضافية | ممتاز | ~2100 من 7119 |
| `ForestAnimals/Textures` (ألوان فرو) | ألوان إضافية لـ 18 حيوانا | `BuildAnimalLook` حسب البيئة: ذئاب رمادية في A1، دببة داكنة في A4. Ash Wolf ودب الحفرة بفرو ثابت خاص | الحيوانات تبدو محلية | ممتاز | 1101 |
| `SurvivorBase/Blueprints/BP_UtilityPole` (أو مجموعة أعمدة **واحدة**) | أعمدة كهرباء | **جديد** `make_powerlines.ps1` من نقاط `Roads/Country`. **أسلاك static mesh، لا 600 BP بأسلاك spline** | خطوط ترشد العين على الطرق | جيد | 1200 |
| `FactoryDistrictBundle/.../{Ad_01, Ad_02, OldVan_01, CoveredCar_01}` | لوحات إعلان، فان قديم، سيارة مغطاة | لوحة كل ~400 م على الطرق (نص إنجليزي فقط، بعد الفحص) + أنواع جديدة في `make_roadside_scenes.ps1` | معالم على الطريق | جيد | 690 |
| `Mega_Survival_Tools` (معدات تخييم) + `SurvivorBase` (أكياس نوم، موقد حجري) | عُدّة مبيت | نوع سابع في `make_roadside_scenes.ps1`: "مبيت متنزه" | تنوع مشاهد الطريق، غنائم | ممتاز | 20 |
| `SurvivorBase` (عُدّة كراج) + `Mega_Survival_Tools` (بطاريات، زيت، جالونات) | عُدّة كراج | `make_garage.ps1` + مشهد "سيارة معطلة" | يرتبط بنظام الوقود | ممتاز | 15 |
| `SafetyAndServicePack/Characters/{Officer,Security}` + **`PostABundle/Vehicles` (إسعاف، شاحنة بريد)** | شرطي، حارس أمن، سيارة إسعاف | نوع "حاجز شرطة" في 3-4 من مشاهد الطريق الـ 19 (جثث + غنائم ذخيرة). الإسعاف عند بوابة D2 (من تصحيح الناقد، القسم E) | قصة بلا كلام، غنائم | ممتاز | 250 + ~33 |
| `FactoryDistrictBundle/UrbanDistrict/Audio/S_CarAlarm` | إنذار سيارة | 5-10% من سيارات الزحام في B2/B3/D2 فخاخ: الضربة تطلق الإنذار ونظام الضجيج يجذب الحشد | خطر ناشئ | ممتاز | 3 |
| `UltraDynamicSky` VehicleWindowWeather | مطر وثلج على زجاج السيارة | يُركَّب على `ASurvivalVehicle` المشغولة فقط | إحساس القيادة | جيد | 3 |
| `Brushify/Meshes/Roads` (طين وتراب فقط) | مواد طرق ترابية | ديكالات spline على الطرق الوعرة (`make_roads.ps1` نوع "track" أو `make_tracks.ps1` جديد) | كل مكان في الغابة له طريق ظاهر | جيد | ~600 من 1535 |
| `Effects` (أغلفة الرصاص والتتبع) | خروج الأغلفة | في حدث الإطلاق في مكوّن السلاح (بند "shell casings" في القائمة) | إحساس السلاح | جيد | 15 |
| `VFX_Bundle/RealisticBlood` | برك ودم وآثار سحب | بجانب الجثث بالأدوات نفسها التي تضعها (D2، Port Mercy، A3، مشاهد الطريق، C1) | أثر السحب = شيء في الداخل | ممتاز | 277 |
| `MegaMagicVFXBundle/N_FlameBlast` + `/Game/Audio/Sounds/{Explosions,Grenade,Foley_Misc}` | انفجار + أصوات | **إصلاح خطأ:** إضافة المجلدات إلى الطبخ (بعد انتهاء الطبخ الحالي). تلوين FlameBlast برتقاليا دخانيا بلا بريق سحري | يجعل مهمات القتال الحالية تعمل في exe | ممتاز | 30 |
| `InterfaceAndItemSounds` | صوت عملة وغنيمة | ServerBuy/ServerSell + أخذ الغنيمة | تغذية راجعة للتجارة | جيد | 35 |
| `Ultimate_Game_Sound_Effects_Bundle` (مطبوخ) | مكتبة أصوات | أصوات محيطة لكل مكان (رافعة وطيور نورس في D1، تقطير في D2، طنين في C1). **تُكتب القائمة قبل تقليم المجلد، ثم يُقلَّم** | أماكن مسموعة | جيد | 0 |
| `YI_ModularZombies/Sounds/Master` | جو مخيف طويل | مجموعة الليل للكتل المطفأة في `SurvivalAmbienceSubsystem` | الكتلة النظيفة تُسمع مختلفة | جيد | 46 |

### A1 Northern Peaks (ثلج، مطفأة)

| الحزمة | ماذا | كيف وأين | القيمة | الملاءمة | MB |
|---|---|---|---|---|---:|
| `Brushify/Meshes/Cliffs/{Cliff_Huge, Cliff_Spiky, Spire, Arch}` | جروف، أبراج صخرية، قوسان طبيعيان | 25-40 جرفا على المنحدرات (`make_cliffs.ps1` جديد → `places_cliffs.txt`)، 3 أبراج قرب MineCamp، قوس للمطل. مواد الثلج | معالم + تسلق + سبب لزيارة الزاوية الشمالية الغربية الفارغة | ممتاز | 420 |
| `Brushify/Meshes/Canyons` **(إعادة استعمال)** | جدران وديان | 10-15 في الوديان المنخفضة **بعد تلوينها رماديا أو بنيا** (الأحمر يبدو جنوب غرب أمريكا) | ممر نحو MineCamp | يحتاج عمل | 493 |
| `Brushify/Meshes/Foliage` + MIs `_Snow/_Winter` | أشجار وشجيرات مثلجة | **استبدال فقط** فوق 120 م في `make_nature.ps1` (NT_Cedar_Snow وغيرها). نفس عدد النسخ | يطابق ثلج A1 | ممتاز | 70 |
| `Fab/Megascans/Plants` (Tundra_Grass) | عشب جبلي | فوق ~150 م في A1/A2، **يحل محل** العشب الأخضر | برد وعزلة | جيد | 142 |
| `UltraDynamicSky` (Snow_Pile_Spline, Temperature_Volume, FreezingBreath) + `EasySnow` | أكوام ثلج، بخار نفس، ثلج تذروه الريح | عند MineCamp والمحطة وبداية الحبل المنزلق (`make_west_places.ps1`) | جو بارد | جيد | 80 |
| `Mega_Survival_Tools` (فأس منجم، عربة أدوات) + `Adventure_Pack` Crampons/IcePike | أدوات تعدين وتسلق | MineCamp: **كومة ركام وعربات خام على سكة سطحية قصيرة ومنحدر تحميل خشبي فقط. لا مدخل منجم ولا بوابة صخرية** (قاعدة لا شيء تحت الأرض) | تلميح للتسلق | جيد | 45 |
| `UndergroundTunnel/Meshes/Props` (السطحية فقط: براميل، أسطوانات غاز، صناديق) | دعائم مرافق | MineCamp والمحاجر. **تُفحص اللافتات: لا كلمة نفق أو مخرج** | غنائم، براميل للقتال | يحتاج عمل | جزء من 2760 |
| `LookoutTower/Meshes` | أثاث كوخ | كوخ MineCamp: فانوس، معلبات | غنائم | ممتاز | (ضمن A4) |

### A2 Highlands (قرية Zack's Wolves)

| الحزمة | ماذا | كيف وأين | القيمة | الملاءمة | MB |
|---|---|---|---|---|---:|
| `ContainersHouseCH/StaticMesh` | بيوت حاويات مكسوة بالخشب | 8-12 كوخا بشرفات على الهضبة (`make_gangs.ps1` / `make_ch11.ps1`)، تحل محل بيوت الضواحي الثلاثة (Purchase_List #15)، ومبنى حقيقي للعيادة | قرية مأهولة معقولة، مسرح C11 | ممتاز | 358 |
| `Brushify/Meshes/Cliffs/{Cliff_Large, Outcrop}` | جروف ونتوءات | 12-20 حول الهضبة ذات الـ 82 م، والطريق اليدوي حر بمسافة 15 م | القرية تبدو قلعة طبيعية، تسلل في C11_V | ممتاز | 160 |
| `Brushify/Meshes/Props` S_Stone_Fence / S_WoodenFence | أسوار حجر وخشب ريفية | مدرجات الهضبة **(بدلا من جدران Necropolis القوطية)** | ساتر، توجيه | جيد | (ضمن 190) |
| `Brushify/Meshes/Foliage` (خلنج، عرعر) + MoorRock_02 | خلنج بنفسجي، عرعر، صخرة | المراعي بين القرية والمطل | جمع ألياف وحجر، لون | جيد | 56 |
| `CityBuildingsMP/Hospital/Meshes/Interior_Elements` + `SurvivorBase/Meshes/Medical` | سرير، ستائر، عربة، حبوب | العيادة (C11_J الولادة الأولى) بدل المكعبات. **دون طبيب حي**: هذا مشهد Mia، الممرضة والمعالجة | الغرف تُقرأ صحيحة (قلب ونبض فقط) | ممتاز | 252 + 10 |
| `LookoutTower/Meshes` | شطرنج، إبريق | المطل (263,1301) | جو | ممتاز | — |
| `AnimationsLibrary4/.../MedievalCraftAnims` + `RPGEnvironmentVFX` (NS_ForgeSparks فقط) | حركات حدادة + شرر | الحداد **Carl** قرب محطة A2 | التاجر يعمل حرفته، توهج ليلي | ممتاز | 56 + 10 |

### A3 Dead Forest (Old Town، Charcoal، Convoy)

| الحزمة | ماذا | كيف وأين | القيمة | الملاءمة | MB |
|---|---|---|---|---|---:|
| `Brushify/Meshes/Foliage` (MIs جافة، صنوبر ميت، جذوع) + `Rain_Forest` SM_DryLeaves | أشجار ميتة وأوراق جافة | **استبدال** ~60% من أشجار A3 (`make_nature.ps1`)، بلا زيادة في العدد | يطابق ورقة الكتلة ("أشجار ميتة ورماد") | ممتاز | 70 |
| `FactoryDistrictBundle` (CoveredCar, OldVan, WheelTire) | سيارات مغطاة وإطارات | ساحة خردة Frank في Old Town | هوية تاجر الخردة | جيد | (ضمن 690) |
| `Mega_Survival_Tools` (عربات) + `LookoutTower` (خشب) | طاحونة على الجدول | **(إعادة استعمال)** فكرة الطاحونة ممكنة بقطع خشب أمريكية. Dungeon water wheel فقط بعد إعادة التلوين ودون القطع ذات الأطواق الحديدية | معلم لـ Old Town | يحتاج عمل | 15 |
| `PostApocalypticCity` BP_SUV (قابلة للقيادة) | سيارة دفع رباعي | واحدة من سيارات القافلة تصبح قابلة للقيادة (خزان فارغ + جالون في الصناديق = مهمة صغيرة). Reparent إلى `ASurvivalVehicle` | سيارة حيث المشي طويل | جيد | 106 |
| `EasyAtmos` (جمر، دخان) | جزيئات | **جديد** مزرعة محترقة صغيرة (World_Fill_Plan بند 12، 700-1000 × 2700-2900) في `make_west_places.ps1` | قصة بلا كلام | ممتاز | 14 |
| `EasyFog` | ضباب أرضي | تجاويف A3، أقل من 10 بطاقات في المكان | جو مخيف | جيد | 9 |
| `Fantastic_Dungeon_Pack` عظام وشباك عنكبوت | عظام، شباك | داخل بيوت A3/B3 المهجورة | قصة بلا كلام | ممتاز | 5 |

### A4 Black Forest (Lookout، Ranger، Logging، Refugees، Wolf Den)

| الحزمة | ماذا | كيف وأين | القيمة | الملاءمة | MB |
|---|---|---|---|---|---:|
| `LookoutTower/Meshes` (مطبخ، سرير، كتب، راديو، منظار) | أثاث الكوخ | **تمريرة واحدة** للبرج (`make_a4_tower.ps1`) وكوخ الحارس (`make_south_places.ps1`). جبال `SM_Mountain` **لا** (الأفق من Brushify) | غنائم، مكان نوم في منتصف طريق MIA1 | ممتاز | 954 |
| `Fishermans_Cabin` (Wood_Cutting_Set) + `Mega_Survival_Tools` (منشار آلي، جذوع، فؤوس) | عُدّة تحطيب | معسكر Logging (275,3327) | يرتبط بـ SQ_YUS1 | ممتاز | (ضمن 250) + 45 |
| `CasualPackV2/Girl1` + `CasualPackV1/Girl_001` | امرأتان | لاجئات حيات في مخيم Refugees (817,3711)، ويُبعد مولّد الزومبي 60 م | أول ناس ودودين خارج Haven | ممتاز | 218 |
| `Adventure_Pack` (حبل غسيل، أبواب أكواخ) | علامات حياة | مخيم اللاجئين | حياة | جيد | 250 |
| `BUNDLE_Romantic_Animations` (عناق وجلوس فقط) | زوجان | زوجان من اللاجئين متكوّران عند النار | دفء | جيد | 255 |
| `Fantastic_Dungeon_Pack` عظام | عظام | Wolf Den (981,3215) | إنذار بالخطر | ممتاز | — |

### B1 Old Quarter (مدرسة C10)

قرار الناقد: **هوية رئيسية واحدة** = `Downtown_West` Main Street + "Burned Block" صغير. مباني PostApocalypticCity في D2/C3 فقط.

| الحزمة | ماذا | كيف وأين | القيمة | الملاءمة | MB |
|---|---|---|---|---|---:|
| `Downtown_West/Assets/{Building_A, Building_B, Awnings}` + 3-4 مجموعات خامات | واجهات محلات من 2-3 طوابق | **جديد** "Main Street": 8-12 واجهة بمظلات، 2-3 محلات بأبواب E وغنائم. `make_oldquarter.ps1` جديد مع clearbox مثل `make_malls.ps1` | هوية لـ B1 (الكتلة الوحيدة بلا هوية) | جيد | 3056 |
| `ModernCityBundle/Classroom` (بلا Maps) | صفوف، خزائن، سبورة | 2-3 صفوف وممر خزائن حول الصالة (`make_school_gym.py`)، أسرّة الأطفال في صف | غرف C10 (Zoe والأطفال) | ممتاز | 817 |
| `SurvivorBase` (فيل خشبي، شطرنج، فرش) + `LookoutTower` (كتب) | ألعاب وفرش | مخيم فرش داخل الصالة | جزء من Purchase_List #23 | جيد | 8 |
| `SafetyAndServicePack/Characters/Firefighter` | إطفائي | **جديد** "Burned Block": زاوية محترقة، 2-3 جثث إطفائيين، نار VFX مطبوخة. `make_b1_fire.ps1` → `places_b1fire.txt` | عمود دخان كمعلم | جيد | 110 |
| `PostABundle/Models/Props/Debris` + Wires + لافتات طرق أمريكية | ركام، أسلاك، لافتات | تمريرة شوارع في `make_city.ps1` (ISM "instance City") | تنوع الشوارع | ممتاز | 95 |
| `Rain_Forest` (لبلاب) | لبلاب على الجدران | 150-300 ستارة في B1/B2/D2/C3، عبر ISM | "النفس الثاني": الطبيعة تستعيد المدينة | ممتاز | 180 |
| `Adventure_Pack` + `PostABundle` سقالات وسلالم | سقالات | 4-6 تسلقات جديدة على واجهات B1/C3/C1/D1 (`make_climb_places.py`) | هرب + غنائم على السطح | جيد | 130 |

### B2 Downtown

| الحزمة | ماذا | كيف وأين | القيمة | الملاءمة | MB |
|---|---|---|---|---|---:|
| `ModernCityBundle/BankBuilding` | بنك كامل | **جديد** "First Harlow Bank" قرب Greenfield Mall، `make_bank.ps1` + لغز خزنة (`make_puzzles.py`)، غنائم Token | معلم أمريكي، لغز، غنائم ثمينة | ممتاز | 1740 |
| `ModernCityBundle/SkyScrapersPack01` | 12 ناطحة سليمة | 4-6 أبراج مظلمة **للأفق فقط**. مكتب Hawke **يبقى** فوق `SM_Destroyed_Skyscraper_03` | معلم تراه من أي مكان | جيد | 622 |
| `Ruined_Modern_Buildings` (أرقام غير مستعملة + Skyscraper_02 + Flatten_01-05) | أطلال، ناطحة محطمة، مبان منهارة | في مجموعة `make_city.ps1`. المنهارة حول حلقة القلعة وسور C1. 13 و47 وSkyscraper_12 تبقى مستبعدة | تنوع، ساتر في C12 | ممتاز | 960 |
| `PostABundle/Furnitures/{Industrial, House}` | مكاتب، ملفات | مكتب **Hawke** (حزمة واحدة؛ `LeartesStudiosOffice` **لا**). مواقع المكتب في المشهد السينمائي ثابتة | مكتب النهاية B يبدو حقيقيا | ممتاز | 75 |
| `ModernCityBundle/WillsRoom` | غرفة معيشة | شقة Daniel (C11_W)، خامات 2048، بعد قياس المساحة الحرة | غرفة عاطفية | ممتاز | 826 |
| `BusinessPack/Characters` (7) | موظفو مكاتب | جثث في السلالم في الطريق إلى مكتب Hawke وفي ساحة طعام المول، مع رسائل SQ_LET | قصة بيئية | ممتاز | 740 |
| `FactoryDistrictBundle/ConstructionSite` (جرافة، حاويات، حواجز) | موقع بناء | موقع مسوّر عند برج غير مكتمل + طريق تسلق. الشاحنة `MCE01 BP_ConstructionTruck01` هنا فقط (static) | تسلق وغنائم | جيد | 1513 |
| `Downtown_West/Assets/Props` (نافورة، نسر، مقاعد، صنابير حريق) | دعائم ساحة | ساحة المول أمام Greenfield، صنابير وأغطية مجارٍ في `make_sidewalks.ps1`. النافورة خامات 1024 | هوية مدينة أمريكية | جيد | 1697 |
| `CityBuildingsMP/ShoppingMall` + `AssetsvilleTown` (مجمدات، رفوف) + `Sound` | تجهيزات مول وأصوات | Greenfield والمولات الثلاثة. صوت المصاريع عند تشغيل المولد (SQ_RG_B2) | غنائم، تغذية راجعة | جيد | 625 + 19 + 40 |
| `SafetyAndServicePack` Security | حارس أمن | جثة في غرفة المولد بالمول | قصة، مفاتيح | ممتاز | (ضمن 250) |

### B3 Suburbs (188 بيتا، Blue House)

| الحزمة | ماذا | كيف وأين | القيمة | الملاءمة | MB |
|---|---|---|---|---|---:|
| `PostABundle/Models/Structure` (صناديق بريد، شوايات، كراسي حدائق، "للبيع") | دعائم الفناء | تمريرة "yards" في `make_furniture.ps1`، 2 م بعيدا عن أبواب E، "instance Furniture" | الضواحي تبدو مهجورة لا فارغة | ممتاز | 25 |
| `ResidentialHouses/Meshes/{StreetSigns, Bathroom, Drinks}` | لافتات شوارع، حمامات | لافتات بأسماء أمريكية عند التقاطعات (`make_roadsigns.ps1`)، والحمامات في جداول `make_furniture.ps1` | تنقل وتنوع غنائم | جيد | 1200 |
| `AssetsvilleTown/Meshes/InteriorProps/{Other, Portraits}` | صور وبوسترات | جدران البيوت | بيوت شخصية | ممتاز | 72 |
| `Rain_Forest` (زهور وسياج) | زهور حدائق | 3-6 كتل في كل فناء أمامي، وحديقة Blue House | قصة وأعشاب | ممتاز | 160 |
| `ModernCityBundle/BowlingAlley` | صالة بولينغ | **جديد** "Harlow Lanes" عند الحافة (~1300,2800)، `make_bowling.ps1`، قتال حشد داخلي | غنائم وساحة قتال | جيد | 521 |
| `Downtown_West` Prop_Statues_Playground | ألعاب ملعب | حديقة محطمة | تناقض عاطفي | ممتاز | (ضمن 163) |
| `Rain_Forest` Elm | أشجار كبيرة | 40-60 شجرة شوارع | ظل | جيد | (ضمن 150) |

### B4 Forest Camp (Battalion 41) + Sawmill

قرار الناقد: **تمريرة واحدة** `make_ch6.ps1` / `make_gangs.ps1` لكل ما في المعسكر.

| الحزمة | ماذا | كيف وأين | القيمة | الملاءمة | MB |
|---|---|---|---|---|---:|
| `SurvivorBase/Meshes/{Weaponry, Generic}` | ميدان رماية، مظلات ذخيرة، صحن قمر صناعي، جابيونات | ميدان رماية واحد خلف معسكر Ray، مظلات، لوحة خرائط، برج مراقبة | هوية عسكرية | ممتاز | 1300 |
| `Adventure_Pack` WeaponCloset / BigCloset | خزائن | في خيمة القيادة، خامات 1024 | خلفية خطاب الفصل 12 | جيد | 200 |
| `F_MegaBundle/Meshes/Presets` (10-12 فقط) | نساء بزي تكتيكي | 4-6 جنديات في Battalion و~6 في Air Guards بالقلعة. مفتاح PackLooks في `SurvivalShopkeeper.cpp` | العصابات المسلحة تبدو عسكرية | ممتاز | ~600 من 4052 |
| `SampleAnimationPack` (مشي بالبندقية) | دورية | جنديان يدوران حول المعسكر | تسلل | جيد | 92 |
| `BoxingAttacks/SOUTHPAW` | ملاكمة يسارية | نصف الخصوم في حلبة التدريب | تنوع | جيد | 38 |
| `Brushify/Meshes/Ground/Forest/TreeTrunks` | جذوع وأرومات | **جديد** Sawmill (World_Fill_Plan بند 4، 1300-1700 × 3650-3850) في `make_south_places.ps1`، NT_Stump قابلة للقطع | SQ_YUS1 + يملأ الحافة الجنوبية | ممتاز | 94 |
| `PostApocalypticCity` BP_SUV | سيارتان | بعد `battalion_ally` | مكافأة | جيد | (ضمن A3) |
| `PostABundle` متجر محطة وقود | محطة ERIC1 | عدّاد، 3 رفوف، آلة مشروبات، مضختان (`make_eric1.ps1`) | أول مكان في قصة Eric | ممتاز | 80 |
| مقابر | — | **أُسقطت:** شواهد Necropolis (خطر الصلبان). إن لزم: ألواح خشبية بأسماء مرسومة من Blender لـ ~~Jimmy (جندي المقدمة)~~ (انلغى)، لا لـ Grady (حي) | — | — | 0 |

### C1 Industrial + Horizon

| الحزمة | ماذا | كيف وأين | القيمة | الملاءمة | MB |
|---|---|---|---|---|---:|
| `FactoryDistrictBundle/UrbanDistrict/Environment` (Wall/Brick/Column) + `AbandonedFactory` | جدران صناعية، أعمدة، نوافذ مصنع | جدران الساحات والملحقات بين المباني (`make_industrial.ps1`) وأرضية `make_ch13.ps1`. 3-4 مجموعات جدران فقط | أخطر كتلة تصبح أكثف | جيد | 3290 |
| `PostABundle` (هياكل دبابات، أنابيب خرسانية، حاويات، مكاتب صناعية) | دعائم صناعية | متاهات بين المباني، وأثاث المكاتب | قطع خط الرؤية عن المتنفّسين | جيد | 110 |
| `ModernCityBundle/Modern_Office` | مكاتب مفتوحة | خلف عيادة الموظفين (MIA2، دفتر المريض صفر) في `make_lab.ps1` / `make_mia2.ps1` | أدلة قصة | جيد | 619 |
| `DeepWaterStation` **(إعادة استعمال)** | أبواب، شاشات، طاولات مختبر، أسرّة | فقط هذه القطع، **دون نوافذ دائرية أو فتحات غواصة**، بلون Horizon الأبيض والأخضر، خامات 2048. وإلا تُسقط | ذروة القصة تبدو مختبرا مغلقا | يحتاج عمل | ~1500 من 7300 |
| `MCE01` BP_MSecurityCamera_B + ديكالات | كاميرات | على أسوار وأبواب Horizon. **لا تلمس** BP_MBuilding01/02/05 (مراجع نصية) | تهديد Horizon | يحتاج عمل | جزء من 1500 |
| `BusinessPack` + `SafetyAndServicePack` Security | علماء ومديرون، حارس | جثث خلف الأبواب المدرعة وعند البوابة الجنوبية | قصة الذروة | ممتاز | (ضمن B2) |
| `Survival_Horror_II_GameMusicPack` | موسيقى رعب | داخل Horizon و Heart (قرار المالك، القسم 5) | جو | جيد | 619 |

### C2 Citadel (Hawke's Air Guards)

| الحزمة | ماذا | كيف وأين | القيمة | الملاءمة | MB |
|---|---|---|---|---|---:|
| `FactoryDistrictBundle` (ConcreteFence, Gate_01/02, MetalEntrance) + `SurvivorBase` chainfence door/pole/lock + `JustBStudios` barbedwire | سياج خرساني، زنازين من شبك، أسلاك شائكة | **حظيرة السجن** (Vera تديرها) في `make_citadel_barracks.ps1` / `make_ch12.ps1`. **لا أقفاص أو أغلال Dungeon** | مسرح طريق Mia في الفصل 12 | جيد | 717 + 40 |
| `MarketplaceBlockout` (غير HQ: قاذفات، رشاش، قناصات) + رفوف `SurvivorBase` | أسلحة عرض | **قائمة واحدة** للمستودع ولكشك Jack ولمستودع المجموعة. نسخ static، **لا _HQ أبدا** | قوة Air Guards | جيد | 210 |
| `AnimationsLibrary4` Tavern/Casino | ورق ولعب | 3-4 حراس خارج الخدمة حول طاولة | فرصة تسلل | جيد | 145 |
| `GV_FreeShrubsPack` | شجيرات كبيرة | على طريق الجدار الجنوبي وفتحة الإمداد، تحجب الرؤية | ساتر تسلل | ممتاز | (ضمن C4) |
| `PostApocalypticCity` SUV/Sedan | سيارات | ساحة القلعة (سيارات هرب C12) | قصة | جيد | — |
| `ContainersHouseCH` | بيوت حاويات | تنويع البيوت الـ 39 على الجدار (`make_city.ps1` Citadel) | تنوع | ممتاز | (ضمن A2) |

### C3 Bridges / Riverside

| الحزمة | ماذا | كيف وأين | القيمة | الملاءمة | MB |
|---|---|---|---|---|---:|
| `ModernBridges/Meshes` | 8 جسور + جسر مكسور | استبدال 2 من الجسور الأربعة المتطابقة (يبقى الجسر الشمالي)، و`SM_PostApo_Bridge_001` لعبور الخطاف (`make_hook_bridge.py`) | معالم، الجسر يُقرأ مكسورا | ممتاز | 54 |
| `PostApocalypticCity/Meshes/Buildings` | 5 أنواع مبان | ~25% من القطع في D2 وC3 فقط (`make_city.ps1`). خامات 2048 (1024 للبعيد) | كسر تكرار المدينة | جيد | 4847 |
| `Rain_Forest/Sound` + `EasyFog` | ماء جار، ضباب نهر | كل 150 م على النهر (غلاف BP_AmbientLoop صغير) | النهر صامت اليوم | جيد | 90 |

### C4 The Farm (Harvesters) + الطريق غرب Haven

قرار الناقد: **نظام أسوار واحد** و**مطعم واحد** و**قطار واحد**.

| الحزمة | ماذا | كيف وأين | القيمة | الملاءمة | MB |
|---|---|---|---|---|---:|
| `Adventure_Pack/Demo/Mesh/FenceMesh` + `JustBStudios` electric_pole/solar + warning_light | السياج الكهربائي | ألواح شبك على أعمدة JustB، ضوء تحذير على الأبراج الأربعة، ألواح شمسية للمولد (`make_ch8_farm.ps1`) | لغز التسلل يُقرأ من بعيد | جيد | 420 |
| `Brushify/Meshes/Props` (أسوار خشب وحجر) | أسوار الحقول | حدود الحقول في C4 وD4 | ساتر وشكل الحقول | جيد | 190 |
| `GV_FreeShrubsPack` | شجيرات | 40-80 على خطوط التسلل نحو السياج والمولد | ساتر (تحجب Visibility) | ممتاز | 1188 |
| `PostABundle/Models/Buildings/Diner` (+ jukebox وكراسي من ModernCity إن أراد المالك) | مطعم على الطريق | **جديد** مطعم واحد على الطريق (`make_diner.ps1` → `places_diner.txt`)، بموقع يختاره `pick_roadside_spots.py`، 2-3 مولدات زومبي، اسم أمريكي | معلم على طريق ليلي، غنائم مطبخ، لقطة Steam | جيد | 45 |
| `SurvivorBase` (قطار، عربات، سكة، حاويات) | قطار حبوب خارج عن سكته | **جديد** عند صوامع Farm Post (2061,3723) في `make_south_places.ps1` | معلم كبير، ساتر قابل للتسلق | جيد | 800 |
| `ResidentialHouses/Blueprints/Houses` | بيوت بأثاث داخلي | 4-6 بيوت لعمال المزرعة ومزرعة Haven | غنائم في الحافة الجنوبية | جيد | 46 |
| `Rain_Forest` (ماء وصخور) **(إعادة استعمال)** | بركة | **جديد** بركة ري قرب Farm Station (بند 5) + بيانات سباحة (`make_water_data.py`) | ماء وصيد لاحقا | يحتاج عمل | ~300 من 1000 |
| `SurvivorBase/Meshes/Goods` + `Fab/Fruits_Sample_Pack` | بضائع | كشك Sally | المحل يُقرأ بنظرة | ممتاز | (ضمن D4) |
| `PN_GrassLibrary` + `PN_MeadowFlowers` | عشب الحقول وزهور برية | LandscapeGrassType **بدل** الأخضر في الكتل المفتوحة فقط (C4/D4/D3/A2). الزهور في الكتل الشغّالة فقط | Pillar 1: الكتلة النظيفة تزهر | جيد/ممتاز | 1266 |
| أشجار ميتة | — | **أُسقطت:** Elm17 كشجرة ميتة. شجرة Lily تستعمل `SM_tree_dead` بالفعل | — | — | 0 |

### D1 City Harbour

قرار الناقد: `make_harbour.ps1` **واحد** بميزانية أقل من ~500 actor بعد الـ instancing. لا قطار هنا (ذهب إلى C4).

| الحزمة | ماذا | كيف وأين | القيمة | الملاءمة | MB |
|---|---|---|---|---|---:|
| `FactoryDistrictBundle/UrbanDistrict/Environment` (OldWorkshop, Garage*) | مستودعات طوب، صف كراجات | **جديد** 4-6 مستودعات خلف الأرصفة + صف كراجات. أحدها شحنة Jack (SQ_JAB1). `make_harbour.ps1` → `places_harbour.txt` | غنائم، مسرح مهمة، الميناء يُقرأ ميناء | ممتاز | 2340 |
| `ModernCityBundle/Warehouse` | داخل المستودع | رفوف ومكتب رئيس العمال في مستودع SQ_JAB1 | قتال داخلي، غنائم | ممتاز | 1038 |
| `Docks/VOL2_Powell/Meshes` | أرصفة محطمة، أعمدة رسو، عوامات، أسوار كثبان، خشب طاف | 3 أرصفة بأطراف مكسورة + ساحل D3/D4 كل 40-60 م (`make_coast.ps1` جديد) | ساحل معلم | ممتاز | 348 |
| `OvergrownFactoryENV` (رافعة برجية، رافعة شوكية) | رافعة | الرافعة كعلامة أفق الميناء | معلم | ممتاز | (ضمن المحطات) |
| `ModernCityBundle/RestaurantScene` | مطعم | **جديد** "Pier 9 Grill" بجانب مكتب البريد | غنائم طعام | جيد | 145 |
| `AssetsvilleTown` (مكتب استقبال، جرس، رف جرائد) + `PostABundle` post_box + **شاحنة البريد** | مكتب البريد | يحل محل BP_Kiosk (Purchase_List #24) | يزيل بديلا مؤقتا مجانا | ممتاز | 19 |
| `FactoryDistrictBundle` ElectricPole/Lamp + `IndustryPropsPack6` | أعمدة ومصابيح ودعائم | الرصيف | ساتر | جيد | ~150 + 29 |
| `FactoryDistrictBundle` أرضيات **(إعادة استعمال)** | رصف | 2-3 مجموعات للرصيف وساحات C1 وساحة B1، خامات 2048 | جودة الأرض المسطحة | يحتاج عمل | ~600 من 3060 |
| `Fishermans_Cabin/Meshes/Boat` | قوارب | **مدمج** مع D3: 10-15 قاربا في `make_boats.py` | الميناء يُقرأ | ممتاز | 22 |
| `Brushify/Meshes/Cliffs/Cliff_Beach_01-02` | جروف بحرية | **جديد** جروف في الزاوية الشمالية الشرقية | حد البحر بالفن | جيد | ~1200 من 2391 |

### D2 Hospital District (Harlow Hospital / Port Mercy)

| الحزمة | ماذا | كيف وأين | القيمة | الملاءمة | MB |
|---|---|---|---|---|---:|
| `SafetyAndServicePack/Characters/{Doctor,Nurse}` | طبيب وممرضات | **جثث فقط** في غرفة العينات وجناح الأطفال (`make_portmercy.ps1` / `make_ch9.ps1`) | مرساة عاطفية (Mia كانت تعمل هنا وسجنتها البوابة؛ مخبؤها 731 يوما كان محطة تنقية D2 الميتة، لا هذه الغرفة) | ممتاز | 205 |
| `F_MegaBundle` Patches + armor_heavy | جنود وشرطة ساقطون | 3-4 جثث عند حاجز الجيش (`make_hospital.ps1`) مع غنائم | قصة | جيد | 60 |
| `CityBuildingsMP/Hospital/Interior_Elements` | دعائم مستشفى | جناح الأطفال: حصان هزاز وأرائك | جو | ممتاز | (ضمن A2) |
| `PostABundle/Vehicles` إسعاف | سيارات إسعاف | حطام عند البوابة الجنوبية | قصة | جيد | (ضمن العالم) |
| `YI_ModularZombies` Crawl **(إعادة استعمال)** | زومبي زاحف | ممرات Port Mercy، بعد إعادة الاستهداف على الهيكل | رعب مفاجئ | يحتاج عمل | 552 |
| `PostApocalypticCity/Meshes/Buildings` | مبان | شوارع حول المستشفى | تنوع | جيد | (ضمن C3) |

### D3 River-Mouth Village (Hector) + الساحل

| الحزمة | ماذا | كيف وأين | القيمة | الملاءمة | MB |
|---|---|---|---|---|---:|
| `Fishermans_Cabin/Meshes` (قوارب، غسيل، معدات صيد) | حياة القرية | 6-8 قوارب على الشاطئ، غسيل بين الأكواخ | قرية مأهولة | ممتاز | 250 |
| `ContainersHouseCH` | أكواخ خشبية | 4-6 أكواخ صيادين | حياة | ممتاز | (ضمن A2) |
| `ModernCityBundle/MotorcycleClub` **(إعادة استعمال)** | بار وأرائك وجدار عرض | المستودع الأحمر (`SM_shed_01`) صغير: **داخل منفصل بباب E** أو البار والأرائك فقط | مكان SQ_ERIC3 | جيد | 654 |
| `SafetyAndServicePack/Characters/Bartender` + Tavern anims | ساقٍ | يخدم الجباة، ويبقى قرويا بعد `gone_hamed` | حياة العصابة | جيد | (ضمن 380) |
| `Survival_Bundle/Textures` (ألوان) | ألوان لكل عصابة | سترات حمراء منفوخة للجباة، سترات صيد للحصادين، جاكيتات بياقة فرو للذئاب (`ApplyLook`) | تعرف مالك الكتلة من الملابس | ممتاز | ~200 من 1669 |
| `MC_GreetTalk` + `Conversations` | حوار وجدال | جابٍ وقروي يتجادلان عند نقطة الإتاوة | ابتزاز بلا كلام | ممتاز | 349 |
| `Brushify/Meshes/Ground/Beach` | صخور، حصى، خشب طاف | أنواع NT جديدة للشاطئ (`make_nature.ps1`) | جمع حجر وخشب | ممتاز | 908 |
| `Brushify/Cliff_Beach` + `LensFlareVFX` | لسان بحري | **جديد** لسان (3450-3600, 2900-2950) يحمل منارة مستقبلية (بند 10، شبكة المنارة غير موجودة: Tripo أو شراء) | معلم | جيد | (ضمن D1) |
| `AssetsvilleTown` gunshopcounter/board + أسلحة عرض | محل Jack | `make_shops.ps1` | محل سلاح مقروء | ممتاز | (ضمن D1) |
| `JustBStudios` (ألواح شمسية، صحن، مقطورة) | محطة Relay | `make_west_places.ps1` | مصدر طاقة معقول | جيد | (ضمن C4) |

### D4 Haven (يبنيه اللاعب من الصفر)

**قاعدة إلزامية:** كل إضافة في Haven تحمل `StoryShow:<flag>`، وما يجب أن يختفي يحمل `StoryHide:<flag>` (وسم جديد في `USurvivalStoryStages`). وكل شيء يُدمج بـ instance pass لأن Haven فيها ~4000 actor.

| الحزمة | ماذا | كيف وأين | العلم | الملاءمة | MB |
|---|---|---|---|---|---:|
| `SurvivorBase/Meshes/Goods` + `Mega_Survival_Tools` (مجموعات الحرف) + `SurvivorBase/Weaponry` | بضائع وأدوات كل تاجر | البقال والنجار والحداد والخياط والخردة والسلاح (`make_haven_market.ps1`) و`make_shops.ps1` | `stall_<shop>` | ممتاز | 68 + 40 + 11 |
| `Downtown_West` Prop_Hotdog_Cart فقط | عربة نقانق | ساحة Haven. بقية دعائم السوق **لا** | `haven_square` | جيد | ~50 |
| `Mega_Survival_Tools` (خلاطة، طوب) + `SurvivorBase/Wood` | كومة "موقع قيد البناء" | 6-10 قطع بجانب كل موقع بناء، تختفي عند البناء | `StoryHide:<flag>` | ممتاز | 20 |
| `SurvivorBase/Meshes/Generic` (أسرّة، ورشة، لوحة خرائط) | ديكور بيت المجموعة | `make_hq_decor.ps1`، ثم lootify | `gh_rooms` | ممتاز | 35 |
| `SafetyAndServicePack/Characters/{Chef, Waitress}` + `MC_Seated_Pack` | طاه، مساعدة بقال، عشاء | غرفة الطعام وكشك البقال | `gh_rooms`, `stall_grocer` | جيد/ممتاز | (ضمن 380) + 147 |
| مساعدة المستوصف | — | **لا ممرضة ثانية**: Nora أو مساعد فقط | `haven_square` | — | — |
| `HackerAnimations` + `PhoneTalkAnims` **(إعادة استعمال)** | عامل راديو | غرفة الراديو، بعد فحص وضع اليد مع سماعة الراديو | `gh_rooms` | يحتاج عمل | 71 |
| `MC_FixBuild_Pack` | طرق وحفر | 2-3 قرويين يبنون عند ظهور كل مرحلة، ليوم لعب واحد | `haven_wall/farm/school` | ممتاز | 77 |
| `ModernCityBundle/Classroom` + `Downtown_West` ألعاب الملعب + `LookoutTower` كتب | مدرسة Haven | صف Walter وساحة اللعب | `haven_school` | ممتاز | (ضمن B1) |
| `SurvivorBase/Meshes/Cars` | فان وبيك أب | الفان يسد الفجوة الغربية ثم يختفي، والبيك أب عند البيوت البلاستيكية | `StoryHide:haven_gate`, `haven_farm` | جيد | 110 |
| جرافة ConstructionSite (static) | جرافة | بجانب جدار الحاويات (موقع واحد فقط) | `haven_wall` | جيد | 43 |
| `Fantasy_Props` Planter_Urn + Round_Vase فقط **(إعادة استعمال)** | أصيصان | حول البيوت البلاستيكية، خامات 1024. جرار Nora من SurvivorBase/Mega | `haven_farm` | يحتاج عمل | ~60 |
| `Rain_Forest` (زهور، لبلاب) + `UltraDynamicSky` (قطرات السقف، برك) + `Adventure_Pack` حبال غسيل + `SurvivorBase` شواية/حدائق | حياة البيت | أحواض زهور، لبلاب على الجدار، قطرات مطر، غسيل | `haven_square`, `haven_wall` | جيد | ~100 |
| `BUNDLE_Romantic_Animations` | زوجان عند النار ليلا | عناق وميل فقط | `haven_square` | جيد | (ضمن A4) |
| `Rain_Forest` Elm16/17 | شجرة عملاقة | ظل في ساحة Haven وساحات المحطات الشغّالة | `haven_square` | جيد | 150 |
| `Fishermans_Cabin` قوارب | قاربان عند المرسى | `haven_stages.txt` | `haven_farm` | ممتاز | — |
| `F_MegaBundle` modules **(إعادة استعمال)** | خوذ وسترات وكمامات | **عناصر للشخصيات غير اللاعبة والغنائم فقط**، أو تُعدَّل في Blender على جسم Mia (MetaHuman). الكمامة الطبية قناع غاز ثان | — | جيد | ~400 من 2600 |

---

## 3. أفضل 10 خطوات (أعلى قيمة مقابل الجهد)

| # | الخطوة | الأداة / النظام |
|---|---|---|
| 1 | طبخ `N_FlameBlast` و`/Game/Audio/Sounds/{Explosions,Grenade,Foley_Misc}`: يصلح مهمات القتال الحالية في exe (**بعد انتهاء الطبخ الجاري**) | `Config/DefaultGame.ini` DirectoriesToAlwaysCook |
| 2 | ألوان زومبي حسب الكتلة من `YI_ModularZombies` (C1 عمال، D1 قبعات، B3 بولو، B1 محترق) | `SurvivalZombie.cpp` BuildLook (جدول) |
| 3 | أشجار مثلجة في A1 وأشجار جافة وميتة + أوراق في A3: استبدال MIs، صفر نسخ إضافية | `Tools/WorldGen/make_nature.ps1` + rebake |
| 4 | حلقة أفق من `Brushify/DistanceMeshes` (قمم غرب وشمال، تلال جنوب)، 12-18 actor بـ Nanite | `make_horizon.ps1` جديد → `places_horizon.txt` |
| 5 | دعائم الشوارع والأفنية من `PostABundle` (B3 صناديق بريد وشوايات، أسلاك وركام ولافتات المدينة) | `make_furniture.ps1` (yards) + `make_city.ps1` + `make_roadsigns.ps1` |
| 6 | تزيين المحلات والأكشاك من أطالس رخيصة مطبوخة: SurvivorBase وMega_Survival_Tools وAssetsvilleTown (Jack، مكتب البريد) ومحل محطة ERIC1 | `make_haven_market.ps1`, `make_shops.ps1`, `make_eric1.ps1` |
| 7 | أرصفة Docks المحطمة وأعمدة الرسو وأسوار الكثبان + قوارب Fishermans_Cabin لـ D1/D3/الساحل | `make_harbour.ps1` + `make_coast.ps1` جديدان + `make_boats.py` |
| 8 | حركات في مجموعات NPC الحالية: MedievalCraft (Carl وJoseph)، MC_FixBuild (بناة Haven)، MC_Seated، MC_GreetTalk/Conversations (ابتزاز D3) | `SurvivalShopkeeper.cpp`, `SurvivalStoryNPC.cpp` |
| 9 | ديكور بيت المجموعة (SurvivorBase) + أكواخ LookoutTower (البرج، الحارس، المطل) | `make_hq_decor.ps1`, `make_a4_tower.ps1`, `make_south_places.ps1`, `make_west_places.ps1` |
| 10 | آلات المحطات الـ 16: OvergrownFactory + PostABundle + بنك فيوز SurvivorBase، بـ ISM | `Tools/Plant/make_plants.py`, `make_outside_props.py` |

**تالية:** `ModernBridges` (جسر الخطاف المكسور وتنوع الجسور)، أرقام `Ruined_Modern` غير المستعملة، Sawmill في B4 من جذوع Brushify، آثار دم RealisticBlood في D2 وPort Mercy.

---

## 4. ما لا يصلح لأي مكان (نفايات حقيقية)

هذه القائمة **تحل محل فكرة "الأرشفة"** لهذه البنود في `Content_Audit.md`: يمكن حذفها أو أرشفتها. أما ما له مكان في القسم 2 **فلا يُؤرشف**.

| الفئة | أمثلة | GB تقريبا |
|---|---|---:|
| خرائط عرض وBuiltData | `LensFlareVFX/Levels` (2.4)، `Brushify/Maps` (3.2، احفظ الأصول غير الخرائط بجانبها)، `ModernCityBundle/*/{Maps,Levels,Cinematics,HDRI}` (2.1، **انسخ أي تخطيط أولا**)، `FactoryDistrictBundle/*/Demo + WarehouseMap` (1.3)، `Downtown_West/Maps`، `Fantastic_Dungeon_Pack/maps`، `AssetsvilleTown/Maps`، `PostApocalypticCity/{Levels,Cinematic}`، خرائط EasyRain/Snow/Fog/Atmos/PN/GV/SD_Art/JustB/PostABundle/OvergrownFactory/LookoutTower/SurvivorBase/Rain_Forest/UDS | ~14 |
| تضاريس وبيئات خارج الطابع | `Brushify` Desert/Volcano/Mars/Moon/Alien/Underworld/Fantasy (DistanceMeshes 10.7، Cliffs 1.6، Ground 0.9، FloatingIslands/Arctic 1.0)، `StylizedBridge` (1.1)، الموز | ~15.5 |
| أدوات محرر بلا استعمال وقت التشغيل | `Brushify/SmartBrush` (2.4)، AlphaBrushes خارج البيئة (0.6)، Sky وProcedural والإعدادات المسبقة لأحجام أخرى | ~3.2 |
| ديني أو قوطي أو خيالي (يكسر القواعد) | `Necropolis` (كنائس، أبراج، قبور بصلبان، أغوال + الخامات القوطية + **الجدران والفوانيس** + **الشواهد** + **الموسيقى**: cathedral/holy crypt)، `Fantastic_Dungeon_Pack` (مذبح، قبر، عرش، ذهب، سيوف، أقفاص، معمار)، `AssetsvilleTown` أثاث الكنيسة، `Fantasy_Props` (سحري، أغوال، quatrefoil، والجرار الإغريقية)، `Mixed_Magic_VFX_Pack`، بقية `MegaMagicVFXBundle`، `SlashTrail_SoftTofu`، `StylizedBloodPack`، بقية `RPGEnvironmentVFX`، `FunnyAnimations` | ~6 |
| تحت الأرض (قرار `decision-no-underground`) | `UndergroundTunnel` البنية (أنفاق، تقاطعات، مصاعد)، `MCE01 BP_MMetroEntrance`، `SubwayEnvironment/Levels` | ~2.1 |
| نسخ مكررة | دمى العرض (Mannequins) في ~15 حزمة (4.9)، `Casual_Wear_Bundle` presets (4.2، **افحص المراجع قبل أجسام Body**)، `MarketplaceBlockout/*_HQ` (1.9)، `Shirt_254/Demo` (1.4)، نسخ UE4 للشخصيات (0.4)، `F_MegaBundle` weapons/body/Demo (0.7)، أعشاب وتضاريس FactoryDistrict/Downtown_West المكررة (2.0)، `PostABundle/Vehicles` المكررة (**ما عدا الإسعاف وشاحنة البريد**)، `Weapons` (Lyra معطوبة)، موسيقى Lyra، أرض AbandonedCars | ~17 |
| بقايا عرض صغيرة | Adventure_Pack (غرفة العرض 1.8، أجسام الشخصيات 0.7، الشبكة الخضراء، الإكسسوارات)، `AssetsvilleTown` الشخصيات، `SD_Art` HDRI/Underwater، `PostABundle` Demo/MAAS والبندقية الهوائية، `Beach_Boulder` 8K الخام، `JustBStudios` صبار وجبال، HDRI | ~6 |
| ملفات خام Brushify (خارج المحرك) | `.spp/.blend/.zip/.psd/.fbx` | **11.5** |

**لا تُحذف رغم أنها "لا تُوضع":** `Fab/MetaHuman` و`Fab/Motifect` (مصادر محرر لـ Eric وMia)، `Characters/Shared/Mannequin` (الكود يحتاج الـ PhysicsAsset، خطأ 4 في التدقيق)، خرائط Demonstration لـ CityBuildingsMP وResidentialHouses وTreatmentStation وLab (مصادر تخطيط).
**تأجيل:** `Docks/VOL2_Powell/Textures` (4.5 GB): تبقى 1-2 طبقة رمل (خامات 2048) إلى أن يتقرر تعديل طبقات M_Landscape لشاطئ D3، وتُؤرشف البقية.

---

## 5. ملاحظات الأداء والقواعد

### مرجع الأداء (نسخة مجمّعة، RTX 3090، 1080p)
High: Haven 71 fps، Farm 72، Forest 63. Epic: Downtown 82، Forest 46. الهدف 60 fps على RTX 3060 في High. الغابة محدودة بالـ GPU (VSM). في المدينة ~16 ألف actor و4.5 ألف decal تسبب تقطع التحميل. وفي Haven ~4000 actor وتحميلها بطيء. مجمع الخامات على بطاقة 12 GB في High نحو 3.7 GB.

### قواعد لكل حزمة قبل أي طبخ
- **تخفيض الخامات إلى 2048 أو أقل + LODGroup** لكل مجموعة 4K/8K:
  - 8K إلزامي: DeepWaterStation (7.3 GB)، وCliff_Beach (01-02 فقط)، وDistanceMeshes (~600 MB لكل جبل).
  - 4K: SD_Art، وPostApocalypticCity (1024 للبعيد)، وDowntown_West (النافورة 1024)، وFactoryDistrict، وYI (لونان لكل نوع)، وF_MegaBundle (10-12 شخصية فقط)، وModernCityBundle، وPN_GrassLibrary (1024)، وFantasy pots (1024)، وAdventure_Pack (1024)، وLensFlare (512).
- **Nanite** للمباني والجروف والجبال والجسور.
- **ISM/HLOD عبر تمريرات bake "instance"** (City وFurniture وPlant وStory/HQ) لكل التزيين. لا actors منفردة بالمئات.
- **الغابة (A3/A4/B4):** لا عشب أو شجيرات أو لبلاب جديدة. تغييرات الأشجار في A1 وA3 **استبدال فقط**. الضباب أقل من 10 بطاقات في المكان. شجيرات GV على خطوط التسلل فقط.
- **المدينة:** اللبلاب والأسلاك والركام والديكالات وDowntown_West عبر ISM. أقل من 30 decal في مجال الرؤية.
- **Haven:** كل شيء مدمج ومرتبط بعلم.
- **العشب الجديد (PN):** يحل محل الأخضر ولا يُضاف إليه. تعديل M_Landscape (عشب جاف، رمل الشاطئ) **عالي الخطر**: بعد الطبخ فقط، ومع نسخة احتياطية.
- **خطوط الكهرباء:** أسلاك static mesh.
- **الميناء:** أقل من ~500 actor بعد الـ instancing.

### ما أُسقط ولماذا (تصحيحات الناقد)
| ما أُسقط | السبب |
|---|---|
| شواهد Necropolis للنصب والمعسكر | المجلد نفسه فيه قبور بصلبان، والشواهد القوطية غالبا محفورة بصلبان. البديل ألواح خشبية من Blender |
| موسيقى Necropolis | أسماء الملفات dark_cathedral وholy_crypt: كنسية |
| جدران وأسوار وفوانيس Necropolis | قوطية (رؤوس رماح وصلبان). البديل أسوار Brushify الريفية |
| مدخل منجم أو سقالة حول وجه صخري في MineCamp | يوحي بمكان تحت الأرض |
| USCapitol "City Hall" | نسخة من مبنى الكابيتول تجعل المدينة تبدو واشنطن، والتصغير يكسر مقياس الأبواب والدرج. قد تُستعمل الأعمدة والدرج لواجهة محكمة على قطعة موجودة |
| أقفاص وأغلال Dungeon في السجن | خيال قروسطي. البديل زنازين شبك |
| الجرار الإغريقية من Fantasy_Props | لا تناسب أمريكا الريفية |
| ModernCity Diner + PostABundle Diner معا | مطعم واحد فقط (PostABundle) |
| القطار في D1 وفي C4 معا | C4 فقط |
| LeartesStudiosOffice لمكتب Hawke | حزمة واحدة للغرفة (PostABundle) |
| ناطحة جديدة لباب مصعد Hawke | المكتب ثابت فوق Skyscraper_03 والمشهد صُوّر هناك |
| Elm17 كشجرة Lily الميتة | موجودة بـ `SM_tree_dead` |
| ممرضة حية في Haven وطبيب حي في A2 | Mia هي الممرضة والمعالجة، وC11_J لحظتها |
| F_MegaBundle كملابس لـ Mia | جسمها MetaHuman والقطع للهيكل Vivan |
| جبال LookoutTower للأفق | Brushify يكفي |
| FactoryDistrict أنابيب وفيوز في المحطات | حزم كثيرة لمكان واحد |
| Downtown_West طاولات وأقمشة السوق | ثقيلة (430 MB). عربة النقانق فقط |
| AssetsvilleTown سيارات | أسلوب منخفض التفاصيل. تُفحص بجانب الحطام الواقعي، والإسعاف وشاحنة البريد أفضل |

**أسماء مصححة:** Carl (لا Karl)، Zoe (لا Zoey)، Hawke (لا Hawk).
**فحص قبل الوضع:** كل خامات الجرافيتي واللافتات والأعلام والإعلانات (PostABundle وDowntown_West وSurvivorBase wallflag وBrushify MI_SignText وFactoryDistrict Ad): نص إنجليزي فقط، بلا رموز دينية.
**يحتاج عمل (مُعلَّم):** حركات Romantic (العناق فقط)، وأقواس SplineEffect2 (لون واقعي أزرق-أبيض)، وHackerAnims كراديو، وRP_Vol_01 (غير معروف، يُفتح بعد الطبخ).

### قرارات يجب أن يتخذها المالك
1. **موسيقى Survival_Horror_II وWasteland:** تُستعمل (Horror II داخل Horizon، Wasteland لراديو السيارة) أم تُزال من الطبخ (توفير 1.1 GB)؟
2. **DeepWaterStation (7.3 GB):** إعادة استعمال جزئية لداخل Horizon أم إسقاط كامل؟
3. **B1:** موافقة على Downtown_West "Main Street" كهوية رئيسية (3 GB قبل التخفيض)؟
4. **SD_Art:** الممرات والسلالم فقط في المحطات، أم إسقاط كامل (3.8 GB)؟
5. **مبان جديدة كبيرة:** البنك (B2) والبولينغ (B3) والمطعم (C4)؟ كل واحد ~250 actor إضافيا في المدينة.
6. **وسم `StoryHide:<flag>` جديد** في `USurvivalStoryStages` (لأكوام البناء والفان في Haven).
7. **تعديل M_Landscape** (عشب جاف ورمل الشاطئ من Docks): الآن بعد الطبخ أم لاحقا؟ وهل تبقى طبقتا رمل Docks حتى ذلك الحين؟
8. **أماكن تحتاج شراء أو Tripo** (لا حزمة لها): منارة D1/D3، وحافلة المدرسة (#29)، وبيوت حجرية حقيقية في A2 (#15)، وغرفة Heart في C1، والمصعد، وداخل Blue House (#14).

---

## 6. الصلة بتدقيق المحتوى وترتيب المجلدات

- التدقيق الكامل: [`Docs/Content_Audit.md`](Content_Audit.md) والبيانات في `Saved/ContentAudit/classification.json`.
- **الترتيب أولا:** إعادة تنظيم المجلدات على طريقة Epic (القسم المقابل في `Content_Audit.md`) **يجب أن تتم قبل الوضع**. السبب أن أدوات العالم (`make_*.ps1` و`make_*.py` وملفات `places_*.txt` وسطور الطبخ) تكتب مسارات الحزم نصا. لو وُضع المحتوى أولا ثم نُقلت المجلدات، ستنكسر المسارات في كل سكربت. الترتيب المقترح:
  1. ينتهي الطبخ الجاري.
  2. يُنفَّذ الترتيب (Fix Up Redirectors).
  3. يُحدَّث `classification.json` ويُعلَّم فيه ما له مكان هنا بأنه "مستخدم مخطط له" حتى لا يُؤرشف.
  4. تُخفَّض الخامات للحزم المختارة.
  5. تُكتب أو تُوسَّع السكربتات بالمسارات الجديدة.
  6. bake، ثم قياس FPS في النسخة المجمّعة لكل كتلة.
