# تدقيق محتوى المشروع وخطة الترتيب على طريقة Epic Games

**التاريخ:** 2026-12-19 · **الفرع:** engine/5.9 (المحتوى نفسه كما في 5.8)
**المصدر:** قائمة كل ما طُبخ في النسخة المجمّعة 1216 (2026-12-16) `ReferencedSet.txt` + فحص الكود والأدوات والوثائق + مراجعة ثانية (تحقق معاكس) لكل اقتراح حذف أو أرشفة.
**البيانات الكاملة:** `Saved/ContentAudit/classification.json` (لكل مجلد: ما هو، دوره، الحجم، الوجهة الجديدة، قائمة المرشحين للحذف/الأرشفة مع حالة التحقق).

> **قديم (ملاحظة 26 ديسمبر 2026):** هذا تدقيق قبل التنفيذ. نُفِّذ ترتيب المجلدات في 19–20 ديسمبر، فبعض المسارات هنا لم تعد موجودة. وأصبحت اللعبة فردية بشخصية إريك (`Story/01_Canon.md`): ما ذُكر هنا لشاشة اختيار الشخصية أو اللعب الجماعي لم يعد مطلوبا.
>
> هذا التقرير للقراءة والقرار فقط. لم يُنقل ولم يُحذف أي ملف. الأحجام بالـ GB = MB ÷ 1024.

---

## 1. الملخص

| البند | الحجم |
|---|---:|
| مجموع الحزم (`.uasset/.umap`) في Content | **307.7 GB** |
| منها مستخدم (طُبخ في النسخة 1216) | **108.1 GB** (35%) |
| منها غير مستخدم (لم يُطبخ) | **199.6 GB** (65%) |
| ملفات خام غير تابعة للمحرك داخل Content (`.spp/.blend/.blend1/.zip/.psd/.fbx/.png`) | **11.6 GB** (كلها تقريبا داخل Brushify) |
| **حذف مؤكد** (تم التحقق، لم يُدحض) | **6.2 GB** |
| **أرشفة مؤكدة** (نقل إلى القرص الخارجي، تم التحقق) | **~79.5 GB** حزم + **6.6 GB** ملفات خام |
| أرشفة مقترحة لم يُتحقق منها بعد (تحتاج فحص Reference Viewer) | **~46.5 GB** |
| مراجعة (قرار المالك) | **~33.9 GB** |

**النتيجة:** يمكن إخراج نحو **92 GB** من المشروع الآن بأمان (حذف + أرشفة مؤكدة + ملفات خام)، ونحو **46 GB** أخرى بعد فحص سريع في المحرر، و**34 GB** تنتظر قرارك. هذا دون أن يتأثر أي شيء في اللعبة.

### أكبر المكاسب (حجم المشروع)

| # | ماذا | GB | الحالة |
|---|---|---:|---|
| 1 | `F_MegaBundle` كلها ما عدا قناع الغاز والسكين والهيكل والمادة الأم (21 حزمة) | 22.8 | أرشفة - تحتاج فحص |
| 2 | `Brushify/DistanceMeshes` (جبال بعيدة، 0 مستخدم) | 17.7 | أرشفة مؤكدة |
| 3 | ملفات Brushify الخام (`.spp/.blend/.blend1/.zip/.psd/.fbx`) | 11.5 | أرشفة مؤكدة (6.6 GB تحقق مباشر، الباقي داخل مجلدات تُؤرشف) |
| 4 | 10 حزم فرعية لم تُلمس في `ModernCityBundle` (بنك، صف دراسي، الكابيتول، مكتب، بولينغ، ناطحات، مطعم...) | 9.3 | أرشفة مؤكدة |
| 5 | `Downtown_West` خامات ومبان ودعائم غير مستخدمة | 9.7 | أرشفة مؤكدة |
| 6 | `YI_ModularZombies` ألوان جلود إضافية غير مستخدمة | 6.9 | أرشفة - تحتاج فحص |
| 7 | `PostApocalypticCity/Meshes/Buildings` + خاماتها | 4.7 | أرشفة مؤكدة |
| 8 | `Brushify` صخور Cliffs + فرش النحت SmartBrush/AlphaBrushes + كواكب فضائية | 8.8 | أرشفة مؤكدة |
| 9 | `SD_Art` كاملة (0 استعمال) | 3.8 | أرشفة مؤكدة |
| 10 | خرائط عرض `LensFlareVFX` (2.4) + عرض `Voyager` (1.1) | 3.5 | **حذف مؤكد** |

### أكبر المكاسب في حجم النسخة المجمّعة (exe)
- `Ultimate_Game_Sound_Effects_Bundle` كله يُطبخ دائما (3.8 GB) والكود يستعمل بضع مئات من 8,227 صوتا: **~3.4 GB** بعد تدقيق أسماء الأصوات وتضييق سطر الطبخ.
- حزمتا الموسيقى `Survival_Horror_II_GameMusicPack` (619 MB) و`RPGMusicPackTheWastelandUE5` (476 MB) لا تُشغَّلان لكنهما في DirectoriesToAlwaysCook: **~1.1 GB** بحذف السطرين فقط (الملفات تبقى في المشروع كاحتياط مرخص).

### أخطاء حقيقية وُجدت أثناء التدقيق (موجودة الآن في النسخة 1216)
1. **انفجار البراميل/المولوتوف غير ظاهر في exe:** `SurvivalCombat.cpp` يحمّل `MegaMagicVFXBundle/.../N_FlameBlast` بالمسار لكنه غير مطبوخ.
2. **أصوات القنبلة والانفجار وخطوة Lyra صامتة في exe:** `/Game/Audio/Sounds/{Grenade,Explosions,Foley_Misc}` تُحمَّل بالمسار وغير مطبوخة.
3. **صوت Beep وشرارات Sparks مفقودة:** `3DPlatformerGameBundle/Audio/Cues/Beep_Cue` و`NiagaraSystems/Sparks_FXS` غير مطبوخة (`SurvivalStoryProp.cpp`, `SurvivalThrownStone.cpp`).
4. **سقوط الدمية (ragdoll) الاحتياطي لا يعمل في exe:** `SurvivalHitFlinch.cpp` يحمّل `Characters/Heroes/Mannequin/Rig/PA_Mannequin` و`YI_ModularZombies/Demo/Characters/Mannequin_UE4/.../SK_Mannequin_PhysicsAsset` وكلاهما غير مطبوخ.
5. **أصوات SFX_Essentials بمسار خاطئ:** الكود يطلب `/Game/SFX_Essentials_FREE_SAMPLE/<name>_Cue` في الجذر، والملفات في مجلدات فرعية.
6. **مراجع قديمة:** `/Game/Assets/8` (كلمة المطور `bodymesh=` و`npc_pack_skeletons.py`)، سطر `SM_Pillow_01` في `make_quarter_station_items.txt`، الملف المصفّر `MI_acctable1.uasset` في ModernCityBundle، وأوراق `Downtown_West/Assets/foliage` بخامة ريح مفقودة.
7. **بيانات World Partition يتيمة (~530 MB):** مجلدات في `__ExternalActors__` لم تعد خرائطها موجودة: `NewMap` (192 MB)، `Render_Scene` (143)، `BoxingAttacks/Overview` (143)، `Untitled` (49) وأخرى صغيرة (`StrretPack`, `SurvivalGirl`, `SurvivalMan`, `MF_Military_MegaBundle`, `ContainersHouse`, `FirstPerson`, `ThirdPerson`). وُضعت في قائمة المراجعة.

---

## 2. جدول كل المجلدات العليا

مرتبة حسب الحجم. "المستخدم" = طُبخ في النسخة 1216. التوصية تخص الجزء غير المستخدم فقط؛ الجزء المستخدم يبقى دائما.

| المجلد | ما هو | المستخدم GB | غير المستخدم GB | دوره في اللعبة | التوصية للجزء غير المستخدم | خطر النقل |
|---|---|---:|---:|---|---|---|
| Brushify | حزمة أرض ضخمة: مادة الأرض، الطبقات، العشب، صخور وجبال بعيدة، فرش نحت، 55 خريطة عرض | 3.93 | 38.10 | أساس أرض Map_World والطرق والنار والماء | أرشفة | عال |
| Survival_Bundle | 100 شخصية NPC جاهزة (Quantum) مع قطع وخامات | 26.31 | 1.63 | الحراس والعصابات والتجار - أكبر استعمال حقيقي | أرشفة | عال |
| F_MegaBundle | عدة نسائية معيارية ضخمة (دروع، حقائب، خوذ) | 0.10 | 22.83 | شبه غير مستخدمة: قناع غاز وسكين وهيكل فقط | أرشفة | منخفض |
| Casual_Wear_Bundle | ملابس معيارية وأجسام وشخصيات جاهزة | 13.01 | 6.47 | ملابس الخزانة وقطع ملابس الأبطال | أرشفة | متوسط |
| FactoryDistrictBundle | 3 عدد: مصنع مهجور، حي صناعي، موقع بناء | 2.33 | 14.57 | مصنع الفصل 13 والمنطقة الصناعية، خطوات القدم، النار والدخان | مراجعة | عال |
| ModernCityBundle | 14 حزمة مدينة حديثة (مترو، مبان، مستودع، غرفة) | 1.37 | 13.43 | مباني المختبر والمستشفى ودعائم المترو | أرشفة | عال |
| Downtown_West | عدة وسط مدينة: مبان، أرصفة، دعائم، شقوق | 1.33 | 9.67 | حواف الأرصفة وشقوق الطرق وسياج | أرشفة | عال |
| YI_ModularZombies | زومبي معياري مع حركات MocapOnline | 2.51 | 7.59 | أجسام وحركات الزومبي الرئيسية | أرشفة | عال |
| ResidentialHouses | عدة بيوت أمريكية مع أثاث ودعائم | 4.71 | 5.18 | كل بيوت العالم وتأثيثها | إبقاء | عال |
| DeepWaterStation | قاعدة خيال علمي تحت الماء (خامات 8K) | 0.54 | 7.24 | بوابة وشاشة فقط | مراجعة | منخفض |
| PostApocalypticCity | عدة مدينة ما بعد الكارثة: مبان، طرق، سيارات محطمة | 1.98 | 5.28 | زحام السيارات المحطمة والطرق وسياج المختبر | أرشفة | عال |
| PostABundle | حزمة ما بعد الكارثة: خيام، صخور، أثاث، مركبات | 2.01 | 4.51 | ركام الطرق والخيام والإسعاف والأثاث | أرشفة | عال |
| ZombieMegaBundle | زومبي معياري UE5 | 6.00 | 0.45 | مصدر أجسام الزومبي الثاني | أرشفة | عال |
| Adventure_Pack | بقايا حزمة مغامرة: خيام وبراميل وألواح | 1.10 | 5.07 | تزيين المخيمات والأسواق وألواح الصناديق | أرشفة | عال |
| Docks | حزمة ميناء: أرصفة، قوارب، عوامات | 0.55 | 4.73 | الميناء والساحل الغربي وقارب قابل للركوب | أرشفة | متوسط |
| CityBuildingsMP | مستشفى ومول معياريان مع الداخل | 3.46 | 1.80 | مقر المجموعة والمولات وPort Mercy | إبقاء | عال |
| Survival | محتوى اللعبة نفسها: خرائط، شخصيات، أدوات، صوت، واجهة | 5.21 | 0.00 | قلب اللعبة | مراجعة | عال |
| UndergroundTunnel | عدة أنفاق ومترو | 0.39 | 4.75 | المترو حُذف؛ يبقى سلم معدني ومواد | أرشفة | متوسط |
| SurvivorBase | عدة قاعدة ناجين: حاويات، بوابات، بيوت زراعية | 0.83 | 3.50 | أسوار وبوابات وبيوت Haven الزراعية | مراجعة | متوسط |
| SD_Art | بنية تحتية صناعية: أنابيب وخزانات | 0.00 | 3.82 | غير مستخدمة إطلاقا | أرشفة | منخفض |
| Ultimate_Game_Sound_Effects_Bundle | مكتبة 8,227 صوت | 3.78 | 0.00 | أصوات كثيرة بالمسار؛ المجلد كله يُطبخ دائما | مراجعة | عال |
| VFX_Bundle | مؤثرات: أسلحة، دخان، نار، دم | 2.19 | 1.19 | وميض الطلقات والدم والدخان والنار | أرشفة | عال |
| LookoutTower | برج مراقبة غابة مع دعائم وأشجار صنوبر | 1.02 | 1.75 | الأبراج والفأس والصنوبر | مراجعة | عال |
| LensFlareVFX | توهج العدسة + 3 خرائط عرض ضخمة | 0.00 | 2.73 | غير مستخدمة | حذف | منخفض |
| ForestAnimals | 7 حيوانات مع 2,100 حركة | 1.59 | 1.08 | كل حيوانات اللعبة | إبقاء | عال |
| Vehicles | مركبات صغيرة: دراجات، عربة غولف، كارت | 2.47 | 0.00 | المركبات الصغيرة القابلة للركوب | حذف | متوسط |
| MarketplaceBlockout | حزمة أسلحة حديثة (عادي + HQ) | 0.35 | 2.08 | كل الـ29 سلاحا وأصوات الأسلحة | أرشفة | متوسط |
| Ruined_Modern_Buildings | مبان وناطحات سحاب مدمرة | 1.23 | 1.07 | مباني المدينة المدمرة (مجموعة make_city) | إبقاء | عال |
| Necropolis | بيئة مقبرة مظلمة | 0.33 | 1.80 | هبات الريح، الجرس، اليراعات، الشجرة الميتة | أرشفة | متوسط |
| Fantasy_Props | 22 قطعة زينة خيالية | 0.00 | 2.10 | غير مستخدمة | أرشفة | منخفض |
| __ExternalActors__ / __ExternalObjects__ | بيانات World Partition | 1.87 | 0.00 | تديرها المحركة؛ لا تُنقل يدويا | إبقاء | عال |
| Fishermans_Cabin | كوخ صياد: وحدات، رصيف، قوارب، دعائم | 1.56 | 0.29 | مشهد القائمة الرئيسية ومنصة الاختيار والقارب | إبقاء | متوسط |
| CasualPackV1 | 14 شخصية CC عادية | 1.46 | 0.39 | أطفال وكبار سن وقرويون | حذف | متوسط |
| CasualPackV2 | 14 شخصية CC عادية | 1.41 | 0.43 | أطفال وقرويون ووالتر وهيلي | مراجعة | عال |
| JustBStudios | دعائم ما بعد الكارثة | 0.24 | 1.55 | خزان ماء وحاجز وخزانة كهرباء | أرشفة | منخفض |
| Fab | تنزيلات Fab: مصادر MetaHuman، ملابس، فواكه، حركات | 0.33 | 1.39 | شعر ميا، مصادر ملابس الأبطال، الفواكه | إبقاء | عال |
| Rain_Forest | أشجار وشجيرات غابة | 0.29 | 1.37 | أشجار الفواكه والشجيرات | أرشفة | منخفض |
| Shirt_254 | قميص + عرض كبير | 0.06 | 1.48 | قميص إريك | حذف | منخفض |
| BusinessPack | 12 شخصية CC بملابس رسمية | 0.52 | 1.00 | تجار وشخصيات قصة (5 مستخدمة) | مراجعة | عال |
| OvergrownFactoryENV | مصنع مكسو بالنباتات | 0.16 | 1.32 | جدران محطات التنقية والصالة الرياضية | إبقاء | متوسط |
| TreatmentStation | محطة معالجة مياه/طاقة | 1.28 | 0.13 | المحطة الغربية والمختبر والمنقي | إبقاء | عال |
| GV_FreeShrubsPack | شجيرات مجانية | 0.00 | 1.34 | غير مستخدمة | أرشفة | منخفض |
| AbandonedCars | سيارات قابلة للقيادة | 0.98 | 0.34 | أساس نظام السيارات | حذف | عال |
| SafetyAndServicePack | 10 شخصيات CC بزي مهني | 0.25 | 1.05 | الميكانيكي والعامل فقط | مراجعة | عال |
| Voyager | قالب تصويب من الخلف + عرض كبير | 0.00 | 1.16 | اهتزازات الكاميرا فقط | حذف | منخفض |
| AnimationsLibrary4 | مكتبة حركات NPC (سوق، مدرسة، مستشفى...) | 0.78 | 0.36 | حياة الشخصيات والسينمائيات | إبقاء | عال |
| StylizedBridge | جسر كرتوني | 0.00 | 1.13 | غير مستخدم، أسلوب مخالف | أرشفة | منخفض |
| PN_GrassLibrary | مكتبة عشب | 0.00 | 1.07 | غير مستخدمة | أرشفة | منخفض |
| Assets | ملفاتنا: خط عربي، 96 مقطوعة، العملة، البرج | 1.01 | 0.01 | كلها مستخدمة | إبقاء | عال |
| ContainersHouseCH | بيوت حاويات | 0.59 | 0.35 | ساحات الحاويات في المدينة والميناء | إبقاء | متوسط |
| Fantastic_Dungeon_Pack | عدة زنزانة قروسطية | 0.11 | 0.68 | صندوق التخزين والحاويات والزينة | إبقاء | عال |
| Characters | مانيكان Lyra مع ~600 حركة | 0.21 | 0.57 | العمود الفقري للحركات (62 هيكلا) | إبقاء | عال |
| AssetsvilleTown | عدة بلدة: مبان، داخل، دعائم شارع | 0.16 | 0.50 | تأثيث البيوت والمحلات وإشارات المرور | إبقاء | عال |
| BUNDLE_Romantic_Animations | حركات رومانسية (عناق، قبلة) | 0.00 | 0.65 | مصادر سينمائية في المحرر | إبقاء | متوسط |
| Survival_Horror_II_GameMusicPack | موسيقى رعب مرخصة | 0.60 | 0.00 | لا تُشغَّل؛ احتياط، تُطبخ دائما | إبقاء | منخفض |
| MC_Seated_Pack | حركات جلوس | 0.00 | 0.53 | الهيكل فقط | مراجعة | منخفض |
| UltraDynamicSky | سماء وطقس ديناميكي | 0.34 | 0.19 | السماء و8 حالات طقس | إبقاء | متوسط |
| SampleAnimationPack | حزمة حركات Epic التجريبية | 0.00 | 0.48 | الهيكل فقط | حذف | منخفض |
| 200+_Camp_Animations | حركات مخيم (طبخ، جلوس على جذع، نوم) | 0.10 | 0.37 | حركات شخصيات القصة بالمسار + السينمائيات | إبقاء | عال |
| RPGMusicPackTheWastelandUE5 | موسيقى أرض قاحلة مرخصة | 0.47 | 0.00 | لا تُشغَّل؛ احتياط، تُطبخ دائما | إبقاء | منخفض |
| MC_FixBuild_Pack | حركات أدوات (فأس، معول، مطرقة) | 0.36 | 0.10 | ضربات الجمع | إبقاء | متوسط |
| BoxingAttacks | حركات ملاكمة | 0.04 | 0.41 | لكمات اللاعب ونزال التدريب | أرشفة | متوسط |
| MC_GrabLoot_Pack | حركات نهب وبحث | 0.08 | 0.37 | حركات فتح الحاويات والبحث | حذف | متوسط |
| MotoInteractionAnims | حركات دراجة نارية | 0.01 | 0.42 | ركوب الدراجة | مراجعة | متوسط |
| MC_Core_Motion | حركات MoCap أساسية | 0.23 | 0.13 | مشي ووقوف وانحناء الناجين | إبقاء | عال |
| Lab | داخل مختبر | 0.33 | 0.03 | داخل مختبر C1 | إبقاء | متوسط |
| MetaHumans | إريك (Dwight) وميا (Eva) | 0.28 | 0.06 | الأبطال القابلون للعب | إبقاء | عال |
| 3DPlatformerGameBundle | حزمة منصات: حبل انزلاق وبكرة | 0.15 | 0.17 | الحبل المنزلق وحبل الخطاف | حذف | متوسط |
| SlashTrail_SoftTofu | آثار ضربات كرتونية | 0.00 | 0.30 | غير مستخدمة | أرشفة | منخفض |
| Audio | أصوات Lyra | 0.07 | 0.23 | أصوات الأسلحة والضربات والمكساج | إبقاء | متوسط |
| Weapons | أسلحة Lyra (معطوبة) | 0.00 | 0.28 | غير مستخدمة | حذف | منخفض |
| Zombies-SFX-AdvacedPack | أصوات زومبي | 0.26 | 0.00 | أصوات الزومبي | حذف | متوسط |
| City_Nature_Sounds | أصوات مدينة وطبيعة | 0.27 | 0.00 | الأجواء وصوت الدراجة | إبقاء | متوسط |
| Effects | مؤثرات Epic التجريبية | 0.00 | 0.25 | إشعارات خطوات القدم فقط | مراجعة | منخفض |
| Conversations | حركات حوار | 0.00 | 0.23 | مصدر إعادة استهداف فقط | أرشفة | منخفض |
| EasySnow | نظام ثلج | 0.00 | 0.23 | غير مستخدم الآن؛ مخطط للأماكن الصغيرة | إبقاء | منخفض |
| ModernBridges | جسور حديثة | 0.15 | 0.06 | جسور الأنهار | إبقاء | منخفض |
| Mixed_Magic_VFX_Pack | مؤثرات سحر | 0.00 | 0.21 | غير مستخدمة، ممنوعة بالـArt Bible | حذف | منخفض |
| PN_MeadowFlowers | زهور مرج | 0.00 | 0.21 | غير مستخدمة | أرشفة | منخفض |
| PN_OpenWorldFoliage | أشجار وشجيرات | 0.00 | 0.19 | غير مستخدمة | أرشفة | منخفض |
| IndustryPropsPack6 | دعائم صناعية | 0.15 | 0.03 | تزيين المختبر والمستشفى والميناء | إبقاء | متوسط |
| EasyRain | نظام مطر | 0.00 | 0.18 | غير مستخدم الآن؛ مخطط للأماكن الصغيرة | إبقاء | منخفض |
| MC_Sample | حركات إصابة وزحف | 0.08 | 0.08 | الزحف والسقوط مصابا | حذف | متوسط |
| EasyFog | ضباب حجمي | 0.00 | 0.15 | غير مستخدم | أرشفة | منخفض |
| MC_GreetTalk | حركات تحية وكلام | 0.00 | 0.15 | مرجع بلندر لسينمائية والتر | إبقاء | منخفض |
| MegaMagicVFXBundle | مؤثرات سحر | 0.00 | 0.12 | انفجار FlameBlast مطلوب بالكود لكن غير مطبوخ | أرشفة | منخفض |
| RP_Vol_01 | حزمة مجهولة 12 مجسما | 0.00 | 0.08 | غير مستخدمة | مراجعة | منخفض |
| AnimalSoundPack | أصوات حيوانات | 0.08 | 0.00 | نداءات الحيوانات | إبقاء | متوسط |
| RPGEnvironmentVFX | مؤثرات أجواء | 0.00 | 0.07 | غير مستخدمة | أرشفة | منخفض |
| SFX_Essentials_FREE_SAMPLE | عينة أصوات مجانية | 0.06 | 0.00 | أجواء ونبض وخطوات | إبقاء | متوسط |
| SplineEffect2 | مؤثرات على مسار | 0.00 | 0.06 | غير مستخدمة | أرشفة | منخفض |
| Vehicle_Sounds | أصوات سيارات | 0.06 | 0.00 | الأبواب والتشغيل والبوق | إبقاء | متوسط |
| CC_Shaders | مكتبة مظللات CC | 0.00 | 0.06 | غير مطبوخة؛ نسخ الحزم مستخدمة بدلها | مراجعة | منخفض |
| EasyAtmos | غلاف جوي | 0.00 | 0.06 | غير مستخدم | أرشفة | منخفض |
| Mega_Survival_Tools | أدوات بقاء منخفضة الأضلاع | 0.00 | 0.04 | جذع القائمة والحطب والمولد | إبقاء | متوسط |
| InterfaceAndItemSounds | أصوات واجهة | 0.00 | 0.03 | غير مستخدمة | مراجعة | منخفض |
| CraftResourcesIcons | أيقونات موارد | 0.00 | 0.03 | أيقونات العناصر | إبقاء | منخفض |
| Maps | خريطة Overview متروكة | 0.00 | 0.00 | غير مستخدمة | حذف | منخفض |
| UE5_ANIMATION_FIN.uasset | حركة يتيمة في الجذر | 0.00 | 0.00 | غير مستخدمة، هيكلها مكسور | حذف | منخفض |
| HausTools | بيانات إضافة HausTools | 0.00 | 0.00 | غير مستخدمة | أرشفة | منخفض |
| PhysicsMaterials | مادة فيزيائية واحدة | 0.00 | 0.00 | تستعملها مواد مانيكان Lyra | إبقاء | منخفض |
| Story | ملفات بيانات القصة والحوار | 0.00 | 0.00 | تقرأها اللعبة من القرص | إبقاء | عال |
| Developers | صندوق المطور | 0.00 | 0.00 | فارغ | إبقاء | منخفض |
| Collections | مجلد مجموعات فارغ | 0.00 | 0.00 | فارغ | إبقاء | منخفض |
| GameplayEffects | تأثيرات GAS من Lyra | 0.00 | 0.00 | غير مستخدمة | حذف | منخفض |

---

## 3. الشجرة المقترحة على طريقة Epic

القواعد: مجلد لكل نوع/موضوع، الحزم لا تبقى مجلدات عليا، كل عنصر يبقى مع خاماته وموادّه (`Meshes/Materials/Textures`)، المواد الأم المشتركة تذهب إلى `Materials/`. السهم ← يعني "يأتي من".

**استثناءات ثابتة لا تُنقل أبدا:** `__ExternalActors__` و`__ExternalObjects__` (تديرها المحركة)، `MetaHumans` (خط أنابيب MetaHuman يفترض هذا المسار)، `Story` (ملفات بيانات تُقرأ من القرص بالمسار النسبي)، `Developers` و`Collections`.

```
Content/
├── Core/                                  (منطق اللعبة والبيانات)
│   ├── GameFramework/                     ← Survival/Core (GameMode, GameState, PlayerController)
│   ├── Input/                             ← Survival/Input
│   │   └── Vehicles/                      ← AbandonedCars/Vehicles/Inputs + ExamplePlayer/Input
│   ├── Data/Recipes/                      ← Survival/Recipes
│   ├── Building/                          ← Survival/Building
│   ├── CameraShakes/                      ← Voyager/Blueprints/CameraShakes, 3DPlatformerGameBundle/CameraShakes+Curves
│   └── Lyra/                              ← Characters/Heroes/{Abilities,PhysMat_*} (أو حذف بعد فحص)
├── Maps/                                  ← Survival/Maps (Map_World, Map_MainMenu, Map_TripoShowroom)
│   └── PackDemos/                         ← خرائط العرض التي هي مصدر تفريغ تخطيطات Tools
│       ├── FactoryDistrict/               ← FactoryDistrictBundle/*/Demo/Maps + WarehouseMap
│       ├── TreatmentStation/              ← TreatmentStation/Map
│       ├── Lab/                           ← Lab/Maps/Scene
│       ├── ResidentialHouses/             ← ResidentialHouses/Maps (مصدر dump_houses.py)
│       └── CityBuildings/                 ← CityBuildingsMP/*/Maps/Demonstration
├── Characters/
│   ├── Heroes/
│   │   ├── Eric/                          ← Survival/Characters (BP_Survivor_Eric), Fab/MetaHuman/MHC_Dwight (MetaHumanSource),
│   │   │                                     Casual_Wear_Bundle/.../SKM_Bomber_Tshirt_Eric (Clothing)
│   │   ├── Mia/                           ← BP_Survivor_Mia, Fab/MetaHuman/MHC_Eva, Fab/MetaHuman/Eva/Hair_PonyTail02 (Grooms)
│   │   ├── Shared/                        ← BP_SurvivalCharacter
│   │   └── Animations/{Face,Talk}         ← Survival/Animations/Face + Talk
│   ├── NPCs/
│   │   ├── Quantum/{Female,Male,Materials,Textures,Animations}   ← Survival_Bundle
│   │   ├── Kids/                          ← CasualPackV1/Kid_*, CasualPackV2/Characters/Kid*
│   │   ├── Civilians/                     ← CasualPackV1 + CasualPackV2 (Man, Girl, Old)
│   │   ├── Business/                      ← BusinessPack/Characters
│   │   └── Service/                       ← SafetyAndServicePack/Characters
│   ├── Zombies/
│   │   ├── Modular/{Meshes,Materials,Textures,Skeleton,Rigs}     ← YI_ModularZombies
│   │   └── MegaBundle/{Meshes,Materials,Textures}                ← ZombieMegaBundle
│   ├── Animals/<Bear|Boar|Deer|Fox|Hare|Moose|Wolf>/{Meshes,Animations,Materials,Textures}  ← ForestAnimals
│   ├── Clothing/
│   │   ├── CasualWear/{Male,Female,Materials,Textures}           ← Casual_Wear_Bundle
│   │   ├── MetaHuman/<Item>               ← Fab/MetaHuman (Boots, Cap, Hoodie_Hood, Jeans, Jean_Shorts, top_107 + OA_/WI_/QA_)
│   │   ├── Shirts/Shirt_254/              ← Shirt_254 (Meshes, Materials, Textures + SK_Metahuman_Skeleton + جسم المعاينة)
│   │   ├── Gear/                          ← Survival/Gear (حمالة، حزام، جراب)
│   │   └── Items/                         ← Survival/Items/Clothes
│   └── Shared/
│       ├── Mannequin/                     ← Characters/Heroes/Mannequin/{Meshes,Rig,Materials,Textures} + PhysicsMaterials/PM_Character
│       ├── Mannequin_UE4/                 ← YI_ModularZombies/Demo/Characters/Mannequin_UE4 (+ إضافته للطبخ)
│       ├── CC_Shaders/                    ← دمج نسخة واحدة من CasualPackV1/V2, BusinessPack, SafetyAndServicePack, CC_Shaders (داخل المحرر فقط)
│       ├── Retargeters/                   ← MotoInteractionAnims/Demo/Characters/Mannequin_UE4/Rigs
│       └── Skeletons/
│           ├── Quantum/                   ← Casual_Wear_Bundle SK_*_Quantum_Skeleton (+ F_MegaBundle SKM_Vivan_Basemesh_Skeleton)
│           ├── MCPaul/                    ← MC_Core_Motion/Demo/Characters/MCPaul
│           ├── MCUE5/                     ← MC_Seated_Pack/Demo/Characters/MCUE5, MC_Sample skm_mcue5v2_skeleton
│           ├── MC_Mannequin/              ← MC_FixBuild_Pack/Demo/Characters/Mannequins
│           ├── MC_GrabLoot/               ← MC_GrabLoot_Pack/Characters/Mannequins/Meshes/SK_Mannequin
│           ├── BoxingMannequin/           ← BoxingAttacks/Demo/Mannequins/{Meshes,Materials,Textures}
│           ├── AnimLib4_Mannequin/        ← AnimationsLibrary4/Demo/Mannequins
│           ├── AbandonedCars/             ← AbandonedCars/Demo/Characters/Mannequins/{Meshes,Materials}
│           └── PackDemoSkeletons/         ← هياكل SK_Mannequin في 200+_Camp, Romantic, MotoInteraction, SampleAnimationPack, 3DPlatformer
├── Animations/
│   ├── Locomotion/{Lyra,MC_Core_Motion,Prone}   ← Characters/.../Locomotion, MC_Core_Motion/Animations, MC_Sample/ProneCrawl
│   ├── Combat/{Lyra,Boxing,Injured,ChaseAndShoot,Assassin,_RetargetSources}
│   │                                      ← Characters/.../Actions, BoxingAttacks/TRADITIONAL, MC_Sample/Injured, AnimationsLibrary4, Fab/Motifect
│   ├── Social/{Bazaar,Children,Detective,Tavern,Hospital,School,Casino,PhoneTalk,Hacker,Funny,Romantic,Seated,MC_GreetTalk,Lyra}
│   │                                      ← AnimationsLibrary4, BUNDLE_Romantic_Animations, MC_Seated_Pack, MC_GreetTalk
│   ├── Camp/                              ← 200+_Camp_Animations/Animations
│   ├── Crafting/MedievalCraft/            ← AnimationsLibrary4/UsefulAnimsBundle4/MedievalCraftAnims
│   ├── Tools/                             ← MC_FixBuild_Pack/Animations
│   ├── Interaction/Loot/                  ← MC_GrabLoot_Pack/Animations
│   ├── Traversal/{Zipline,Climb}          ← 3DPlatformerGameBundle/Animations, Survival/Animations/Climb
│   ├── Vehicles/{Driving,Motorbike,Cycle} ← AbandonedCars/Demo/.../Animations, MotoInteractionAnims/Animations, Survival/Animations/Cycle
│   ├── Swim/                              ← Survival/Animations/Swim
│   ├── Zombies/{MocapOnline_UE4,MegaBundle} ← YI_ModularZombies/Animation/MocapOnline/UE4, ZombieMegaBundle/Demo/UE5_ANIMATION_Zombie
│   └── Shared/Notifies/                   ← Effects/AnimationNotifies
├── Weapons/                               (أفرغ مجلد Lyra الحالي أولا)
│   ├── Firearms/<Pistols|Revolvers|Rifles|SMGs|Shotguns|Snipers|LMGs|Launchers>  ← MarketplaceBlockout/Modern/Weapons/Assets
│   ├── Firearms/Data/                     ← Survival/Items/Guns
│   ├── Ammo/ (+Projectiles)               ← MarketplaceBlockout/.../Assets/{Ammo,Projectiles}
│   ├── Rifles/AK_Quantum/                 ← Survival_Bundle/Mesh/Weapon
│   ├── Melee/Knife_Black/                 ← F_MegaBundle/Meshes/Weapons/Knife
│   ├── Bow/                               ← Survival/Props/Bow (+ Adventure_Pack/Characters/Shared/Props/Bow)
│   ├── Props/Assetsville/                 ← AssetsvilleTown/Meshes/Weapons (أسلحة عرض على البسطات)
│   ├── Shared/Materials/                  ← MarketplaceBlockout/Modern/Weapons/Materials
│   └── Lyra/ (أو أرشفة)                    ← Weapons الحالي (Pistol, Rifle, Shotgun, Grenade, Healthpack)
├── Tools/
│   ├── Hatchet/                           ← LookoutTower/Meshes/SM_Axe_01
│   ├── MegaSurvivalTools/                 ← Mega_Survival_Tools (أدوات)
│   └── Props/FixBuild/                    ← MC_FixBuild_Pack/Objects
├── Items/
│   ├── Data/, Meshes/, Materials/         ← Survival/Items + Survival/Assets
│   ├── Icons/CraftResources/              ← CraftResourcesIcons/Textures
│   ├── Food/ (+Fruits)                    ← Fab/Megascans/3D (تفاح، يوسفي، بطيخ، فطر) + Fab fruit packs
│   ├── Gear/GasMask/                      ← F_MegaBundle/Meshes/Face_Modules/GasMask
│   ├── Currency/Token/                    ← Assets/token
│   └── Tripo/                             ← Survival/Tripo (العناصر)
├── Vehicles/
│   ├── VOL1_SmallRides/                   (يبقى كما هو - هو أصلا تحت Vehicles)
│   ├── Cars/AbandonedCars/<Car>/          ← AbandonedCars/Vehicles
│   ├── PostApoc/<Ambulance|Pickup|...>/   ← PostABundle/Vehicles
│   ├── Shared/{Physics,Rigs,Sound}        ← المشترك بين السيارات
│   ├── Wrecks/{PostApocalyptic,Assetsville}  ← PostApocalypticCity سيارات محطمة, AssetsvilleTown/Meshes/Vehicles
│   ├── Boats/{FishermansCabin,Powell}     ← Fishermans_Cabin/Meshes/Boat, Docks القوارب
│   ├── Motorbike_Demo/                    ← MotoInteractionAnims/Demo/Bike
│   └── ConstructionSite/                  ← FactoryDistrictBundle/ConstructionSite/Vehicle
├── Environment/
│   ├── Buildings/
│   │   ├── Hospital/, ShoppingMall/, CityBuildingsShared/   ← CityBuildingsMP (+ Demo_Character/BP_Interact_Interface)
│   │   ├── ResidentialHouses/             ← ResidentialHouses (الحزمة كاملة)
│   │   ├── Ruined/                        ← Ruined_Modern_Buildings
│   │   ├── ModernCity/                    ← ModernCityBundle/ModernCityEnvironment01 (المباني)
│   │   ├── PostApocalyptic/, PostApoc/    ← PostApocalypticCity/Meshes/Buildings (إن بقيت), PostABundle/Models/Buildings
│   │   ├── Assetsville/{Buildings,Tileset} ← AssetsvilleTown
│   │   ├── Industrial/{AbandonedFactory,UrbanDistrict,TreatmentStation,Infrastructure} ← FactoryDistrictBundle, TreatmentStation, SD_Art
│   │   ├── OvergrownFactory/              ← OvergrownFactoryENV
│   │   ├── SurvivorBase/                  ← SurvivorBase (كاملة)
│   │   ├── ContainerHouses/               ← ContainersHouseCH
│   │   ├── LookoutTower/                  ← LookoutTower (البرج + BP)
│   │   ├── FishermansCabin/               ← Fishermans_Cabin (وحدات، رصيف، Prefabs)
│   │   ├── Dungeon/                       ← Fantastic_Dungeon_Pack/meshes/modular (عدة الزنازين)
│   │   ├── SciFi/DeepWaterStation/        ← DeepWaterStation
│   │   ├── Bridges/Modern/                ← ModernBridges
│   │   ├── PurifierPlant/, PurifierTower/ ← Survival/Plant + World/Purifier + World/Air, Assets/tower
│   │   └── Haven/, Metro/                 ← Survival/World/Haven, World/Metro
│   ├── Props/
│   │   ├── Street/{ModernCity,Assetsville,PostApocalyptic}  ← ModernCityBundle MCE01 props, AssetsvilleTown/StreetProps, PostApocalypticCity/Blueprints
│   │   ├── Interior/{Assetsville,Cabin,Warehouse,WillsRoom} ← AssetsvilleTown/InteriorProps, LookoutTower props, ModernCityBundle
│   │   ├── Urban/DowntownWest, Subway, Lab, Harbor, Construction, Medieval, Decor
│   │   ├── Camp/{AdventurePack,MegaSurvivalTools,Campfire}  ← Adventure_Pack/Demo, Mega_Survival_Tools, Brushify Campfire_01
│   │   ├── Containers/Dungeon/            ← Fantastic_Dungeon_Pack/meshes/props/container
│   │   ├── Industrial/IndustryProps6, Factory/OvergrownFactory, Military/PostApocalyptic
│   │   ├── PostApoc/{Debris,Furniture,Industrial,Items,Structure}  ← PostABundle/Models/Props+Structure
│   │   ├── PostApo_JustB/, Ruins/Necropolis/, Debris/PostApocalyptic/, Wrecks/
│   │   ├── Ladders/ (+Ladder)             ← UndergroundTunnel SM_Ladder01a, Survival/Props/Ladder
│   │   ├── Zipline/                       ← 3DPlatformerGameBundle/Meshes (+4 BP مطبوخة)
│   │   └── Tripo/                         ← Survival/Tripo (أبواب، سندان، موقد، رفوف)
│   ├── Nature/
│   │   ├── Trees/{RainForest,LookoutPines,Necropolis}  ← Rain_Forest (+RVT_Height/RVT_Mat), LookoutTower/Forest, Necropolis/Foliage
│   │   ├── Brushify/{Foliage,Ground}      ← Brushify/Meshes
│   │   ├── Rocks/{PostApoc,LookoutTower,Beach_Boulder}, Rocks_Cliffs/Brushify (إن بقيت)
│   │   ├── Foliage/{PostApoc,AbandonedCars}, FishermansCabin/Foliage, Grass/Megascans
│   │   └── Survival/                      ← Survival/Nature
│   ├── Landscape/
│   │   ├── Brushify/                      ← Brushify/Materials/Landscape + LayerInfos (آخر نقل، خطر عال)
│   │   ├── Roads/{Brushify,PostApocalyptic}, Streets/{DowntownWest,Assetsville}, Water/ ← Survival/World/Roads + النهر
│   │   └── Necropolis/, Shore/, FactoryDistrict/
│   └── Sky_Weather/{UltraDynamicSky,EasyRain,EasySnow}
├── Materials/                             (المواد الأم المشتركة لكل حزمة)
│   ├── Brushify/ (+MasterMaterial), PostApocalyptic/, PostApoc/, AbandonedCars/, Assetsville/, DowntownWest/,
│   │   FactoryDistrict/, Necropolis/, Dungeon/, MegaSurvivalTools/, AdventurePack/, Megascans/, Characters/Quantum/
│   └── Decals/DowntownWest/               ← Downtown_West/Materials/Decals (C++ + طبخ دائم)
├── VFX/
│   ├── Weapons/GunFX/                     ← VFX_Bundle/GunFX (+ Effects shell eject/tracers)
│   ├── Smoke/, Fire/                      ← VFX_Bundle/SmokePack + RealisticFirePack, FactoryDistrict Effects, PostApocalypticCity/Particles
│   ├── Explosions/FlameBlast/             ← MegaMagicVFXBundle FlameBlast (+ إضافته للطبخ)
│   ├── Sparks/                            ← 3DPlatformerGameBundle/NiagaraSystems (+ إضافته للطبخ)
│   ├── Ambient/{FishermansCabin,Necropolis}, Water/DeepWaterStation, Impacts/, Shared/
├── Audio/
│   ├── Music/{Tracks,Menu,Packs/SurvivalHorrorII,Packs/Wasteland}  ← Assets/MusicList, Survival/Audio/SW_Music_*, حزم الموسيقى
│   ├── SFX/
│   │   ├── Weapons/ (+Firearms)           ← Audio/Sounds/Weapons (Lyra), MarketplaceBlockout/.../Audio
│   │   ├── Zombies/                       ← Zombies-SFX-AdvacedPack/wav (+ YI Sounds)
│   │   ├── Animals/Waves/                 ← AnimalSoundPack/waves
│   │   ├── Vehicles/                      ← Vehicle_Sounds
│   │   ├── Footsteps/, Player/            ← FactoryDistrictBundle AbandonedFactory/Audio, Demo/Audio
│   │   ├── Traversal/                     ← 3DPlatformerGameBundle/Audio
│   │   ├── SFX_Essentials/                ← SFX_Essentials_FREE_SAMPLE (كاملة في مكان واحد)
│   │   ├── Necropolis/                    ← Necropolis/Audio/Sounds/SFX
│   │   ├── UI/                            ← Survival SW_UI_* (+ InterfaceAndItemSounds إن بقيت)
│   │   ├── Game/, Misc/, Explosions_Impacts/, Foley/  ← Survival/Audio/SFX, Audio/Sounds (Lyra)
│   │   └── Library/UltimateBundle/        ← Ultimate_Game_Sound_Effects_Bundle (بعد التدقيق)
│   ├── Ambience/{CityNature,Industrial,Lyra,RainForest}  ← City_Nature_Sounds, FactoryDistrict, Audio/Sounds/Ambience
│   ├── Voice/{Lines,Barks,Story}          ← Survival/Audio/Voice + Barks + Story
│   └── Core/                              ← Audio/{Classes,Submixes,Modulation,...}, Survival/Audio/SC_*, Necropolis classes
├── UI/{Icons,Loading,Map,Fonts/NotoSansArabic}  ← Survival/UI, Assets/ArabicFont
├── Cinematics/{Sequences,Animations}      ← Survival/Cinematics, Survival/Animations/{Cinematic,Story}
├── MetaHumans/                            (يبقى - استثناء Epic)
├── Story/                                 (يبقى - ملفات بيانات)
├── Developers/                            (صندوق المطور؛ أدوات المحرر مثل ZombieMegaBundle/Character_Builder_Content)
├── __ExternalActors__/, __ExternalObjects__/  (لا تُلمس)
└── (أرشيف خارجي G:)                       ← كل ما في قائمة الأرشفة
```



---

## 4. القوائم

### 4.1 قائمة الحذف (مؤكدة، لم تُدحض)

محتوى عرض للبائع أو نسخ مكررة، لا يُطبخ ولا يشير إليه الكود أو الأدوات، وتحقق منه مراجع ثان. المشروع في Git LFS فيمكن الاسترجاع. **يُحذف من داخل المحرر فقط** (Delete مع فحص المراجع)، وخرائط World Partition تُحذف من المحرر حتى تذهب معها مجلدات `__ExternalActors__`.

| المسار | GB | السبب | تفصيل |
|---|---:|---|---|
| `/Game/LensFlareVFX/Levels` | 2.39 | خرائط عرض البائع | 3 demo maps + BuiltData |
| `/Game/Voyager/Demo` | 1.13 | محتوى عرض البائع | vendor demo |
| `/Game/Adventure_Pack/Demo/Texture/Render_Scene` | 0.60 | محتوى عرض البائع | demo render textures |
| `/Game/SampleAnimationPack/Demo (except SK_Mannequin)` | 0.39 | نسخة مكررة من المانيكان | duplicate mannequin + levels |
| `/Game/MC_GrabLoot_Pack/Characters (except SK_Mannequin)` | 0.37 | نسخة مكررة من المانيكان | duplicate mannequin meshes/textures |
| `/Game/Mixed_Magic_VFX_Pack` | 0.21 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | never cooked, style banned |
| `/Game/AbandonedCars/Models/Ground` | 0.16 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | demo ground |
| `/Game/3DPlatformerGameBundle/Demo (except Mannequin_Skel)` | 0.15 | نسخة مكررة من المانيكان | demo mannequin |
| `/Game/AbandonedCars/Textures (25 unused ground/rock)` | 0.14 | خامات لعناصر غير مستخدمة | binary grep 0 hits |
| `/Game/CasualPackV1/Demo/Characters` | 0.12 | محتوى عرض البائع | UE mannequin copy, 0 hits |
| `/Game/ResidentialHouses/HDRI_Backdrop` | 0.09 | خلفيات عرض | demo HDRI |
| `/Game/MC_Sample/Demo (except skm_mcue5v2_skeleton)` | 0.08 | محتوى عرض البائع | demo characters |
| `/Game/OvergrownFactoryENV/Maps` | 0.08 | خرائط عرض البائع | demo maps |
| `/Game/Necropolis/Levels` | 0.08 | خرائط عرض البائع | demo levels |
| `/Game/Adventure_Pack/Demo/HDRI` | 0.05 | محتوى عرض البائع | demo HDRIs |
| `/Game/JustBStudios/PostApo/Levels` | 0.04 | خرائط عرض البائع | demo levels |
| `/Game/JustBStudios/PostApo/Demo` | 0.02 | محتوى عرض البائع | demo |
| `/Game/PN_OpenWorldFoliage/UE4_ThirdPerson` | 0.01 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | template |
| `/Game/3DPlatformerGameBundle/Levels` | 0.01 | خرائط عرض البائع | example levels |
| `/Game/Mega_Survival_Tools/Maps` | 0.00 | خرائط عرض البائع | demo maps |
| `/Game/Necropolis/Demo` | 0.00 | محتوى عرض البائع | demo |
| `/Game/MC_Core_Motion/Demo/Levels` | 0.00 | خرائط عرض البائع | demo |
| `/Game/Zombies-SFX-AdvacedPack/cue` | 0.00 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | cues never loaded |
| `/Game/MC_GrabLoot_Pack/Demo` | 0.00 | محتوى عرض البائع | demo level + sequences |
| `/Game/CasualPackV1/Demo/LevelPrototyping + ThirdPerson + Input (+ __ExternalActors__/CasualPackV1/Demo)` | 0.00 | خريطة عرض | template; delete in editor |
| `/Game/MC_GreetTalk/Demo/Levels` | 0.00 | خرائط عرض البائع | demo |
| `/Game/MC_GreetTalk/Demo/{Blueprints,Materials,Textures}` | 0.00 | محتوى عرض البائع | demo |
| `/Game/PN_OpenWorldFoliage/ColorExamples` | 0.00 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | examples |
| `/Game/PN_OpenWorldFoliage/Maps` | 0.00 | خرائط عرض البائع | demo map |
| `/Game/Weapons/B_Weapon + GA_Weapon_Fire/AutoReload/ReloadMagazine` | 0.00 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | broken: parent /Script/LyraGame missing |
| `/Game/SurvivorBase/Particles` | 0.00 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | demo particle |
| `/Game/ResidentialHouses/Particles` | 0.00 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | demo particle |
| `/Game/MC_GrabLoot_Pack/Objects` | 0.00 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | reference props |
| `/Game/Maps/Overview` | 0.00 | خرائط عرض البائع | unreferenced leftover |
| `/Game/Vehicles/VOL1_SmallRides/Maps` | 0.00 | خرائط عرض البائع | vendor demo maps |
| `/Game/3DPlatformerGameBundle/Widgets + Fonts + Enumerations` | 0.00 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | only used by unused BPs; delete with them |
| `/Game/AbandonedCars/Maps` | 0.00 | خرائط عرض البائع | demo map |
| `/Game/Weapons/SpawnPad` | 0.00 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | unused |
| `/Game/UE5_ANIMATION_FIN` | 0.00 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | orphan, broken skeleton ref |
| `/Game/Necropolis/Gameplay` | 0.00 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | demo BPs |
| `/Game/Shirt_254/Maps` | 0.00 | خرائط عرض البائع | demo map |
| `/Game/MC_Core_Motion/Demo/Sequences` | 0.00 | محتوى عرض البائع | demo |
| `/Game/Weapons/Tests` | 0.00 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | Lyra test assets |
| `/Game/OvergrownFactoryENV/Cinematic` | 0.00 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | demo sequence |
| `/Game/ContainersHouseCH/Maps` | 0.00 | خرائط عرض البائع | demo map |
| `/Game/GameplayEffects` | 0.00 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | unused Lyra GAS effects |
| **المجموع (قبل إزالة التداخل)** | **6.2** | | |

### 4.2 قائمة الأرشفة (مؤكدة)

تُنقل إلى القرص الخارجي (مثلا `G:/GameArchive/Content/<نفس المسار>`) ولا تُحذف نهائيا: معظمها حزم مشتراة قد تفيد لاحقا لملء العالم (وأغلبها يمكن تنزيله ثانية من Fab). الطريقة الآمنة: من المحرر **Migrate** إلى مشروع أرشيف فارغ، ثم Delete من هذا المشروع. ملاحظة: بعض السطور تتداخل (مثل foliage داخل Assets في Downtown_West)، لذلك المجموع الصافي ~79.5 GB حزم + 6.6 GB ملفات خام.

| المسار | GB | السبب | تفصيل |
|---|---:|---|---|
| `/Game/Brushify/DistanceMeshes` | 17.67 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | 358 pkgs, 0 cooked, no refs; possible future skyline mountains |
| `/Game/Downtown_West/Textures (226 unused)` | 5.52 | خامات لعناصر غير مستخدمة | feed only unused building/ground materials |
| `/Game/PostApocalypticCity/Meshes/Buildings + unused textures (+ demo BPs BPC_A_Entrance, BP_DecalTool, BP_ProceduralBuildingTool_01)` | 4.73 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | modular building kit unused; future city fill |
| `/Game/Brushify/Meshes/Cliffs` | 4.49 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | 0 cooked; old menu hill note is history only |
| `Brushify raw files .spp/.blend/.zip/.psd/.fbx (outside UE)` | 3.96 | ملفات مصدر خام لا يقرؤها المحرك | vendor source art, UE never reads it |
| `/Game/Downtown_West/Assets (unused props + building kits; keep SM_wood_fence_wood_fence_a) - overlaps foliage line` | 3.91 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | only one tool hit, already kept |
| `/Game/SD_Art (rest)` | 3.82 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | whole pack uncooked, no refs anywhere (verifier) |
| `/Game/Brushify/**/*.blend1` | 2.57 | نسخ حفظ تلقائي لبلندر | Blender autosave backups, never imported |
| `/Game/Brushify/SmartBrush` | 2.34 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | editor sculpt brushes; terrain comes from Tools/WorldGen heightmap |
| `/Game/Brushify/Maps/*/*.umap + SmartBrush/Maps/*.umap (+BuiltData) - keep every non-map asset (Roads, Beach, Volcano/MaterialOverrides/MI_Ocean_Inst, AlienWorld/LayerInfos)` | 1.93 | خرائط عرض البائع | 55 vendor demo levels, none cooked; cooked non-map assets live next to them |
| `/Game/MarketplaceBlockout/Modern/Weapons/Assets/*/*_HQ` | 1.87 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | HQ variants never cooked; mag reload uses non-HQ SKM |
| `/Game/ModernCityBundle/BankBuilding` | 1.73 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | 0 cooked, no refs |
| `/Game/Survival_Bundle/Textures (124 unreferenced)` | 1.63 | خامات لعناصر غير مستخدمة | binary grep 0 hits; could feed new modular looks |
| `/Game/ModernCityBundle/Classroom` | 1.57 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | 0 cooked; possible school interior later |
| `/Game/ModernCityBundle/USCapitol` | 1.54 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | 0 cooked |
| `/Game/Casual_Wear_Bundle/Mesh/Male/Preset` | 1.53 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | presets skipped on purpose |
| `/Game/PostABundle/Models/Nature/Rocks (51 unused; keep SM_Debris_Rocks_3..7)` | 1.51 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | do not sweep Foliage hay (make_ch11) |
| `/Game/Necropolis/Textures (keep 10 cooked)` | 1.37 | خامات لعناصر غير مستخدمة | gothic stone sets |
| `/Game/Casual_Wear_Bundle/Textures/Male_Body (keep 6 cooked)` | 1.17 | خامات لعناصر غير مستخدمة | with the bodies |
| `/Game/GV_FreeShrubsPack (rest)` | 1.16 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | unused, but Art_Bible lists it as approved: tell owner |
| `/Game/StylizedBridge (rest)` | 1.07 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | unused, off-style |
| `/Game/PN_GrassLibrary (rest)` | 1.05 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | unused; Art_Bible lists it |
| `/Game/Brushify/Meshes/{FloatingIslands,Moon,Mars}` | 1.01 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | alien-planet content, off-setting |
| `/Game/Brushify/AlphaBrushes` | 1.00 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | sculpt alpha brushes |
| `/Game/ModernCityBundle/LeartesStudiosOffice` | 0.98 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | 0 cooked; stale SM_Pillow_01 line in make_quarter_station_items.txt |
| `/Game/Casual_Wear_Bundle/Mesh/Female/Presets` | 0.88 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | presets |
| `/Game/Downtown_West/Assets/foliage` | 0.70 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | unused; broken wind texture |
| `/Game/ModernCityBundle/BowlingAlley` | 0.69 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | 0 cooked |
| `/Game/ModernCityBundle/SkyScrapersPack01` | 0.67 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | 0 cooked; skyline later |
| `/Game/ModernCityBundle/Modern_Office` | 0.67 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | 0 cooked |
| `/Game/ModernCityBundle/MotorcycleClub` | 0.65 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | 0 cooked |
| `/Game/ModernCityBundle/Diner` | 0.60 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | 0 cooked |
| `/Game/VFX_Bundle/StylizedBloodPack` | 0.55 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | stylized, against Art Bible |
| `/Game/Casual_Wear_Bundle/Mesh/Male/Body` | 0.51 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | bare bodies |
| `/Game/Fantastic_Dungeon_Pack/maps` | 0.40 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | 7 demo maps + BuiltData |
| `/Game/ModernCityBundle/SubwayEnvironment/Levels` | 0.40 | خرائط عرض البائع | demo levels; metro removed, layout already dumped |
| `/Game/Adventure_Pack/Demo/Texture/Landscape` | 0.39 | محتوى عرض البائع | demo landscape layers |
| `/Game/ZombieMegaBundle/Demo/ThirdPersonMap` | 0.39 | خريطة عرض | demo mannequins/level |
| `/Game/YI_ModularZombies/Demo/Characters/Mannequins (+ Animation/MocapOnline/UE5 ~170 MB together)` | 0.37 | نسخة مكررة من المانيكان | UE5 clip set depends on it; archive both |
| `/Game/PostABundle/Demo` | 0.37 | محتوى عرض البائع | demo characters |
| `/Game/AssetsvilleTown/Maps` | 0.37 | خرائط عرض البائع | demo map + 362 MB BuiltData |
| `/Game/VFX_Bundle/RealisticBlood/Demo` | 0.36 | محتوى عرض البائع | demo mannequins |
| `/Game/Adventure_Pack/Characters/Shared/MicroNormals (keep 7 cooked)` | 0.35 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | deleted characters |
| `/Game/LensFlareVFX/Textures` | 0.33 | خامات لعناصر غير مستخدمة | unused flares |
| `/Game/Casual_Wear_Bundle/Mesh/Female/Body (meshes only)` | 0.31 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | keep cooked Female_Body textures/materials |
| `/Game/PostApocalypticCity/Levels` | 0.30 | خرائط عرض البائع | demo levels |
| `/Game/VFX_Bundle/RealisticBlood (rest)` | 0.27 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | possible future gore |
| `/Game/Casual_Wear_Bundle/Mesh/Female/Hair (meshes only)` | 0.25 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | keep cooked Textures/Hair, Materials/Hair |
| `/Game/SurvivorBase/Maps` | 0.24 | خرائط عرض البائع | demo map, layout reference only |
| `/Game/Conversations` | 0.23 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | editor retarget source only; never hard-delete |
| `/Game/Weapons/{Pistol,Rifle,Shotgun,Grenade,Generic}` | 0.20 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | unused Lyra guns |
| `/Game/Brushify/DesignPacks/Scifi` | 0.19 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | sci-fi buildings, 0 cooked |
| `/Game/GV_FreeShrubsPack/Demo` | 0.18 | محتوى عرض البائع | duplicate demo mannequin |
| `/Game/LookoutTower/Maps` | 0.17 | خرائط عرض البائع | demo maps |
| `/Game/PN_OpenWorldFoliage (rest)` | 0.17 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | unused; update Art_Bible |
| `/Game/ModernCityBundle/RestaurantScene` | 0.17 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | 0 cooked |
| `/Game/CasualPackV2/Characters/*/Meshes/SK_*_UE4 (+ Rigs/*_UE4 + *_UE4_Skeleton)` | 0.17 | نسخ UE4 مكررة | UE4 duplicates, 0 cooked |
| `/Game/SlashTrail_SoftTofu/DemoRoom` | 0.16 | محتوى عرض البائع | archive together with the BPs |
| `/Game/EasySnow/Textures/Brick` | 0.16 | خامات لعناصر غير مستخدمة | demo-room only |
| `/Game/Adventure_Pack/Characters/Shared/Cloth` | 0.15 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | deleted characters |
| `/Game/ModernCityBundle/ModernCityEnvironment01/Maps` | 0.15 | خرائط عرض البائع | demo levels |
| `/Game/Audio/Sounds/Music` | 0.14 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | Lyra music, game uses MusicList |
| `/Game/EasyFog/Demo` | 0.14 | محتوى عرض البائع | demo content |
| `/Game/SafetyAndServicePack/Demo/Characters/Mannequins (+ Demo/ThirdPerson)` | 0.12 | نسخة مكررة من المانيكان | demo mannequin |
| `/Game/CasualPackV2/Demo/Characters/Mannequins (+ Demo/ThirdPerson)` | 0.12 | نسخة مكررة من المانيكان | demo mannequin |
| `/Game/BusinessPack/Demo/Characters/Mannequins (+ Demo/ThirdPerson)` | 0.12 | نسخة مكررة من المانيكان | demo mannequin |
| `/Game/Downtown_West/VFX` | 0.12 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | unused |
| `/Game/BusinessPack/Characters/*/Meshes/SK_*_UE4 (+ Rigs/*_UE4 + *_UE4_Skeleton)` | 0.12 | نسخ UE4 مكررة | UE4 duplicates, 0 cooked |
| `/Game/ModernCityBundle/Warehouse/Levels` | 0.11 | خرائط عرض البائع | demo levels |
| `/Game/Downtown_West/Maps` | 0.11 | خرائط عرض البائع | demo maps |
| `/Game/SurvivorBase/Textures/Van (+ van materials + Meshes/Cars/Van)` | 0.11 | خامات لعناصر غير مستخدمة | van unused |
| `/Game/Necropolis/Placeables/Structures` | 0.10 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | crypt/chapel instances |
| `/Game/SampleAnimationPack/Animations` | 0.09 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | unused rifle/door clips |
| `/Game/SafetyAndServicePack/Characters/*/Meshes/SK_*_UE4 (+ Rigs/*_UE4 + *_UE4_Skeleton)` | 0.09 | نسخ UE4 مكررة | UE4 duplicates, 0 cooked |
| `/Game/EasyRain/EpicDemoContent` | 0.08 | محتوى عرض البائع | demo room |
| `/Game/Weapons/Healthpack` | 0.08 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | unused |
| `/Game/StylizedBridge/Maps` | 0.06 | خرائط عرض البائع | demo maps |
| `/Game/MC_Core_Motion/Demo/Characters/MCHeath` | 0.06 | محتوى عرض البائع | check it is not in compatible-skeleton list |
| `/Game/Casual_Wear_Bundle/Demo` | 0.05 | محتوى عرض البائع | demo |
| `/Game/EasySnow/EpicContentDemo` | 0.04 | محتوى عرض البائع | demo room |
| `/Game/EasyAtmos/EpicContentDemo` | 0.04 | محتوى عرض البائع | demo content |
| `/Game/CityBuildingsMP/{Hospital,ShoppingMall}/Maps/Overview` | 0.04 | خرائط عرض البائع | overview demo maps, not the layout source |
| `/Game/AssetsvilleTown/Meshes/Characters` | 0.04 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | low-poly people |
| `/Game/BoxingAttacks/SOUTHPAW` | 0.04 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | mirrored set unused |
| `/Game/ModernCityBundle/WillsRoom/Maps` | 0.03 | خرائط عرض البائع | demo levels |
| `/Game/BUNDLE_Romantic_Animations/Maps` | 0.03 | خرائط عرض البائع | demo maps |
| `/Game/Adventure_Pack/Characters/Shared/Mesh` | 0.03 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | deleted characters |
| `/Game/Voyager/Blueprints (except CameraShakes)` | 0.03 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | cover system, broken BP |
| `/Game/Rain_Forest/Maps` | 0.03 | خرائط عرض البائع | demo maps |
| `/Game/CraftResourcesIcons/Textures/*.png` | 0.03 | صور مصدر خام | import sources, pipeline imports from Saved/IconShots |
| `/Game/UndergroundTunnel/Maps` | 0.02 | خرائط عرض البائع | demo map |
| `/Game/Fishermans_Cabin/Levels` | 0.02 | خرائط عرض البائع | demo levels; game uses Prefabs/*_Packed |
| `/Game/YI_ModularZombies/Demo/{LevelPrototyping,Lookdev,Demo_Animation,Animation_Demo} (+ BP_ZombiePlayable_*, GM_ZombiePlayable_*)` | 0.02 | خريطة عرض | demo content |
| `/Game/F_MegaBundle/Demo` | 0.02 | محتوى عرض البائع | demo; archive with Map |
| `/Game/PostApocalypticCity/Sounds` | 0.01 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | unused pack sounds |
| `/Game/PostABundle/Geometry (+ __ExternalActors__/PostABundle/Geometry/MAAS)` | 0.01 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | MAAS blockout WP map |
| `/Game/3DPlatformerGameBundle/Blueprints (17 unused; keep 4 cooked)` | 0.01 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | platformer actors unused |
| `/Game/Docks/VOL2_Powell/Maps` | 0.01 | خرائط عرض البائع | demo map |
| `/Game/PN_GrassLibrary/UE4ThirdPersonTemplate` | 0.01 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | template |
| `/Game/PN_MeadowFlowers/UE4ThirdPersonTemplate` | 0.01 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | demo content |
| `/Game/ModernBridges/Maps` | 0.01 | خرائط عرض البائع | preview map |
| `/Game/200+_Camp_Animations/Maps` | 0.01 | خرائط عرض البائع | demo maps |
| `/Game/ForestAnimals/Scenes` | 0.01 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | demo scenes |
| `/Game/MC_FixBuild_Pack/Demo/Levels` | 0.01 | خرائط عرض البائع | demo levels |
| `/Game/MC_Seated_Pack/Demo/Levels` | 0.01 | خرائط عرض البائع | demo levels |
| `/Game/UltraDynamicSky/Maps` | 0.01 | خرائط عرض البائع | demo map |
| `/Game/YI_ModularZombies/Maps` | 0.01 | خرائط عرض البائع | demo maps |
| `/Game/LensFlareVFX/Materials` | 0.00 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | with textures |
| `/Game/PostABundle/Effects` | 0.00 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | unused |
| `/Game/PN_GrassLibrary/Maps` | 0.00 | خرائط عرض البائع | demo maps |
| `/Game/ZombieMegaBundle/Map` | 0.00 | خريطة عرض | demo map |
| `/Game/SplineEffect2/Level` | 0.00 | خريطة عرض | demo |
| `/Game/UndergroundTunnel/Sequencer` | 0.00 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | demo fly-throughs |
| `/Game/MarketplaceBlockout/Modern/Weapons/Levels` | 0.00 | خرائط عرض البائع | demo levels |
| `/Game/Ruined_Modern_Buildings/Maps` | 0.00 | خرائط عرض البائع | demo maps |
| `/Game/SafetyAndServicePack/Demo/LevelPrototyping` | 0.00 | خريطة عرض | demo level pieces |
| `/Game/Voyager/{AddOns,DataTables,StructsAndEnums,Inputs,DataAssets,PhysicMats}` | 0.00 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | with BP system |
| `/Game/SlashTrail_SoftTofu/Map` | 0.00 | خريطة عرض | demo map |
| `/Game/CasualPackV2/Demo/LevelPrototyping` | 0.00 | خريطة عرض | demo level pieces |
| `/Game/PostABundle/Maps (+ __ExternalActors__/PostABundle/Maps/ExampleWorld_01)` | 0.00 | خرائط عرض البائع | demo WP map; editor only |
| `/Game/VFX_Bundle/RealisticBlood/_Maps + _LevelSequence` | 0.00 | خرائط عرض البائع | demo |
| `/Game/BusinessPack/Demo/LevelPrototyping` | 0.00 | خريطة عرض | demo level pieces |
| `/Game/VFX_Bundle/GunFX/Maps + SmokePack/Maps (NOT GunFX/Demo, SmokePack/Demo - cooked)` | 0.00 | خرائط عرض البائع | demo maps |
| `/Game/PN_MeadowFlowers/Maps` | 0.00 | خرائط عرض البائع | demo content |
| `/Game/IndustryPropsPack6/Maps` | 0.00 | خرائط عرض البائع | showcase maps |
| `/Game/Fishermans_Cabin/DEMO` | 0.00 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | demo map |
| `/Game/EasySnow/Maps` | 0.00 | خرائط عرض البائع | showcase maps |
| `/Game/EasyRain/Levels` | 0.00 | خرائط عرض البائع | showcase levels |
| `/Game/SD_Art/_SD_Models` | 0.00 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | scale char + sky sphere |
| `/Game/PostApocalypticCity/Cinematic` | 0.00 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | demo sequence |
| `/Game/MegaMagicVFXBundle/DemoMaps` | 0.00 | خرائط عرض البائع | demo maps |
| `/Game/EasyAtmos/Maps` | 0.00 | خرائط عرض البائع | demo content |
| `/Game/EasyFog/Levels` | 0.00 | خرائط عرض البائع | demo content |
| `/Game/Survival_Bundle/Maps (+ their __ExternalActors__/__ExternalObjects__)` | 0.00 | خرائط عرض البائع | demo WP maps; remove in editor |
| `/Game/F_MegaBundle/Map` | 0.00 | خريطة عرض | demo map |
| `/Game/Casual_Wear_Bundle/Maps` | 0.00 | خرائط عرض البائع | preview maps |
| `/Game/MarketplaceBlockout/Modern/Weapons/Blueprints` | 0.00 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | demo BPs |
| `/Game/HausTools/HT_ResidentialHouse_01` | 0.00 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | plugin not installed |
| `/Game/SD_Art/Industrial_Infrastructure/Maps` | 0.00 | خرائط عرض البائع | demo map |
| `/Game/RPGEnvironmentVFX/DemoMap` | 0.00 | خريطة عرض | demo content |
| `/Game/Fishermans_Cabin/Support` | 0.00 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | vendor promo widget |
| `/Game/GV_FreeShrubsPack/Maps` | 0.00 | خرائط عرض البائع | overview map |
| `/Game/AssetsvilleTown/Poses` | 0.00 | غير مطبوخ ولا مرجع له في الكود أو الأدوات | poses for those characters |
| `/Game/BUNDLE_Romantic_Animations/Tutorial` | 0.00 | ملف تعليمات | readme |
| `/Game/200+_Camp_Animations/Tutorial` | 0.00 | ملف تعليمات | readme |
| `/Game/MotoInteractionAnims/Maps` | 0.00 | خرائط عرض البائع | demo map |
| `/Game/SplineEffect2/Demo` | 0.00 | محتوى عرض البائع | archive with pack |
| `/Game/RP_Vol_01/Map` | 0.00 | خريطة عرض | sample map |
| **المجموع (قبل إزالة التداخل)** | **86.7** | | |

### 4.3 أرشفة مقترحة لم يُتحقق منها بعد

اقترحها التصنيف لكنها لم تمر بالتحقق المعاكس. قبل الأرشفة: افتح كل مجلد في **Reference Viewer** وتأكد أن العناصر المستخدمة (المذكورة) لا تعتمد على شيء داخل الجزء المؤرشف.

| المسار | GB | ملاحظة |
|---|---:|---|
| `/Game/F_MegaBundle (rest: modular gear, keep 21 cooked + their deps)` | 22.81 | not adversarially verified; run Reference Viewer on the 21 kept items first |
| `/Game/YI_ModularZombies unused texture variants` | 6.93 | not verified; extra skins for zombie variety later |
| `/Game/UndergroundTunnel (rest, unused props/textures)` | 4.72 | not verified; check props not placed in Map_World |
| `/Game/Docks shore landscape/rock textures + materials` | 4.38 | demo landscape layers the world does not use |
| `/Game/Adventure_Pack unused camp props (banners, fences, nets, scaffolding) + demo textures` | 3.42 | not verified |
| `/Game/Fantasy_Props` | 2.10 | no refs; fantasy style |
| `/Game/JustBStudios unused props/textures` | 1.49 | duplicated by bigger packs |
| `/Game/PN_MeadowFlowers (rest)` | 0.20 | unused, no refs |
| `/Game/SlashTrail_SoftTofu (rest)` | 0.13 | no refs |
| `/Game/MegaMagicVFXBundle (shields, auras, other explosions - after extracting FlameBlast)` | 0.11 | magic style |
| `/Game/Fab Motifect Combat/Locomotion + A_hard_punch` | 0.09 | already retargeted; keep a copy |
| `/Game/RPGEnvironmentVFX (rest)` | 0.07 | unused, no refs |
| `/Game/SplineEffect2 (rest)` | 0.06 | no refs |
| `/Game/EasyAtmos (rest)` | 0.01 | unused, no refs |
| `/Game/EasyFog (rest)` | 0.01 | unused, no refs |

### 4.4 قائمة المراجعة (قرارك أنت)

| # | ماذا | GB | لماذا يحتاج قرارا | ما المفيد فيه |
|---|---|---:|---|---|
| 1 | `FactoryDistrictBundle/UrbanDistrict/Environment` + `ConstructionSite/Environment` (غير الموضوع) | 11.4 | اشتريتها "لاستعمالها إلى الحد الأقصى"؛ `make_preview.ps1` يستطيع وضع تخطيطاتها المفرغة في العالم | كراجات وورش وبوابات وموقع بناء جاهز - أماكن مدينة جديدة |
| 2 | `DeepWaterStation` (غير المستخدم) | 7.1 | Purchase_List #5 ما زالت تطلب "مختبر خيال علمي مغلق" للفصل 13 | أبواب ضغط وشاشات وممرات - تغني عن الشراء. أو خفّض حجم الخامات 8K إلى 2K |
| 3 | `Ultimate_Game_Sound_Effects_Bundle` (تدقيق الأصوات) | 3.4 | الكود يبني أسماء الأصوات وقت التشغيل (`%s/%d`)؛ يحتاج قائمة كاملة بكل الأسماء الممكنة ثم إعادة ترتيب الكود | أكبر توفير في حجم exe |
| 4 | `ModernCityBundle` خامات ومجسمات غير مطبوخة في MCE01/Warehouse/WillsRoom | 3.4 | **دُحض الحذف:** أدوات التوليد تضع `BP_MBuilding01/02/05` وعلب الطعام وأعقاب السجائر غير المطبوخة | افحص في المحرر قبل أي أرشفة |
| 5 | `LookoutTower` صخور وأرضيات غابة ودعائم غير موضوعة | 1.6 | تناسب غابة المنطقة 2 | صخور وأرضية غابة لـ nature bake |
| 6 | `Shirt_254/Demo` | 1.4 | **دُحض:** فيه `SK_Metahuman_Skeleton` المطبوخ (هيكل قميص إريك) | احتفظ بالهيكل وجسم المعاينة `SKM_m_med_nrw_body`، والباقي (HDRI، rigs، حركات) يمكن حذفه |
| 7 | 8 شخصيات `SafetyAndServicePack` + 7 شخصيات `BusinessPack` + `CasualPackV2/Girl1` + `CasualPackV1/Girl_001` | 2.0 | شخصيات جاهزة غير مستخدمة | الطبيب والممرضة والإطفائي والشرطي والحارس يناسبون أمريكا المنهارة (مستوصف، جثث مسعفين) |
| 8 | `Rain_Forest/Textures/Landscape + Meshes/Landscape` | 0.6 | **دُحض:** `RVT_Height` و`RVT_Mat` مطبوخان | أرشف الباقي فقط بعد إبعاد الملفين |
| 9 | `__ExternalActors__` يتيمة (`NewMap`, `Render_Scene`, `BoxingAttacks/Overview`, `Untitled`...) | 0.5 | خرائطها غير موجودة؛ وُجدت أثناء كتابة هذا التقرير ولم تمر بالتحقق المعاكس | لا شيء - حذف بعد تأكيد في المحرر |
| 10 | `FactoryDistrictBundle/.../Warehouse_02_Old_Street` | 0.7 | غير مطبوخة وليست مصدر تفريغ؛ احذف الخريطة كلها لا BuiltData فقط | لا شيء |
| 11 | `MC_Seated_Pack` مواد وخامات شخصيات العرض | 0.4 | لا حاجة لها غير الهيكل والمجسم | حركات الجلوس نفسها (147 MB) مفيدة لحياة NPC - تبقى |
| 12 | `Fab/Megascans/3D/Beach_Boulder` (مصدر 8K) + نباتات Megascans غير المستخدمة | 0.6 | مصدر خام عالي الدقة | صخرة شاطئ للساحل |
| 13 | `SurvivorBase/Textures/Forest + Meshes/Forest` | 0.3 | **دُحض:** 7 خامات Forest تغذي محاصيل Haven (الذرة والطماطم) | `Meshes/Forest` وحده يمكن أرشفته |
| 14 | `CityBuildingsMP/ShoppingMall/Sound` | 0.04 | أصوات أجواء المول غير مستخدمة | قد تصير Audio/Ambience |
| 15 | `Effects` (Epic) | 0.15 | `AN_FootPlant` مطبوخ؛ مؤثر إخراج الظرف والمقذوفات يخدم مهمة "shell casings" المؤجلة | احتفظ بها؛ أرشف دخان flipbook وخامات الصخور |
| 16 | `InterfaceAndItemSounds` | 0.03 | قارن مع Docs/Audio_Design.md | نقرات وفرقعات وامتلاء شريط للواجهة |
| 17 | `RP_Vol_01` | 0.08 | محتوى مجهول | افتح الـ12 مجسما في المحرر |
| 18 | `CC_Shaders` (الجذر) | 0.06 | غير مطبوخ؛ هدف دمج النسخ الأربع | قرر الدمج أولا |
| 19 | `Survival/Maps/Map_Survival`, `Map2`, `Levels/LEVEL_Survival_Demonstration` | 0.06 | Map_Survival اسم فقط في كود الحفظ القديم؛ Map2 خريطة اختبار | احذفها من المحرر إن وافقت |
| 20 | `Characters/Heroes` Poses (Quinn) + Abilities + Interactions/Bench | 0.02 | غير مستخدمة؛ احتفظ بـ `MM_Dash_Forward_LoadingScreenStills` (مطبوخ) | حركات المقعد لشخصيات جالسة |
| 21 | `PostApocalypticCity/Blueprints` | 0.02 | **دُحض:** `BP_SurvivorShelter` تضعه الأدوات + 3 مطبوخة | الباقي BP عرض |
| 22 | `ForestAnimals` ألوان فرو 2 و3 | 1.1 | تنوع مجاني للحيوانات | تبقى إلا إذا ضاقت المساحة |
| 23 | حزم أُبقيت لأن الوثائق تخطط لها: `EasyRain`, `EasySnow` (النظام)، `GV_FreeShrubsPack`, `PN_GrassLibrary` | — | Art_Bible/Purchase_List تذكرها | إن أرشفت، حدّث Art_Bible وPurchase_List |
| 24 | حزمتا الموسيقى المرخصتان | 1.1 (في exe) | احتياط إذا فشل ترخيص موسيقى الذكاء الاصطناعي | احذف سطري DirectoriesToAlwaysCook فقط |

---

## 5. خطة النقل

### 5.1 القواعد الثابتة
1. **كل نقل داخل محرر Unreal فقط** (سحب في Content Browser أو Move)، ثم **Fix Up Redirectors** على المجلد القديم والجديد. لا نقل بمستكشف Windows أو git أبدا.
2. **commit قبل كل مجموعة وبعدها** (Git + LFS، المخزن G:/GitStore/Game.git)، ولا تبدأ المجموعة التالية قبل تشغيل اللعبة في PIE والتأكد.
3. خرائط World Partition (`Map_World` وخرائط العرض) تُنقل وتُحذف من المحرر فقط حتى تتبعها `__ExternalActors__`/`__ExternalObjects__`. حمّل منطقة WP كلها قبل نقل أي شيء موضوع فيها، ثم احفظ كل الممثلين الخارجيين المتأثرين (توقع diff كبيرا في LFS).
4. **LoadObject بنص مسار لا يتبع الـ redirectors في النسخة المطبوخة.** لكل مجموعة: حدّث مسارات C++، وسطور `DirectoriesToAlwaysCook` في `Config/DefaultGame.ini`، وملفات `Tools` (place lists, layout data, سكربتات Python/PowerShell) في commit واحد.
5. أضف `+ActiveClassRedirects`/`+PackageRedirects` في `[CoreRedirects]` (`DefaultEngine.ini`) لكل مجلد نُقل، حتى تبقى الحفظات القديمة والمراجع النصية تعمل. الحفظ يخزن أنواعا لا مسارات في معظم الحالات، لكن `Map_Survival`/`Map_World` أسماء خرائط.
6. بعد كل مجموعة كبيرة: طبخ تجريبي واحد ومقارنة `ReferencedSet.txt` بالقائمة السابقة (لا يجب أن يختفي شيء مستخدم).
7. **المحرر مفتوح حاليا والذاكرة ضيقة:** أغلق كل شيء آخر قبل جلسة نقل كبيرة.

### 5.2 الترتيب (الأقل خطرا أولا)

| المرحلة | المجموعة | ما يجب تحديثه |
|---|---|---|
| 0 | **إصلاح أخطاء الطبخ** (بدون نقل): FlameBlast، Audio/Grenade+Explosions+Foley_Misc، Beep_Cue+Sparks_FXS، PA_Mannequin + Mannequin_UE4 PhysicsAsset، مسارات SFX_Essentials | سطور طبخ جديدة في DefaultGame.ini أو مراجع صلبة؛ تصحيح المسار في `SurvivalAmbienceSubsystem.cpp`/`SurvivalCharacter.cpp` |
| 1 | **الحذف المؤكد** (قائمة 4.1) | لا شيء غير فحص المراجع عند الحذف في المحرر |
| 2 | **الأرشفة المؤكدة للحزم التي لا مرجع لها** (SD_Art، StylizedBridge، LensFlare، GV_FreeShrubs، PN_*، Fantasy_Props، Mixed_Magic، حزم ModernCityBundle العشر، DistanceMeshes/Cliffs/SmartBrush، ملفات Brushify الخام) | Docs: Art_Bible.md، Purchase_List.md، Licenses.md |
| 3 | **إفراغ أسماء الهدف المتعارضة:** `/Game/Weapons` (Lyra) ← `Weapons/Lyra` أو أرشيف مع `GameplayEffects`؛ `/Game/Maps/Overview` حذف؛ `/Game/Audio` (Lyra) يُعاد ترتيبه داخليا | `/Game/Audio/Sounds/{Weapons,SFX}` سطرا طبخ + 12 مسار C++ (`SurvivalFirearmComponent`, `SurvivalCombat`, `SurvivalStoryProp`, `SurvivalMovementComponent`) |
| 4 | **حزم بلا مسارات C++** (خطر منخفض): RP_Vol_01، Conversations، MC_GreetTalk، MC_Seated_Pack، BUNDLE_Romantic، ModernBridges، DeepWaterStation، Lab، IndustryPropsPack6، JustBStudios، ContainersHouseCH، OvergrownFactoryENV، Rain_Forest، Casual_Wear_Bundle، SurvivorBase (كاملة) | سكربتات Tools وملفات places_*.txt بالبحث والاستبدال (سكربت Python يحافظ على CRLF، لا `sed -i`)؛ قوائم CompatibleSkeletons تتبع الـ redirectors |
| 5 | **الصوت** (مسار + طبخ دائم): Vehicle_Sounds، City_Nature_Sounds، AnimalSoundPack، Zombies-SFX-AdvacedPack، SFX_Essentials (مجلد واحد)، حزم الموسيقى، Necropolis/Audio | C++: `SurvivalVehicle`, `SurvivalInventoryComponent`, `SurvivalAmbienceSubsystem`, `SurvivalAnimal`, `SurvivalZombie`, `SurvivalCombat`, `SurvivalAirWave`, `SurvivalRide`؛ سطور الطبخ؛ احفظ أسماء المجلدات الفرعية التي تبنيها `Printf` |
| 6 | **المؤثرات:** VFX_Bundle، PostApocalypticCity/Particles، FactoryDistrict Effects، MegaMagic FlameBlast، 3DPlatformer Niagara | 17 مسار C++ في 10 ملفات + 3 سطور طبخ + 22 سكربت Tools |
| 7 | **حزم الحركات** (هياكل + مسارات): MC_Sample، MC_GrabLoot، MC_FixBuild، MotoInteractionAnims، 200+_Camp، BoxingAttacks، AnimationsLibrary4، 3DPlatformer، AbandonedCars driving | C++ (`SurvivalCharacter`, `SurvivalStory` قائمة جذور البحث بالاسم، `SurvivalStoryNPC`, `SurvivalShopkeeper`, `SurvivalSparBrain`)؛ سطور الطبخ؛ `anim_pack_skeletons.py`, `npc_pack_skeletons.py`, `retarget_talk.py`, `tripo_*.py`؛ الهياكل مع حركاتها في نفس الجلسة |
| 8 | **الشخصيات والـNPC:** CasualPackV1/V2، BusinessPack، SafetyAndServicePack (ثم دمج CC_Shaders بـ Replace References لا بالنقل)، Survival_Bundle، F_MegaBundle (المستخدم)، YI_ModularZombies، ZombieMegaBundle، ForestAnimals | `SurvivalShopkeeper.cpp/.h` (PackLooks، PresetRoot، الوقوف)، `SurvivalGuardBrain` (AK)، `SurvivalZombie.cpp` (جذور + `SKM_Zombie_%s_UE5`)، `SurvivalHitFlinch`، `SurvivalAnimal.cpp` + `Quests.txt` و Docs/Story؛ سطور الطبخ؛ سكربتات السينمائيات |
| 9 | **البيئة الثقيلة** (عشرات آلاف سطور Tools): Fishermans_Cabin، Fantastic_Dungeon_Pack، TreatmentStation، Docks، LookoutTower، Ruined_Modern_Buildings، AssetsvilleTown، PostABundle، PostApocalypticCity، Downtown_West، ModernCityBundle، CityBuildingsMP، ResidentialHouses، FactoryDistrictBundle، UltraDynamicSky، Adventure_Pack | سكربت إعادة كتابة لـ `Tools/WorldGen/places_*.txt` و`data/*_layout.txt` و`.ps1` (متغيرات بادئة مثل `$Kit`, `$IP`, `$Docks`, `PAB`)؛ C++ ConstructorHelpers (`SurvivalStorage`, `SurvivalPurifier`) - خطأ فيها يكسر تحميل الوحدة؛ `SurvivalFurnish.cpp`, `SurvivalNatureBake.cpp`؛ نقل كل مبنى كوحدة كاملة |
| 10 | **Characters (مانيكان Lyra)** | ~10 مسارات C++ + سطرا طبخ + ~9 سكربتات + 62 هيكلا متوافقا؛ CoreRedirects لـ `/Game/Characters/Heroes/Mannequin` |
| 11 | **Brushify/Materials/Landscape + LayerInfos** | مع تحميل Map_World كاملة؛ 64 proxy أرض؛ `landscape_snow.py`؛ خطر الطبقات السوداء كما في 10-17 |
| 12 | **Survival** (آخر شيء، مجلد فرعي بعد مجلد) | أولا جمع ثوابت المسارات في C++ في ملف واحد (247 مسارا في 60 ملفا)؛ `MapsToCook`, `GameDefaultMap`, سطر طبخ لكل مجلد جديد يُحمَّل بالمسار (Audio/Voice، Items/Guns عبر `GetAssetsByPath`، Animations/Story+Cinematic)؛ 215 سكربت Tools. **بديل مقبول:** إبقاء `/Game/Survival` جذرا خاصا للعبة وترتيب داخله فقط |
| 12a ✔ | **2026-12-20 المالك اختار البديل:** `/Game/Survival` يبقى جذر اللعبة. `Survival/Assets` ← `Survival/Items/Meshes` (أصوات الأسلحة ← `Survival/Audio/SFX/WeaponPack`)؛ أرشفة `Levels`, `Demo`, `Map2`, `Map_Survival` | `move_stage12a_items.txt`؛ إعادة حفظ ممثلي `SurvivalPickup` فقط |
| 12b ✔ | `Survival/Plant` ← `Survival/World/PurifierPlant`؛ `Props/Bow` ← `Items/Meshes/Bow`؛ `Props/Ladder` ← `World/Climbing/Ladder`. `Nature` و`Tripo` يبقيان كما هما (أدوات Tripo كلها تبني `/Game/Survival/Tripo/<Name>/SM_<Name>`) | `move_stage12b_survival.txt`؛ إعادة حفظ ممثلي `SurvivalPurifier` فقط |

لا تُنقل: `MetaHumans`، `Story`، `__ExternalActors__`، `__ExternalObjects__`، `Developers`، `Collections`. ويمكن ترك `Vehicles/VOL1_SmallRides` كما هو.

---

## 6. تحفظات مهمة

1. **"غير مستخدم" يعني "لم يُطبخ في النسخة 1216 (2026-12-16)".** أي شيء أضيف أو وُضع في العالم بعد ذلك لا يظهر هنا.
2. **الطبخ الدائم يضخّم "المستخدم":** المجلدات في `DirectoriesToAlwaysCook` تُطبخ كلها حتى لو استُعمل منها القليل (أوضح مثال: Ultimate SFX 3.8 GB، حزمتا الموسيقى، `/Game/Survival` كله، `Survival_Bundle/Mesh`). العكس صحيح أيضا: أشياء يحمّلها الكود بالمسار خارج هذه المجلدات لم تُطبخ (الأخطاء في القسم 1).
3. **احتياجات المحرر فقط:** غير المطبوخ قد يكون ضروريا في المحرر ولم يُعتبر خردة: مصادر الأرض والطبقات، مصادر MetaHuman (`MHC_Dwight`, `MHC_Eva`) وأصول الخزانة، مصادر السينمائيات وBlender (Romantic، Camp، GreetTalk، Conversations)، خرائط العرض التي تُفرغ منها التخطيطات (CityBuildingsMP Demonstration، ResidentialHouses، TreatmentStation، Lab، FactoryDistrict)، المواد الأم لكل نسخ المواد المطبوخة، مجسمات المعاينة للهياكل، House BPs التي تُسطّح عند الـbake، ومجسمات تضعها سكربتات Tools عند إعادة التوليد.
4. **`__ExternalActors__` (1.9 GB)** ظهرت "مستخدمة" في البيانات لأن ممثلي WP يُدمجون في خلايا عند الطبخ؛ لا تُعامل كحزم عادية.
5. الأحجام تقريبية: بعض سطور المرشحين تتداخل، والمجاميع الصافية محسوبة مع حد أقصى = غير المستخدم لكل مجلد (`totals` في JSON).
6. الأحجام المقترحة "غير المتحقق منها" (القسم 4.3) تقديرات من التصنيف وتحتاج فحصا في المحرر.
7. لا شيء من هذا يحتاج شراء؛ الأرشيف يحتاج مساحة على القرص الخارجي تقارب 130 GB إذا أُرشف كل شيء.
