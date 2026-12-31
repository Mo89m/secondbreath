# سجل تنفيذ ترقية المحرك إلى 5.9 — Second Breath

> الخطة: `Engine_Upgrade_5.9.md` (Alexander Voss). هذا الملف يسجّل ما نُفِّذ فعلاً، بالتاريخ. **Build / DevOps: Carl Jensen.**
> **الترقية تمّت 19 ديسمبر 2026 (آخر قسم بهالملف)، والمشروع هسه على 5.9.** سطر الحالة التالي من 18 ديسمبر، باقٍ للتاريخ.
> الحالة يوم 18 ديسمبر: **لم تبدأ الترقية.** المشروع على **5.8.4** (CL 58902052)، و`EngineAssociation` ما زالت `"5.8"`، ولا يوجد وسم `pre-5.9` ولا فرع `engine/5.9`.

## 18 ديسمبر 2026 — التحضير (اليوم 0، الجزء الذي لا يحتاج 5.9)

### فحص شروط البدء (`Tools/Engine/upgrade_59_gates.ps1`، الخروج 1)

| الشرط | النتيجة | القيمة الآن |
|---|---|---|
| إنهاء المرحلة A (يؤكده المالك) | ❌ | بنود `Playtest/Exe_1216.md` ما زالت مفتوحة |
| UE 5.9.1 أو أحدث مثبّت | ❌ | لا يوجد `UE_5.9`. المثبّت: 5.0 (بقايا) و5.3 و5.4 و5.5 و5.6 و5.7 و5.8 |
| `C:` فيها 120 GB فارغة على الأقل | ❌ | **5 إلى 11 GB** (كانت 49 GB صباح 18 ديسمبر) |
| `G:\GitStore\Game.git` مركّب | ✅ | |
| المحرر مغلق | ✅ | |
| على `main` وبلا تغييرات غير محفوظة | ✅ بعد commit هذا اليوم | |
| النسخة 1216 موجودة | ✅ | `D:\SecondBreath\Build\Windows\Game.exe` |

**لم يُنفَّذ:** الوسم والفرع، وتعديل `Game.uproject`، وتوليد ملفات المشروع، والبناء على 5.9، والطبخ، و`perf_compare`. السبب قرار المشروع (الشروط الثلاثة)، وأيضاً عدم وجود 5.9 على الجهاز. أي واحدة من هذه الخطوات كانت ستفشل أو تكسر قاعدة.

### خط الأساس على 5.8 (الخطوة 1، الجزء الخاص بالقصة)
`"C:\Program Files\Epic Games\UE_5.8\Engine\Binaries\ThirdParty\Python3\Win64\python.exe" -I Tools/Story/check_story.py . Saved/story_report_58.txt` ← الخروج 0
- `QUESTS: 93 quests, 1250 steps`، `DIALOGUE: 1261 lines, 402 conversations, 1261 english rows`، و0 سطر `!!`.
- `DA_Item_*.uasset` في `Content`: **767**.
- **فرق عن القرار المسجّل:** الحوار الآن **1261** وليس 1263. `Content/Story/Dialogue.tsv` فيه 1262 سطراً (العنوان + 1261) منذ commit `d4ce16d2ba` (17 ديسمبر). المرجع هو ناتج السكربت، فاعتمدت 1261 في الخطة وفي `upgrade_59_build.ps1`.
- لم يُشغَّل `perf_compare -Tag 58` اليوم: يحتاج نحو 30 دقيقة على النسخة 1216 والجهاز متفرغ لها. يُشغَّل أول يوم في النافذة، قبل `upgrade_59_prepare.ps1`.

### الملفات

| الملف | التغيير |
|---|---|
| `Tools/Engine/upgrade_59_gates.ps1` | **جديد.** للقراءة فقط: 7 شروط، والخروج 1 إذا فشل شرط واحد. `-PhaseADone` يعني أن المالك أكّد إنهاء المرحلة A. |
| `Tools/Engine/upgrade_59_prepare.ps1` | من الخطة، الخطوة 4. يشغّل الشروط أولاً، ويرفض إذا الوسم `pre-5.9` موجود. |
| `Tools/Engine/set_engine_version.py` | من الخطة كما هو، الخطوة 5. يعمل على البايتات فيحافظ على نهايات الأسطر، ويطفئ `RLPlugin`. |
| `Tools/Engine/upgrade_59_build.ps1` | من الخطة، الخطوة 6. أضفت: يتأكد من الفرع ومن `"5.9"` ومن وجود المحرك، ويشغّل `GenerateProjectFiles.bat -VS2022`، ويبني **`Game Shipping`** أيضاً، ويعدّ إشارات `RLPlugin`، ويكتب `story_report_59.txt` ويطبع الأعداد. `-KeepIntermediate` يتخطى المسح عند إعادة البناء بعد إصلاح. |
| `Tools/Engine/perf_compare.ps1` | من الخطة كما هو، الخطوتان 1 و12. |
| `Tools/package_build.ps1` | يقبل `-Engine` (الافتراضي `UE_5.8`، فيبقى السلوك كما هو) و`-Cooked`. يقرأ `MinorVersion` من `Build.version`. أي محرك غير 5.8 يرفض `-Stage D:\SecondBreath\Build` ويطبخ في `D:\SecondBreath\Cooked5<minor>\Windows`. النتيجة: طبخ 5.8 لا يُكتب فوقه، فلا يحتاج الرجوع `-Full`. |
| `Docs/Engine_Upgrade_5.9.md` | ملاحظة تحت «السكربتات»، والخطوة 11 (`Cooked59`)، والعدد 1263 صار 1261 (3 أماكن). |
| `Docs/TDD.md` | §9 فيه صفّان جديدان (محرك ثاني، وخط البناء المحلي)، وفي سجل التغييرات النسخة 2.5. |
| `Docs/Version_Control.md` | قسم «ترقية المحرك (5.9)» (الوسوم والفرع والدمج والرجوع ومنع `ResavePackages`). |

**التحقق:** المحلّل (parser) في PowerShell أعطى صفر أخطاء للسكربتات الخمسة. `set_engine_version.py` يُحلَّل بـ`ast`. `upgrade_59_gates.ps1` شُغِّل فعلاً (الجدول فوق). سطر `MinorVersion` والحماية في `package_build.ps1` جرّبتهما على `UE_5.8` فأعطيا `5.8.4` و`True`. **لم يُجرَّب طبخ كامل بالسكربت الجديد.** أول طبخ 5.8 قادم يؤكد أن السلوك الافتراضي لم يتغيّر.

**تشغيل السكربتات:** في `pwsh` (PowerShell 7). `powershell.exe` 5.1 على هذا الجهاز يمنع السكربتات (Execution Policy)، فإذا اضطررت إليه استعمل `powershell -ExecutionPolicy Bypass -File <script>`.

### CI
لا يوجد خادم بناء. خط البناء هو السكربتات أعلاه، وتُشغَّل على جهاز المالك (`TDD.md` §9). لم أضف GitHub Actions ولا Perforce، لأن المخزن `G:\GitStore\Game.git` محلي بلا remote.

## ما يجب أن يحصل قبل النافذة (4–8 يناير 2027)

1. **المساحة على `C:` الآن حرجة (5 إلى 11 GB)، حتى لـ5.8:** تجميع الـshaders وملفات DDC وملفات Temp قد تملأ القرص وتكسر حفظ الخرائط. على المالك أن يزيل UE 5.3 و5.4 و5.5 و5.6 و5.7 من Epic Launcher (Library ← Uninstall)، ثم يعيد تشغيل `upgrade_59_gates.ps1` ويسجّل الرقم هنا.
2. تثبيت 5.9.1 عند صدوره (الخطة §6 الخطوة 3).
3. أول يوم في النافذة: `perf_compare.ps1 -Exe D:\SecondBreath\Build\Windows\Game.exe -Tag 58` ← ثم `upgrade_59_gates.ps1 -PhaseADone` يجب أن يخرج بـ0 ← ثم `upgrade_59_prepare.ps1 -PhaseADone` ← `python -I Tools/Engine/set_engine_version.py 5.8 5.9` ← `upgrade_59_build.ps1` ← `package_build.ps1 -Full -Stage D:\SecondBreath\Build59` ← `perf_compare.ps1 -Exe D:\SecondBreath\Build59\Windows\Game.exe -Tag 59`.
4. كل خطوة تُسجَّل هنا: التاريخ، والأمر، وكود الخروج، وأول خطأ إن وُجد، وhash الـcommit.

## 18 ديسمبر 2026 (مساءً) — فحص الشروط مرة ثانية بطلب المالك «حوّل المشروع إلى 5.9»

`pwsh -File Tools/Engine/upgrade_59_gates.ps1` ← الخروج 1 (شرطان فاشلان):
- المرحلة A: لم يؤكدها المالك بعد ❌
- UE 5.9.1: غير مثبّت، لا يوجد `UE_5.9` ❌ (المثبّت: 5.0 و5.3 إلى 5.8)
- `C:` فيها **387 GB** فارغة ✅ (حُلّت مشكلة المساحة)
- باقي الشروط ✅

لم يُنفَّذ شيء من خطوات الترقية: بلا محرك 5.9 على الجهاز لا يمكن البناء ولا فتح المشروع.

## 18–19 ديسمبر 2026 — الترقية نُفِّذت على الفرع `engine/5.9` (المحرك 5.9.0 CL 61469031)

المالك ثبّت 5.9.0 في `C:\Users\moham\Epic Games\UE_5.9` (ليس Program Files) وطلب البدء الآن، فشُغِّلت الشروط بـ`-PhaseADone -MinPatch 0`.

| الخطوة | الأمر | النتيجة |
|---|---|---|
| خط أساس 5.8 | `perf_compare.ps1 -Exe D:\SecondBreath\Build\Windows\Game.exe -Tag 58` | تم (الجدول أدناه) |
| الوسم والفرع | `upgrade_59_prepare.ps1 -PhaseADone -MinPatch 0` | `pre-5.9` = 93ca73650c، نسخة الحفظ `Saved\SaveBackup\pre_engine59_1218` |
| نسخة المحرك | `set_engine_version.py 5.8 5.9` | commit 348f98dc59، RLPlugin مطفأ |
| البناء | `upgrade_59_build.ps1` | GameEditor وGame Development وGame Shipping: **0 أخطاء**، تحذيرا إهمال (`FMeshDescription::GetPolygonVertexInstances` في SurvivalEditorModule.cpp:307 وSurvivalNatureBake.cpp:1603) |
| القصة | `check_story.py` ببايثون 5.9 (`Python3\3.13\Win64`) | مطابق لـ5.8: 93 مهمة، 1250 خطوة، 1261 سطراً، 0 `!!`، و767 `DA_Item_*` |
| Blueprints | `CompileAllBlueprints` (3 محاولات) | 2720 ناجح، 30 فاشل وكلها **غير مطبوخة** (عروض الحزم وبقايا Lyra). المحاولة 1 نفدت الذاكرة (ملف الصفحات)، و2 و3 توقفتا عند `Characters/Heroes/Mannequin/Animations/ABP_Mannequin_Base` (أبوه `LyraAnimInstance` غير موجود؛ غير مطبوخ). `-IgnoreFolder` لم يتخطّه |
| الطبخ | `package_build.ps1 -Full -Stage D:\SecondBreath\Build59` | **BUILD SUCCESSFUL** في 1:53، 0 أخطاء |

### الأداء (النسخة المجمّعة Development، نفس الجهاز)

| التجربة | 5.8 (1216) | 5.9 |
|---|---|---|
| forest_high | 83.5 fps | 88.9 fps |
| forest_medium | 103.0 fps | 107.2 fps |
| forest_epic | 52.4 fps | 53.8 fps |
| haven_high | 85.9 fps | 88.5 fps |
| haven_epic | 66.4 fps | 67.3 fps |
| التحميل (all in) | 3.4 s | 2.8 s |

5.9 أسرع قليلاً في كل التجارب، وأسوأ إطار أقل في معظمها.

**إصلاحات أثناء الترقية:** السكربتات تجد المحرك من السجل (`HKCU\...\Builds`)؛ UBT بدل `GenerateProjectFiles.bat`؛ `perf_compare.ps1` كان يترك نسخة لعبة مفتوحة بعد كل تجربة (يغلق المشغّل فقط) فصار يغلق الابن.

**باقٍ:** دمج `engine/5.9` في `main` بقرار المالك؛ تحذيرا الإهمال؛ قسم `[/Script/ModelContextProtocolEngine...]` في ini المحرر صار `ModelContextProtocol`؛ ثغرات طبخ قديمة من التدقيق (`Docs/Content_Audit.md` §1).
