# مشاهد المرحلة الأولى: بناء الملاذ (الجزء المجاني)

> المرجع الأعلى للقصة: `01_Canon.md` (القسم 3). هذا الملف للمشاهد وكيف بُنيت. آخر تحديث: 2026-12-29 (الكوخ الجاهز بدل بناء البيت: `01_Canon.md` القسم 3؛ المشاهد نفسها ما تغيّرت).

طلب صاحب اللعبة، 2026-12-25. المشاهد تُعرض داخل اللعبة على الخريطة الحقيقية، على بيت اللاعب وسياجه كما بناهما
(`ASurvivalSceneDirector`)، وبعد كل مشهد يعود اللاعب إلى اللعب من المكان نفسه. تخطّي المشهد: زر التخطي مضغوطًا.
قبلها فيلم البداية (`Opening_v5_Final.md`، 8:56): يركض إريك الليل كله من القلعة، ويصل إلى الغابة B4 عند الفجر، وهنا تبدأ المرحلة.

| # | المشهد | متى | في الملفات | كلمة الاختبار |
|---|---|---|---|---|
| 1 | الهجوم الليلي: يكسرون السياج الخلفي مقابل شباك الغرفة الثانية، وإريك يحسّ بهم وينهض. القتال للاعب | يستلقي على فراشه (`night_lain`) | `livescene night` | `livenight` |
| 2 | الوجه الذي يعرفه: لويس، زميله في غرفة التحكم. قبر خارج السياج يبقى في العالم. بعده يأخذ اللاعب ورقته ويقرؤها (`louis_page`): مفتاح لويس رُفض أيضًا | فجر الهجوم | `livescene grave` | `gravelook` |
| 3 | الذئاب والعلب: آخر لقمة قرب الموقد، والذئب الأول يتشابك بحبل العلب | بعد «اشوِ ما بقي من لحم الغزال» | `livescene wolves` | `livewolves` |
| 4 | سهم الذئب الثاني: الكاميرا مع السهم الحقيقي، يقع الذئب، والثالث ينظر ثم يهرب | سهم اللاعب القاتل نفسه | `BeginKill` | `livewolves` (آخره) |
| 5 | التلّ والضوء، بعد حلم البحيرة وقرار البحث عن ناس من أجل ليلي. فتاة تعلّق فانوسًا بعيدًا شرقًا، ولا يُذكر اسمها. (ليست نهاية المرحلة: تنتهي بالمشهد 9) | مساءً فوق التلّ | `livescene hill` | `hilllook` |
| 6 | إنقاذ ميا، القسم الأول: يُدفع على الصخرة فتُجرح يده، ويطعن الرمادي في رقبته | الصباح التالي، في الطريق إلى الضوء (ما زال في `P_ERIC`) | `livescene rescue1` | `rescuetest` |
| 7 | سهم اللاعب في رأس الرمادي (إن تأخر أعيدت اللحظة نفسها) | في يد اللاعب | `mia_held` / `mia_saved` | `rescuetest` |
| 8 | إنقاذ ميا، القسم الثاني: تدفع الجثة عنها، يمد يده السليمة، يتعارفان | بعد السهم | `livescene rescue2` | `rescuetest` |
| 9 | يربط ذراعه بنفسه وميا تدلّه (`arm_bound`؛ الجرح من الصخرة، لا عضّة)، ثم الطريق إلى الملاذ ويده على صدره، ورماديان في الطريق، ثم والتر يُنزل بندقيته القديمة ويهمس لميا «من أين له هذه السترة؟»، ثم شاشة نهاية الجزء المجاني | بعد المشهد 8 | `SC_ERIC_BIND*`، `WALK1/2`، `ARRIVE`، `ARRIVE2`، `endcard 0` | — |

**هذا أول لقاء بين إريك وميا**، ولا يحمل إريك سلاحًا ناريًا في المرحلة كلها (مسدس والتر يأتي في `JM1`).
من يتخطّى فيلم البداية يرى ثلاث صور ثابتة مع سطور الراوي `NAR_SKIP`.

## البيت
تصميم واحد مفروض من رسم صاحب اللعبة (`Docs/Design/House_Sketch_Owner.jpg`): 15 × 12 م، المدخل في الوسط، الموقد على
الجدار الأيسر، غرفتان على اليمين ولكل واحدة شباك، وجدار الرفوف في طرف الفناء. السياج على بعد 25 م من الوسط والباب في
واجهته. الكود: `SurvivalHousePlan`. أول قطعة من كل نوع تُبنى جزءًا جزءًا، وبعدها حزمة خشب لكل قطعة.

## الحركة
كل المقاطع مصنوعة في Blender على الأجسام الحقيقية، والأصابع كلها موضوعة باليد: `Tools/Anim/make_grave_hill.py`،
`make_rescue_mia.py`، `make_rescue_hand.py`، `make_rescue_fight.py`. الإدخال إلى اللعبة: `import_stage_clips.py`
(الأجسام الحقيقية) و`import_fight_clips.py` (الرماديون).

## الصوت
الموسيقى والمؤثرات الموجودة في المكتبة داخل المشاهد الآن (`Hear`، `HearRow`، `Bed`، `Music`). وأصوات سطور
المشاهد كلها (`SC_ERIC_FACE`، `HILL`، `RES1`، `RES2`، `WALK1`، `WALK2`، `ARRIVE`) وصرخة ميا مسجّلة وداخل المشروع بالعربية والإنجليزية (27 ديسمبر). الباقي: أنفاس ميا، ليس لها تسجيل ولا صوت في المشاهد بعد.

## Added later on 25 December
- The rescue is deep in the wood now (owner): a small opening at -218400, -39700. The place is chosen by `ASurvivalRescue::ChoosePlace` (level, free corridor, trees close round it); the grass is trodden down where they struggle.
- The house of the plan is marked out with stakes and rope before it is built (`ASurvivalPlanPegs`).
- With a torch in hand, green shadows show the plan's places for torches (`SurvivalHousePlan::TorchSpots`): between the rooms' doors, by the bed, both sides of the entrance and the gate, and at the back.
- Under his roof at night without a fire there is a faint light about him (`UpdateNightEyes`), so the room is never pitch black.
