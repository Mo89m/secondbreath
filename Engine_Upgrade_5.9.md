# خطة ترقية المحرك إلى Unreal Engine 5.9 — Second Breath

> **قديم (26 ديسمبر 2026):** الخطة تنفّذت، والمشروع على 5.9 من 19 ديسمبر (`Engine_Upgrade_5.9_Log.md`). فحوص الأونلاين والشاشة المقسومة واختيار الشخصية هنا انلغت: اللعبة فردية بإريك (`Story/01_Canon.md`). يبقى للتاريخ.

> **18 ديسمبر 2026 · Alexander Voss (Technical Director).** الحالة: **خطة فقط**. لم يتغيّر أي ملف في اللعبة. التنفيذ يحتاج موافقة منفصلة من المالك.
> وثائق قريبة: `TDD.md` (البناء والاختبار)، `Version_Control.md` (Git + LFS على `G:\GitStore\Game.git`)، `Master_Plan.md` (المرحلتان A و B)، `QA_Playtest_Plan.md`، `Online_Test_M02.md`، `Playtest/Exe_1216.md`.
> أعدت استعمال: `Tools/package_build.ps1` و`Tools/Story/check_story.py` وكلمات التطوير (`SurvivalDevStart.txt`)، ولم أنشئ نسخاً بديلة عنها.

---

## 0. الخلاصة

| | |
|---|---|
| **هل صدر 5.9؟** | نعم، **5.9.0 صدر في 10 ديسمبر 2026**. لم يصدر 5.9.1 بعد، لكن إعلان Epic يذكره كإصلاح قادم ("Fix in 5.9.1"). |
| **التوصية** | الترقية **مقبولة تقنياً ولا تحتاج إعادة كتابة**: الكود (66,790 سطر C++) لا يستعمل أي API ذكرت ملاحظات الإصدار أنها حُذفت. **لكن لا نبدأها الآن.** نبدأ في نافذة **4–8 يناير 2027**، بعد تحقق 3 شروط: (1) شرط إنهاء المرحلة A، (2) صدور **5.9.1**، (3) توفّر ≥ 120 GB فارغة على `C:`. |
| **العوائق الصلبة** | **(أ) القرص:** على `C:` تبقى **49 GB فقط** (98% ممتلئ)، والمحرك الجديد مع ذاكرة الـshaders (DDC/Zen) يحتاج أكثر من ذلك. **(ب) `Plugins/RLPlugin`:** إضافة Reallusion «CC Auto Setup 2.03»، وهي DLL مبنية لـ5.8.0 وتابعة لأداة مستبعدة (Character Creator). الحل أن نطفئها في فرع 5.9. |
| **أكبر المخاطر** | MetaHuman Character (Beta، وعليه إريك وميا ووجوههما)، وأداء Lumen HWRT (المنتدى يبلّغ عن بطء في الـray tracing مقارنة بـ5.8)، وأكواد IK Retargeter في `SurvivalEditor`، والإضافات التجريبية (MCP/Terminal/EditorToolset). |
| **الجهد** | 4–6 أيام عمل، مع جلسة لعب بشرية للتحقق في نهايتها. |
| **الرجوع** | الوسم `pre-5.9` + الفرع `engine/5.9`، ونسخة من الحفظ والإعدادات، وخرج النسخة 1216 على `D:\SecondBreath\Build` يبقى كما هو. الرجوع يأخذ أقل من ساعة. |

---

## 1. جرد المشروع اليوم (قراءة فقط، 18 ديسمبر)

| البند | القيمة الحالية | المصدر |
|---|---|---|
| المحرك | **5.8.4** (CL 58902052)، Launcher build | `UE_5.8/Engine/Build/Build.version` |
| `EngineAssociation` | `"5.8"` | `Game.uproject` |
| الوحدات | `Game` (Runtime) + `SurvivalEditor` (Editor) | `Game.uproject` |
| إعدادات البناء | `BuildSettingsVersion.Latest`، `EngineIncludeOrderVersion.Latest`، `bUseUnity = false` | `Game.Target.cs`، `GameEditor.Target.cs`، `Game.Build.cs` |
| المترجم | VS 2022، MSVC **14.44.35207**، Windows SDK **10.0.26100.0** | `UnrealBuildTool/Log.txt` |
| Python المحرك | **3.11.8**، و135 سكربتاً فيها `import unreal` | `Tools/**` |
| الرسوم | DX12 SM6، Lumen GI + Reflections، `r.RayTracing=True` (HWRT في Epic/Cine فقط، وSWRT في High وما دون)، VSM، Substrate، Nanite (للنباتات)، Mesh Distance Fields | `DefaultEngine.ini`، `DefaultScalability.ini` |
| العالم | `Map_World` بنظام World Partition (4×4 كم) + طبقات HLOD (غير مبنية)، `Map_MainMenu`، `Map_Survival` | `Content/Survival/Maps` |
| الشبكة | OSS v1: `OnlineSubsystemSteam` + `SteamSocketsNetDriver` (والبديل `IpNetDriver`)، Steamworks **v164**، `SteamDevAppId=480`، بدون Iris | `DefaultEngine.ini` |
| الشاشة المقسومة | `USurvivalViewportClient::LayoutPlayers` (صندوقان 16:9) + حماية من كراش الشعر الخاص بـ5.8 | `Source/Game/UI/SurvivalViewportClient.cpp:15-50` |
| إضافات المحرك المفعّلة | ModelingToolsEditorMode، **ModelContextProtocol** (تجريبية)، **Terminal** (تجريبية)، **EditorToolset** (تجريبية)، GPULightmass، **Soundscape** (Beta)، **MetaHumanCharacter** (Beta)، **MetaHumanGenerator** (تجريبية)، AudioModulation، ChaosVehiclesPlugin، OnlineSubsystem(+Utils/Steam)، SteamSockets، MovieRenderPipeline | `Game.uproject` + ملفات `.uplugin` في المحرك |
| إضافات المشروع | **`RLPlugin`** 2.03، `"EngineVersion": "5.8.0"`، DLL جاهزة + Source، Editor-only | `Plugins/RLPlugin` |
| حزم المحتوى | نحو 70 حزمة (Brushify، UDW/EasyRain/EasySnow، AbandonedCars، CityBuildingsMP…)، كلها محتوى بلا كود | `Content/` |
| مسارات مكتوبة بيد لـ`UE_5.8` | **9 ملفات** (القائمة في §6 الخطوة 5) | `Tools/**` |
| القرص | `C:` بقي فيه **49 GB** من 1.9 TB · `D:` (HDD) بقي فيه 651 GB · `G:` (GitStore) بقي فيه 1.1 TB | `df -h` |
| آخر خرج للعبة | النسخة 1216، **38 GB**، على `D:\SecondBreath\Build` | `Playtest/Exe_1216.md` |

---

## 2. ما تغيّر في 5.9 ويخصّنا

قرأت ملاحظات الإصدار الرسمية وإعلان المنتدى. البنود المعلَّمة **[ملخّص]** جاءت ملخّصة ولم أقرأ نصها الحرفي، ويجب التأكد منها عند التنفيذ.

| المجال | التغيير في 5.9 | يمسّنا؟ |
|---|---|---|
| المترجم | الموصى به VS 2026 / MSVC 14.50. **الحد الأدنى: VS 2022 17.14 و MSVC 14.38**. الـSDK الافتراضي 10.0.26100.0 | **لا**: الموجود 14.44 و 26100. لا داعي لتثبيت شيء. |
| Python | 3.13.17 بدل 3.11 **[ملخّص، متعارض مع مصدر آخر]** | ضعيف: فحصت 222 سكربتاً ولم أجد فيها أي وحدة حُذفت في 3.13 (`imghdr`، `cgi`، `distutils`…). `numpy` موجود في سكربتات Blender فقط. |
| C++ | حذف كتل include-order القديمة؛ `TEnumAsByte` لا يقبل إلا enums غير المحصورة (unscoped)؛ إهمال `TIsArray*`؛ استعمال `UE_VERSION_*` بدل `ENGINE_*_VERSION` **[ملخّص]** | الكود لا يستعمل أياً منها (عدد الاستعمالات 0). المتوقع أخطاء «include ناقص» فقط، بسبب `IncludeOrderVersion.Latest`. |
| Ray Tracing | إلزامية inline RT (DXR 1.1). حذف `LumenMinimal`. **`r.Lumen.HardwareRayTracing` صار المفتاح الوحيد** وأُزيلت cvars الـHWRT الخاصة بكل جزء من Lumen. ميزات RT القديمة (Shadows/AO/Translucency/Skylight) صارت خلف `.Supported` وكلها مطفأة افتراضياً | **مناسب لنا**: لا نستعمل غير `r.Lumen.HardwareRayTracing` (في `DefaultScalability.ini:35,38`). بطاقات RTX 3060/3090 تدعم DXR 1.1. |
| MegaLights | `r.MegaLights.MinSampleWeight` ← `r.LightCulling.MinSampleWeight`، و`…LightAttenuationFalloff` كذلك | لا نستعمل MegaLights. |
| VSM | Stochastic PCSS للشمس في Shadow Quality Low/Medium. cvars جديدة: `r.Shadow.Virtual.ProjectionResolutionScale` و`r.Shadow.Virtual.AsyncProjection` | **يمسّ الأداء والشكل في Low/Medium**، أي الفئة التي سيلعب عليها أغلب أصحاب 3060. |
| Nanite | إعادة كتابة الـculling | فرصة: عنق الزجاجة عندنا في الغابة هو Nanite VSM raster وcull (انظر §4). |
| Post | إعداد جديد اسمه «Tone Curve» في Project Settings. الـvolumes والكاميرات تأخذ Project Default. «Existing content keeps Filmic» | نثبّت Filmic يدوياً حتى لا يتغيّر شكل اللعبة. |
| Chaos | إصلاح «ghost collision» في triangle meshes. يُطفأ بـ`p.Chaos.MeshContactGenerator.GuaranteeEdgeContactClassification 0` | قد يتغيّر إحساس السيارات والمشي على meshes من Tripo (86 mesh تصلّحت تصادماتها في 7 ديسمبر). |
| Chaos Vehicles | لم تُذكر | نختبر بـ`drivetest`. |
| الشبكة | cvar جديد `net.SupportsListenServers`، وتغييرات في `QueuedActorChannel` و`NetRootObjectFactory` **[ملخّص]**. لا ذكر لوضع Iris الافتراضي | نستضيف listen server، فيجب التأكد أن القيمة = 1. |
| OSS / Steam | لا تغيير في OSS v1. Steamworks **1.64** | نفس نسخة 5.8 (`Steamv164`). خطر ضعيف. |
| Animation | UAF (تجريبي): Motion Matching وChooser وState Tree وMontages أعيد بناؤها. دعم RigLogic لوجوه MetaHuman. `Sequencer.AnimMixer.UseAnimOps` (مطفأ افتراضياً) | لا نستعمل UAF. الوجه (`USurvivalFaceAnimInstance` + `FAnimNode_CopyPoseFromMesh`) يُختبر بالعين. |
| MetaHuman | تغييرات في MetaHuman Animator (`RTG_SMPLFN_MH`). **لا ذكر لـMetaHumanCharacter/Generator** | الإضافة Beta، وهذا يعني أن أصول إريك وميا قد تحتاج «Assemble» من جديد. |
| Sequencer | خصائص الـtracks ترفض الربط بنوع لا يطابق. لم يعد يعيد التقييم عند Undo **[ملخّص]** | مشاهد القصة تُبنى بالسكربت (`Tools/Cinematics`)، فنعيد البناء ونراقب السجل. |
| World Partition | لا upgrade notes. فقط cvar `MovieScene.DataLayer.SkipFlushDuringLevelStreamingUpdate` وإصلاحات في Data Layers | خطر ضعيف، لكن الطبخ الكامل إلزامي. |
| Common UI | توجيه Enhanced Input حسب الـactivatable widgets | لا نستعمل CommonUI (عدد الاستعمالات 0). |
| MCP / المحرر | «Unreal MCP launches automatically with the editor». نقل transport stdio إلى MCP Client Toolset. `WidgetFinderToolset` صار `UWidgetFinderSubsystem`. أُضيف Unreal Assistant | قد يتغيّر اتصال Claude Code (`.mcp.json` ← `http://127.0.0.1:8000/mcp`). |
| Movie Render | تذكر الملاحظات «Movie Render Graph» فقط | نتأكد أن `MovieRenderPipeline` يفتح (يعتمد عليه skill `game-video`). |
| DDC | حذف file-system cache redirection و`DDC.MountPak` | لا نستعملها. |
| المشاكل المعروفة | Launcher أقدم من **0.132.0** يثبّت Core Components فقط، والحل تفعيل «Engine Source» و«Templates & Feature Packs». بلاغات في المنتدى (غير رسمية): بطء RT مقارنة بـ5.8، وظلال أوراق مكسورة | يمسّنا: الغابة كلها أوراق، وEpic/Cine يستعملان HWRT. |

---

## 3. جدول التأثير (نظام ← خطر ← جهد ← اختبار)

الخطر: 🔴 عالٍ · 🟠 متوسط · 🟢 ضعيف. الجهد: S أقل من نصف يوم · M يوم · L أكثر من يوم.

| # | النظام / الإضافة | ما عندنا (ملف) | ما يتغيّر | خطر | جهد | الاختبار ومتى نعتبره «خالصاً» |
|---|---|---|---|---|---|---|
| 1 | **مساحة القرص** | `C:` بقي فيه 49 GB، وZen DDC كان 91 GB على `C:` في نوفمبر | محرك جديد (≈ 60 GB، تقدير) + DDC وshaders جديدة بالكامل (≈ 40–60 GB) | 🔴 | S | ≥ 120 GB فارغة على `C:` **قبل** التثبيت. |
| 2 | **`RLPlugin`** (Reallusion CC Auto Setup) | `Plugins/RLPlugin`، DLL لـ5.8.0 | لن يُحمَّل (عدم تطابق النسخة) وسيطلب المحرر بناءه. الأداة مستبعدة من المالك | 🔴 | S | نطفئه بـ`{"Name":"RLPlugin","Enabled":false}`. الإضافة `CanContainContent:false` وEditor-only، فلا تشير إليها أي أصول. مواد `Content/CC_Shaders` أصول عادية. يُعتبر خالصاً إذا انتهى الطبخ الكامل بلا أي `/RLPlugin/` في السجل. |
| 3 | **MetaHumanCharacter** (Beta) + **MetaHumanGenerator** (تجريبية) | إريك (Dwight) وميا (Eva)، الملابس (`mia_outfit.py`، `eric_outfit.py`، `eric_bomber.py`)، الشعر Groom، `IsHeroGear`، `bFollowWearerBones` | إضافات Beta قد تغيّر نسخة الأصول، وRigLogic تغيّر في UAF | 🔴 | M–L | استوديو اختيار الشخصية + `selectwear` + وجه بكلمات التطوير (`npcface=`) + مشهد C12 على السطح + ملابس إريك 6A. نقارن الصور بصور 5.8. نبحث في السجل عن ensure `BoneVisibilityStates` (موجود في 5.8). |
| 4 | **Lumen HWRT + الأداء** | HWRT في Epic/Cine فقط | بلاغات عن بطء RT. إلزامية inline RT | 🟠 | M | `perf_compare.ps1` (§4): الفرق ≤ 5% في High وEpic. |
| 5 | **IK Rig / Retargeter (C++ editor)** | `Source/SurvivalEditor/SurvivalEditorModule.cpp` (`UIKRetargeterController`، `RunIKRigOp`، `IKRetargetBatchOperation`، `IKRigAutoCharacterizer`) | الملاحظات لا تذكر الـRetargeter، لكن هذا الـAPI تغيّر في كل نسخة منذ 5.4 | 🟠 | M | يبني `GameEditor` بلا أخطاء، ثم retarget تجريبي لمقطع واحد بالأداة نفسها. إذا انكسر نحميه بـ`#if UE_VERSION_NEWER_THAN(5, 8, 99)`. **لا يمنع بناء اللعبة** لأنه Editor فقط. |
| 6 | **الإضافات التجريبية** ModelContextProtocol / Terminal / EditorToolset | `Game.uproject` (Editor فقط) | MCP صار يشتغل تلقائياً، وأسماء toolsets تغيّرت | 🟠 | S | المحرر يفتح بلا «plugin missing». نتأكد أن Claude Code يتصل بـ`unreal-mcp`. إذا تغيّر المنفذ نعدّل `.mcp.json`. الإضافة التي لم تعد موجودة نحذف سطرها. |
| 7 | **الشاشة المقسومة** | `SurvivalViewportClient.cpp:20` حماية لكراش `InternalRenderSimpleLightsForHair` (خاص بـ5.8) | قد يكون انصلح وقد يكون لا | 🟠 | S | نُبقي الحماية. نختبر JM1 بشاشة مقسومة 10 دقائق مع إطلاق نار قرب شعر ميا. إزالة الحماية قرار لاحق وليست جزءاً من الترقية. |
| 8 | **الأونلاين (Steam)** | `SurvivalSessions.cpp` (OSS v1: CreateSession/Invite/Join)، SteamSockets | لا تغيير معلن في OSS. `net.SupportsListenServers` جديد | 🟠 | S | `net.SupportsListenServers` = 1 في الـconsole. جلسة على جهازين ≥ 30 دقيقة حسب `Online_Test_M02.md` (Host ← Invite ← Join ← حفظ ← خروج). |
| 9 | **Chaos + السيارات** | `SurvivalVehicle.cpp`، `SurvivalRide.cpp` (ChaosVehicles)، تصادمات Tripo | إصلاح ghost collision | 🟠 | S | `drivetest carzombies` (المتوقع: موت الرمادي بضربتين على 27–44 كم/س كما في 5.8) + قيادة على جسر النهر. إذا تغيّر الإحساس: `p.Chaos.MeshContactGenerator.GuaranteeEdgeContactClassification=0` في `[SystemSettings]`. |
| 10 | **الـinclude والبناء** | `Latest` في الـTargets، `bUseUnity=false` | حذف كتل include-order | 🟠 | S–M | `Game` و`GameEditor` يُبنيان بلا أخطاء. نضيف include صريحاً لكل خطأ، ولا نثبّت نسخة include قديمة إلا كحل مؤقت ليوم واحد. |
| 11 | **مشاهد القصة (Sequencer)** | `Tools/Cinematics` تبني Level Sequences بالسكربت | رفض الربط بنوع لا يطابق | 🟠 | S | نعيد بناء C12 وC15 بالسكربت. صفر «refuse to bind» في السجل. |
| 12 | **استيراد Blender و Tripo** | `Tools/Imports/*.py` (`AssetImportTask`)، `Tools/Anim` | Interchange/FBX لم يُذكر | 🟠 | S | نستورد مقطعاً واحداً من Blender (مثلاً `AS_LiftDoor`) وGLB واحداً من Tripo بالسكربتات الحالية. |
| 13 | **الشكل العام (Tone Curve، VSM PCSS)** | UDW/UDS، post volumes | الافتراضي صار Project Default | 🟢–🟠 | S | Project Settings ← Rendering ← Default Settings ← **Tone Curve = Filmic**. نعيد التقاط صور Steam العشر (كلمة `orbit=`) ونقارنها بصور 5.8 جنباً إلى جنب. |
| 14 | **World Partition / Streaming** | `Map_World` + `USurvivalPreloadSubsystem` + `flatten` | لا upgrade notes | 🟢 | S | `near` بعد 20 ثانية في الملاذ. `drive=60 speed=1500`: إطارات > 50 ms ≤ عددها في 5.8 (1 في الملاذ وغرباً، و0 في المدينة). |
| 15 | **شاشة التحميل** | `SurvivalLoadingScreen` (MoviePlayer) | لم يُذكر | 🟢 | S | تظهر 0–100 والصور في New Game وContinue. |
| 16 | **الصوت** | AudioModulation، Soundscape (Beta)، `USurvivalAmbienceSubsystem` | لم يُذكر | 🟢 | S | جو الغابة والنهر، خفض الموسيقى (duck) عند الحوار، صيحات الرماديين. |
| 17 | **Python المحرر** | 135 سكربتاً + `check_story.py` | 3.13 **[ملخّص]** | 🟢 | S | `check_story.py` يعطي 0 سطر `!!` ونفس الأعداد: 93 مهمة (31 + 62)، 1261 سطر حوار، 767 `DA_Item_*`. |
| 18 | **المسارات المكتوبة بيد** | 9 ملفات فيها `UE_5.8` | — | 🟢 | S | سكربت `set_engine_version.py` (§6 الخطوة 5)، ثم بحث يعطي 0 نتيجة. |
| 19 | **الحفظ** | `Saved/SaveGames/SurvivalWorld.sav` + Checkpoint + Older1/2 | حفظ 5.9 قد لا يقرأه exe 5.8 | 🟢 | S | نسخة احتياطية قبل البدء (§6 الخطوة 2). Continue في 5.9 على حفظ 5.8. |
| 20 | **حزم المحتوى (Fab)** | نحو 70 حزمة، وبعض الـBP فيها tick | لا كود | 🟢 | S | `CompileAllBlueprints` بلا أخطاء جديدة. |
| 21 | **Movie Render Pipeline** | لتصوير الفيديوهات | لم يُذكر بالاسم | 🟢 | S | Render لمقطع 5 ثوانٍ. |

---

## 4. مخاطر الأداء (W-02) والحجم (W-01)

**خط الأساس (5.8، خرج Development، RTX 3090، 1080p، المرجع ملاحظات 9 و24 نوفمبر):**

| المكان | High + Auto (fps / gpu ms) | Epic (fps) |
|---|---|---|
| الغابة | 80 / 11.2 | 46 |
| المزرعة | 85 / 9.7 | 58 |
| وسط المدينة | 93 / 7.6 | 82 |
| الملاذ | 85 / 9.0 | — |
| التحميل (NVMe) | Continue 14.7 ث · New Game 15.6 ث · نحو 125 PSO miss خلف شاشات التحميل | |
| الحجم | **38 GB** (هدف W-01: أقل من 18) | |

**تقدير 3060:** نصف 3090 تقريباً، أي الغابة في High ≈ 45 fps. هذا قبل 5.9، وفيه أصلاً عجز عن هدف 60.

**ما قد يتغيّر في 5.9:**
1. **HWRT في Epic/Cine:** بلاغات البطء ← الخطر الأكبر على Epic. High لا يتأثر لأن HWRT فيه مطفأ.
2. **VSM Stochastic PCSS في Low/Medium:** كلفة جديدة على ظلال الشمس في الإعدادات التي سيختارها أصحاب 3060. لذلك نقيس Medium أيضاً.
3. **Nanite culling الجديد:** قد يحسّن الغابة، لأن عنق الزجاجة فيها هو Nanite VSM SW raster (≈ 3.1 ms) ومرور نسخ الأشجار والعشب على الـclipmap.
4. **الطبخ الكامل:** shaders جديدة كلها. الـPSO misses يجب أن تبقى خلف شاشات التحميل.
5. **الحجم:** shader maps ومكتبات جديدة. لا نتوقع تغيّراً كبيراً.

**حدود القبول (نفس الجهاز، نفس الأماكن، نفس الكلمات، الخرجان طبخ كامل):**
- High: لا هبوط أكثر من **5%** في أي مكان. الهبوط بين 5 و10% يحتاج تحقيقاً، وأكثر من **10% = شرط رجوع**.
- Epic: الهبوط حتى 10% مقبول إذا عوّضه High.
- لا إطارات > 50 ms أكثر من 5.8 في `drive=60`.
- الحجم ≤ **40 GB** (+5%). أكثر من 42 GB يحتاج تحقيقاً قبل الدمج.
- التحميل: الفرق ≤ +2 ثانية في New Game وContinue.

---

## 5. شروط البدء والتوقيت

| الشرط | الحالة 18 ديسمبر |
|---|---|
| شرط إنهاء المرحلة A: القصة تنلعب كاملة مرة بلا softlock + الأونلاين ساعة | **غير محقق**. `Exe_1216.md` فيه بنود مفتوحة (منها «Continue يفتح بلا كراش؟»). |
| صدور 5.9.1 | **لم يصدر** |
| ≥ 120 GB فارغة على `C:` | **لا** (49 GB) |
| دفعة الأصوات الإنكليزية (بعد تجديد ElevenLabs في 27 ديسمبر) مستوردة | لم تبدأ. نستوردها على 5.8 قبل الترقية حتى لا نغيّر محركين في نفس الأسبوع. |
| شجرة العمل نظيفة ومحفوظة في commit على `main` | يُفحص عند البدء |

**النافذة:** الاثنين **4 يناير 2027 – الجمعة 8 يناير 2027** (أول المرحلة B). إذا لم يصدر 5.9.1 بحلول 4 يناير، تتأجل النافذة أسبوعاً بعد صدوره. **تصوير التريلر** (المرحلة B) يكون **بعد** الدمج، حتى تطابق اللقطات المحرك الذي سنطلق عليه.

**لماذا لا نبدأ الآن:** الترقية تُبطل النسخة 1216 كمرجع لجلسات الاختبار، وتخلط أخطاء المحرك بأخطاء اللعبة في أهم أسبوع للمرحلة A، ولا توجد مساحة على `C:`.

---

## 6. خطوات الترحيل بالترتيب

> كل خطوة لها **شرط نجاح**. إذا فشلت خطوة نتوقف ونرجع لجدول §7.

**اليوم 0: التحضير على 5.8**
1. **خط أساس جديد على النسخة 1216** (نفس اليوم ونفس الجهاز):
   `.\Tools\Engine\perf_compare.ps1 -Exe D:\SecondBreath\Build\Windows\Game.exe -Tag 58`
   ثم نشغّل `check_story.py` بـPython 5.8 ونحفظ `Saved/story_report.txt` باسم `Saved/story_report_58.txt`.
   صور Steam العشر الحالية هي مرجع الشكل.
   ✅ ملف `Saved/Logs/Upgrade59/perf_58.txt` فيه 6 أسطر `fps avg`.
2. **المساحة:** المالك يزيل نسخ المحرك القديمة من Epic Launcher (Library ← UE 5.3/5.4/5.5/5.6/5.7 ← Uninstall). المشروع لا يستعمل غير 5.8. `UE_5.0` بقاياه 60 MB فقط. ✅ `C:` ≥ 120 GB فارغة.
3. **التثبيت:** Launcher ≥ 0.132.0 ← UE **5.9.1** على `C:\Program Files\Epic Games\UE_5.9`، مع تفعيل: Core + **Engine Source** + **Templates & Feature Packs** + **Editor symbols for debugging** (لمكدّسات الكراش، ويمكن إزالته بعد الدمج). ✅ يوجد `UE_5.9\Engine\Build\Build.version` وفيه `"MinorVersion": 9`.

**اليوم 1: النسخ الاحتياطية والفرع والتحويل**

4. **النسخ والوسم والفرع:** نسكّر المحرر، و`G:` مركّب.
   `.\Tools\Engine\upgrade_59_prepare.ps1`
   ✅ الوسم `pre-5.9` موجود، والفرع الحالي `engine/5.9`، و`Saved/SaveBackup/pre_engine59_<MMDD>` فيه SaveGames وConfig.
5. **تعديلات المشروع (commit واحد):**
   `python -I Tools/Engine/set_engine_version.py 5.8 5.9`
   السكربت يغيّر `EngineAssociation` إلى `"5.9"`، ويطفئ `RLPlugin`، ويستبدل `UE_5.8` بـ`UE_5.9` في هذه الملفات التسعة:
   `Tools/Anim/audit_batches.py`، `Tools/Anim/audit_live.py`، `Tools/Anim/carry_audit.py`، `Tools/Face/make_face_clips.sh`، `Tools/Music/import_music.ps1`، `Tools/package_build.ps1`، `Tools/Story/check_story.py`، `Tools/Video/menu_capture.ps1`، `Tools/Voice/import_voice.ps1`.
   يحافظ السكربت على نهايات الأسطر CRLF، لأن `sed -i` يكسرها.
   ✅ `git grep -n "UE_5\.8" -- Tools Source Config` يعطي 0 نتيجة.
6. **البناء:**
   `.\Tools\Engine\upgrade_59_build.ps1`
   يمسح `Binaries` و`Intermediate` (8.1 GB، وتُعاد تلقائياً)، ثم يبني `GameEditor` و`Game` (Development)، ثم `CompileAllBlueprints`، ثم `check_story.py`.
   نصلّح أخطاء البناء بالترتيب: include ناقص ← IK Retargeter (#5) ← أي API آخر. كل إصلاح commit صغير على الفرع.
   ✅ البناءان بـ`EXIT 0`، و`check_story` بـ0 سطر `!!` وبنفس الأعداد (93 مهمة، 1261 سطر حوار، 767؛ خط الأساس على 5.8 في `Saved/story_report_58.txt` بتاريخ 18 ديسمبر).

**اليوم 2: المحرر والمحتوى**

7. **أول فتح للمحرر:** نتوقع تجميع shaders لساعات. نتركه حتى ينتهي.
   - Plugins: لا رسائل «missing / incompatible». الإضافة التجريبية التي اختفت نحذف سطرها من `Game.uproject`.
   - Project Settings ← Rendering ← Default Settings ← **Tone Curve = Filmic**.
   - Console: `net.SupportsListenServers` يجب أن تكون قيمته **1**.
   - Claude Code يتصل بـ`unreal-mcp`. إذا تغيّر المنفذ نعدّل `.mcp.json`.
   - **ممنوع `ResavePackages` على كل المحتوى.** أي أصل لم نغيّره لا يُحفظ، حتى لا يتضخم مخزن LFS (284 GB) بنسخ لا داعي لها.
   ✅ نفتح `Map_MainMenu` و`Map_World` و`Map_Survival` بلا أخطاء في Message Log، ونعمل commit للإعدادات التي غيّرها المحرر في `Config/`.
8. **أدوات المحرر:** retarget لمقطع واحد (#5)، استيراد مقطع Blender + GLB من Tripo (#12)، إعادة بناء C12 وC15 (#11)، render لـ5 ثوانٍ بـMovie Render (#21). ✅ كل منها بلا أخطاء.

**اليوم 3: PIE والشاشة المقسومة**

9. **جولة PIE بكلمات التطوير** (نفس جداول الاختبار في `QA_Playtest_Plan.md` §6): بداية القصة + اختيار الشخصية + `selectwear`، قتال يدوي وسلاح ناري وقوس، `drivetest carzombies`، سباحة وقارب، تسلق + `ropeup`، بناء وصناعة، الطقس واليوم والليل، `npcface=` ووجه إريك وميا مع الترجمة، مشهد C12، شاشة التحميل.
   ✅ لا كراش، ولا softlock، ولا ensure جديد مقارنة بسجل 5.8.
10. **الشاشة المقسومة:** يد التحكم X تضيف اللاعب الثاني، ثم JM1 لـ10 دقائق مع إطلاق نار قرب شعر ميا، والوضعان جنباً إلى جنب وفوق/تحت. ✅ لا assert، والصندوقان 16:9.

**اليوم 4: الطبخ والقياس**

11. **طبخ كامل** في مجلد منفصل حتى تبقى النسخة 1216 سليمة:
    `.\Tools\package_build.ps1 -Full -Stage D:\SecondBreath\Build59`
    بعد `set_engine_version.py` يصير `-Engine` الافتراضي `UE_5.9`، ويذهب الطبخ إلى `D:\SecondBreath\Cooked59\Windows`، فيبقى `Cooked\Windows` لـ5.8 كما هو.
    ✅ `EXIT 0`، وصفر «will use default material»، وصفر `/RLPlugin/`.
12. **القياس:**
    `.\Tools\Engine\perf_compare.ps1 -Exe D:\SecondBreath\Build59\Windows\Game.exe -Tag 59`
    ثم نقارن مع `perf_58.txt` والحجم (`Get-ChildItem -Recurse D:\SecondBreath\Build59 | Measure-Object Length -Sum`).
    ✅ ضمن حدود §4.

**اليوم 5: الأونلاين واللعب البشري والقرار**

13. **أونلاين على جهازين** ≥ 30 دقيقة (`Online_Test_M02.md`): Host ← Invite عبر Steam ← Join ← قتال ← سيارة (راكب) ← حفظ ← خروج ورجوع. ✅ بلا انقطاع ولا اختلاف في الحالة بين الجهازين.
14. **جلسة لعب بشرية للمالك** على خرج 5.9 (ساعة واحدة، الفصل الأول + Continue). الترقية لا تُعتبر «خالصة» قبلها.
15. **القرار:** إذا كان كل شيء ✅ ← `git switch main` ← `git merge --ff-only engine/5.9` ← `git tag -a engine-5.9 -m "UE 5.9.1"`، ثم نحدّث `TDD.md` (المحرك، المترجم، Python)، و`Version_Control.md` (الوسوم)، و`Master_Plan.md`، وملاحظة الأداء. إذا لم يتحقق ذلك ← §7.

### السكربتات

> **18 ديسمبر (Carl Jensen):** السكربتات صارت ملفات في `Tools/Engine/`، ولم يُشغَّل منها إلا `upgrade_59_gates.ps1`. الفروق عن النص تحت: `upgrade_59_gates.ps1` جديد، و`upgrade_59_prepare.ps1` يشغّله أولاً. `upgrade_59_build.ps1` يولّد مشاريع VS 2022، ويبني `Game Shipping` أيضاً، ويكتب `Saved/story_report_59.txt`. `package_build.ps1` يقبل `-Engine` ويطبخ 5.9 في `D:\SecondBreath\Cooked59\Windows`، فلا يُكتب فوق طبخ 5.8. السجل: `Docs/Engine_Upgrade_5.9_Log.md`.

```python
# file: Tools/Engine/set_engine_version.py
"""Moves the project from one engine version to another (Docs/Engine_Upgrade_5.9.md, step 5).
   python -I Tools/Engine/set_engine_version.py 5.8 5.9
Bytes in, bytes out: CRLF files stay CRLF (Git Bash sed -i turns them into LF)."""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
# Every file that names the engine folder (git grep "UE_5\.8" on 2026-12-18).
FILES = [
    "Tools/Anim/audit_batches.py",
    "Tools/Anim/audit_live.py",
    "Tools/Anim/carry_audit.py",
    "Tools/Face/make_face_clips.sh",
    "Tools/Music/import_music.ps1",
    "Tools/package_build.ps1",
    "Tools/Story/check_story.py",
    "Tools/Video/menu_capture.ps1",
    "Tools/Voice/import_voice.ps1",
]


def main(old: str, new: str) -> int:
    for rel in FILES:
        path = ROOT / rel
        data = path.read_bytes()
        count = data.count(f"UE_{old}".encode())
        if count:
            path.write_bytes(data.replace(f"UE_{old}".encode(), f"UE_{new}".encode()))
        print(f"{rel}: {count} path(s)")

    project = ROOT / "Game.uproject"
    data = project.read_bytes()
    newline = b"\r\n" if b"\r\n" in data else b"\n"
    association = f'"EngineAssociation": "{old}"'.encode()
    if association not in data:
        print(f"!! Game.uproject has no {association.decode()}")
        return 1
    data = data.replace(association, f'"EngineAssociation": "{new}"'.encode())
    # RLPlugin (Reallusion CC Auto Setup) is a prebuilt 5.8.0 editor DLL of a tool the studio no longer uses.
    if b'"RLPlugin"' not in data:
        anchor = b'"Plugins": [' + newline
        entry = newline.join([b'\t\t{', b'\t\t\t"Name": "RLPlugin",', b'\t\t\t"Enabled": false', b'\t\t},']) + newline
        data = data.replace(anchor, anchor + entry, 1)
    project.write_bytes(data)
    print(f"Game.uproject: EngineAssociation {new}, RLPlugin off")

    left = [str(p.relative_to(ROOT)) for p in (ROOT / "Tools").rglob("*")
            if p.is_file() and p.suffix in {".py", ".ps1", ".sh", ".bat"} and f"UE_{old}".encode() in p.read_bytes()]
    for rel in left:
        print(f"!! still names UE_{old}: {rel}")
    return 1 if left else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
```

```powershell
# file: Tools/Engine/upgrade_59_prepare.ps1
# Docs/Engine_Upgrade_5.9.md step 4: copies of the saves and settings, tag pre-5.9, branch engine/5.9.
# Run with the editor closed and G: (GitStore) mounted.
$ErrorActionPreference = "Stop"
$Root = "C:\Users\moham\Documents\Unreal Projects\Game"
Set-Location $Root
if (-not (Test-Path "G:\GitStore\Game.git")) { throw "G: is not mounted: Git has no store" }
if (Get-Process UnrealEditor -ErrorAction SilentlyContinue) { throw "Close the editor first (it holds Content files)" }
if (git status --porcelain --untracked-files=no) { throw "Uncommitted changes: commit them on main first" }
if ((git branch --show-current) -ne "main") { throw "Start from main" }

$Backup = "Saved\SaveBackup\pre_engine59_$(Get-Date -Format 'MMdd')"
New-Item -ItemType Directory -Force "$Backup\SaveGames", "$Backup\Config" | Out-Null
Copy-Item "Saved\SaveGames\*" "$Backup\SaveGames" -Recurse
Copy-Item "Saved\Config\*" "$Backup\Config" -Recurse

git tag -a pre-5.9 -m "Last commit on UE 5.8.4 before the 5.9 upgrade"
git switch -c engine/5.9
"backup $Backup | pre-5.9 = $(git rev-parse --short pre-5.9) | on $(git branch --show-current)"
```

```powershell
# file: Tools/Engine/upgrade_59_build.ps1
# Docs/Engine_Upgrade_5.9.md step 6: clean build of editor + game on the new engine, all Blueprints, story check.
param([string]$Engine = "C:\Program Files\Epic Games\UE_5.9")
$Root = "C:\Users\moham\Documents\Unreal Projects\Game"
$Project = "$Root\Game.uproject"
$Logs = "$Root\Saved\Logs\Upgrade59"
New-Item -ItemType Directory -Force $Logs | Out-Null

# 5.8 build products only (come back from a rebuild after a rollback).
foreach ($Dir in "$Root\Binaries", "$Root\Intermediate") { if (Test-Path $Dir) { Remove-Item -Recurse -Force $Dir } }

foreach ($Target in "GameEditor", "Game") {
    & "$Engine\Engine\Build\BatchFiles\Build.bat" $Target Win64 Development "-Project=$Project" -WaitMutex *> "$Logs\build_$Target.log"
    "build $Target EXIT $LASTEXITCODE"
    if ($LASTEXITCODE -ne 0) {
        Select-String -Path "$Logs\build_$Target.log" -Pattern ": error " | Select-Object -First 40 | ForEach-Object { $_.Line }
        exit 1
    }
}
$Deprecated = @(Select-String -Path "$Logs\build_*.log" -Pattern "C4996|is deprecated").Count
"deprecation warnings: $Deprecated (fix after the merge, not blocking)"

& "$Engine\Engine\Binaries\Win64\UnrealEditor-Cmd.exe" $Project -run=CompileAllBlueprints -unattended -nopause -nosplash "-abslog=$Logs\compile_blueprints.log"
"CompileAllBlueprints EXIT $LASTEXITCODE"
Select-String -Path "$Logs\compile_blueprints.log" -Pattern "Error:" | Select-Object -First 30 | ForEach-Object { $_.Line }

& "$Engine\Engine\Binaries\ThirdParty\Python3\Win64\python.exe" -I "$Root\Tools\Story\check_story.py"
"check_story '!!' lines: $(@(Select-String -Path "$Root\Saved\story_report.txt" -Pattern '^!!').Count) (must be 0)"
```

```powershell
# file: Tools/Engine/perf_compare.ps1
# Docs/Engine_Upgrade_5.9.md steps 1 + 12: the same fps runs on the 5.8 exe and the 5.9 exe (packaged Development).
# Each run: new game, first survivor, land on the spot, settings level, 6 s settle, 8 s average ("SurvivalDev: fps avg").
# goto = heightmap metres. Forest 800,3050 and Haven 3150,3370 are the spots of the 2026-11 sweeps; add Farm/Downtown from the M map.
param([Parameter(Mandatory)][string]$Exe, [Parameter(Mandatory)][string]$Tag, [int]$TimeoutSec = 300)
$Runs = @(
    @{ Name = "forest_high";   Words = "goto=800,3050 cmd=scalability_2+r.ScreenPercentage_0" },
    @{ Name = "forest_medium"; Words = "goto=800,3050 cmd=scalability_1+r.ScreenPercentage_0" },
    @{ Name = "forest_epic";   Words = "goto=800,3050 cmd=scalability_3" },
    @{ Name = "haven_high";    Words = "goto=3150,3370 cmd=scalability_2+r.ScreenPercentage_0" },
    @{ Name = "haven_epic";    Words = "goto=3150,3370 cmd=scalability_3" },
    @{ Name = "loading_new";   Words = "loading" }
)
$GameDir = Join-Path (Split-Path $Exe) "Game"
$Out = "C:\Users\moham\Documents\Unreal Projects\Game\Saved\Logs\Upgrade59"
New-Item -ItemType Directory -Force "$GameDir\Saved", $Out | Out-Null
$Summary = "$Out\perf_$Tag.txt"
"$Tag  $Exe  $(Get-Date -Format s)" | Set-Content $Summary
foreach ($Run in $Runs) {
    "menunew pick survivor=0 fps fpswait=6 $($Run.Words)" | Set-Content "$GameDir\Saved\SurvivalDevStart.txt"
    $Log = "$GameDir\Saved\Logs\perf_$($Run.Name).log"
    if (Test-Path $Log) { Remove-Item $Log }
    $Proc = Start-Process $Exe -ArgumentList "-windowed", "-ResX=1920", "-ResY=1080", "-log=perf_$($Run.Name).log" -PassThru
    $Start = Get-Date
    do {
        Start-Sleep -Seconds 5
        $Lines = if (Test-Path $Log) { @(Select-String -Path $Log -Pattern "SurvivalDev: fps avg|SurvivalLoading: stages") } else { @() }
    } while ($Lines.Count -lt 2 -and ((Get-Date) - $Start).TotalSeconds -lt $TimeoutSec)
    Stop-Process -Id $Proc.Id -Force -ErrorAction SilentlyContinue
    Copy-Item $Log "$Out\perf_$($Tag)_$($Run.Name).log" -ErrorAction SilentlyContinue
    # The first "fps avg" is the character select / loading pass; the last one is the spot.
    $Line = if ($Lines.Count) { $Lines[-1].Line } else { "NO RESULT (timeout)" }
    "$($Run.Name): $Line" | Tee-Object -FilePath $Summary -Append
}
Remove-Item "$GameDir\Saved\SurvivalDevStart.txt"
```

---

## 7. خطة الرجوع

**ما يحمينا:**
| الطبقة | ما هي | أين |
|---|---|---|
| الكود والمحتوى | الوسم `pre-5.9` على آخر commit في 5.8، وكل شغل 5.9 على الفرع `engine/5.9` فقط | `G:\GitStore\Game.git` |
| الحفظ والإعدادات | `Saved/SaveBackup/pre_engine59_<MMDD>` (SaveGames + Config) | المشروع |
| آخر خرج يشتغل | النسخة 1216 (38 GB). لا نطبخ فوقها أبداً، ونستعمل `Build59` لـ5.9 | `D:\SecondBreath\Build` |
| المحرك | `UE_5.8` يبقى مثبتاً حتى بعد الدمج بـ30 يوماً | `C:\Program Files\Epic Games` |

**خطوات الرجوع (أقل من ساعة):**
1. نسكّر المحرر، ونحفظ أي شغل على الفرع بـcommit (`git commit -am "5.9 WIP"`) حتى لا يضيع.
2. `git switch main` (الـLFS يُرجع أصول `Content` إلى نسخة 5.8).
3. نمسح `Binaries` و`Intermediate` ونبني بـ5.8:
   `& "C:\Program Files\Epic Games\UE_5.8\Engine\Build\BatchFiles\Build.bat" GameEditor Win64 Development "-Project=C:\Users\moham\Documents\Unreal Projects\Game\Game.uproject" -WaitMutex`
4. نرجع الحفظ: نسخ `Saved/SaveBackup/pre_engine59_<MMDD>/SaveGames/*` إلى `Saved/SaveGames/`. أي حفظ كُتب بـ5.9 لا يُحمَّل في 5.8.
5. أول طبخ 5.8 بعد الرجوع يكون `-Full`، لأن `Cooked\Windows` فيه طبخ 5.9.
6. الفرع `engine/5.9` **لا يُحذف**. نرجع إليه عند صدور 5.9.x التالي، ونسجّل سبب الرجوع في رأس هذا الملف.

**شروط «قرار الرجوع»** (يكفي شرط واحد):
1. `Game` أو `GameEditor` لا يُبنى بعد **يومي عمل** من الإصلاح.
2. الطبخ الكامل يفشل بخطأ لا يُصلَّح في يوم واحد، أو تظهر مواد رمادية لا تظهر في 5.8.
3. `check_story.py` فيه سطر `!!` واحد، أو الأعداد لا تساوي 93 / 1261 / 767.
4. كراش أو softlock في جولة PIE أو الشاشة المقسومة غير موجود في 5.8، وبلا إصلاح خلال يوم.
5. إريك أو ميا مكسوران (وجه، ملابس، شعر) بلا إصلاح خلال **يومين**.
6. هبوط أكثر من **10%** في fps (High) في أي مكان من `perf_compare`، أو زيادة في التحميل أكثر من 2 ثانية.
7. جلسة الأونلاين أو دعوة Steam تفشل.
8. تجاوز المهلة: **6 أيام عمل** من الخطوة 4 بلا دمج.

---

## 8. بعد الدمج

- نحدّث `TDD.md` (المحرك 5.9.1، Python، الـToolchain)، و`Version_Control.md` (الوسمان `pre-5.9` و`engine-5.9`)، و`Master_Plan.md`، و`Launch_Checklist.md` (متطلبات النظام إذا تغيّرت).
- تحذيرات الإهمال (C4996) نصلّحها خلال أسبوعين بعد الدمج، وليس أثناء الترقية.
- قرارات تُدرس لاحقاً بعد قياس منفصل وليست جزءاً من الترقية: إزالة حماية الشعر في الشاشة المقسومة، ورفع HWRT إلى High، وتجربة Nanite culling الجديد على كثافة العشب.
- إزالة `UE_5.8` من الجهاز بعد 30 يوماً بلا رجوع.

---

## المصادر
- [Unreal Engine 5.9 Release Notes](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-9-release-notes?lang=en-US)
- [Unreal Engine 5.9 Released — Epic Developer Community Forums](https://forums.unrealengine.com/t/unreal-engine-5-9-released/2880274)
- [Unreal Engine 5.9 Preview Release Notes](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-9-preview-release-notes?lang=en-US)
