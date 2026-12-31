# Words and promises: single player, Eric only

> **Old (note of 26 December 2026):** a work plan of 23 December, kept for its history; stages 0-3 are done, and Mia's own quests (P_MIA, C08_MIA, C12_MIA) are out of `Quests.txt`. What replaced its story is `Docs/Story/01_Canon.md`: Lily was never sold (she took Hawke's flash drive and fled); Eric and Mia first meet in the forest at the end of stage one, not at the fire pit in chapter 1; the first gun is Walter's pistol (JM1); the film is `OPEN_2`, not `OPEN_1`.

Decision (owner, 2026-12-23): no online, no co-op, no split screen, no character select; Eric is played, Mia is an NPC.
Nothing has been changed; this is the list. "now" lines are copied from the files as they were when this was made (working tree, uncommitted edits included): find the text, not only the number.

Marks: **[BUILD]** = the player sees it, change before the next build. **[STORE]** = the public will see it, change before the Steam page or press kit goes out (January 2027 plan). **[PLAN]** = our own documents and skills.

Checked and clean: the nine loading tips (LoadTip1-9, SurvivalStrings.inl:823-831), `Game.uproject` and `ProjectName` in `Config/DefaultGame.ini`. Not looked at: published pages outside the repo (section 7), pictures, and text inside Blueprints or maps.

Rules used for the new texts
- The player is "you" = Eric: Arabic orders in the masculine singular, no dual (كما) where the line speaks to the player, no feminine.
- Mia is spoken of in the third person. "Eric and Mia" as the two heroes of the story stays; only the promise to PLAY her, or to play with a friend, goes.
- Say "companion" (رفيقة), not "partner AI you can switch to".
- Quests.txt, Dialogue.tsv: Dialogue.tsv is generated from Tools/Story/script; edit the source and export, never only the .tsv.

---

# 1. [BUILD] Interface texts (SurvivalStrings.inl)

## 1a. Delete with the screens they belong to
Delete each key together with its use, or T() shows the raw key name.

**Source/Game/UI/SurvivalStrings.inl:10**
- now: `{ "JoinGame", TEXT("Join Game"), TEXT("الانضمام إلى لعبة") },`
- new: DELETE. Used: SurvivalScreens.cpp:236 (main menu entry)

**Source/Game/UI/SurvivalStrings.inl:27**
- now: `{ "PlayTitle", TEXT("NEW GAME"), TEXT("لعبة جديدة") },`
- new: DELETE. Used: SurvivalScreens.cpp:314

**Source/Game/UI/SurvivalStrings.inl:28**
- now: `{ "PlaySubtitle", TEXT("How will you face the end of the world?"), TEXT("كيف ستواجه نهاية العالم؟") },`
- new: DELETE. Used: SurvivalScreens.cpp:315

**Source/Game/UI/SurvivalStrings.inl:29**
- now: `{ "Solo", TEXT("Solo"), TEXT("لعب فردي") },`
- new: DELETE. Used: SurvivalScreens.cpp:319

**Source/Game/UI/SurvivalStrings.inl:30**
- now: `{ "SoloDesc", TEXT("Survive alone among the ruins."), TEXT("انجُ وحيداً بين الأنقاض.") },`
- new: DELETE. Used: SurvivalScreens.cpp:319

**Source/Game/UI/SurvivalStrings.inl:31**
- now: `{ "Host", TEXT("Host Co-op"), TEXT("استضافة لعب جماعي") },`
- new: DELETE. Used: SurvivalScreens.cpp:324

**Source/Game/UI/SurvivalStrings.inl:32**
- now: `{ "HostDesc", TEXT("Start a world a friend can join."), TEXT("ابدأ عالماً يستطيع صديقك الانضمام إليه.") },`
- new: DELETE. Used: SurvivalScreens.cpp:324

**Source/Game/UI/SurvivalStrings.inl:35**
- now: `{ "JoinTitle", TEXT("JOIN GAME"), TEXT("الانضمام إلى لعبة") },`
- new: DELETE. Used: SurvivalScreens.cpp:333

**Source/Game/UI/SurvivalStrings.inl:36**
- now: `{ "JoinDesc", TEXT("Enter the IP address of the host."), TEXT("أدخل عنوان IP الخاص بالمستضيف.") },`
- new: DELETE. Used: :342

**Source/Game/UI/SurvivalStrings.inl:37**
- now: `{ "JoinHint", TEXT("e.g. 192.168.1.10"), TEXT("مثال: 192.168.1.10") },`
- new: DELETE. Used: :356

**Source/Game/UI/SurvivalStrings.inl:38**
- now: `{ "Join", TEXT("Join"), TEXT("انضمام") },`
- new: DELETE. Used: :367

**Source/Game/UI/SurvivalStrings.inl:84**
- now: `{ "SplitScreen", TEXT("Split Screen (2 players)"), TEXT("الشاشة المقسومة (لاعبين)") },`
- new: DELETE. Used: :1084, :1086 (settings row)

**Source/Game/UI/SurvivalStrings.inl:85**
- now: `{ "SplitSideBySide", TEXT("Side by Side"), TEXT("جنبًا إلى جنب") },`
- new: DELETE. Used: :1084 (the config key of the same name in SurvivalUISubsystem.cpp:264,279 goes too)

**Source/Game/UI/SurvivalStrings.inl:86**
- now: `{ "SplitTopBottom", TEXT("Top and Bottom"), TEXT("أعلى وأسفل") },`
- new: DELETE. Used: :1084

**Source/Game/UI/SurvivalStrings.inl:146**
- now: `{ "HelpSplitScreen", TEXT("Two players on one PC: the second presses X on a joystick to join. Side by side or one above the other."), TEXT("لاعبان على جهاز واحد: يضغط الثاني X على يد التحكم لينضم. جنباً إلى جنب أو واحد فوق الآخر.") },`
- new: DELETE. Used: built by name at :901 ("Help"+key)

**Source/Game/UI/SurvivalStrings.inl:156**
- now: `{ "ChooseSurvivor", TEXT("CHOOSE YOUR SURVIVOR"), TEXT("اختر ناجيك") },`
- new: DELETE. Used: :1747

**Source/Game/UI/SurvivalStrings.inl:157**
- now: `{ "ChooseSubtitle", TEXT("Up to 4 players. Each survivor can only be chosen by one player."), TEXT("حتى 4 لاعبين. لا يمكن اختيار كل ناجٍ إلا من قِبل لاعب واحد.") },`
- new: DELETE. Used: not used by any code today

**Source/Game/UI/SurvivalStrings.inl:158**
- now: `{ "Taken", TEXT("TAKEN"), TEXT("محجوز") },`
- new: DELETE. Used: :1801

**Source/Game/UI/SurvivalStrings.inl:159**
- now: `{ "Joining", TEXT("Joining..."), TEXT("جارٍ الدخول...") },`
- new: DELETE. Used: :1801

**Source/Game/UI/SurvivalStrings.inl:160**
- now: `{ "SelectPlay", TEXT("PLAY AS {0}"), TEXT("العب بـ {0}") },`
- new: DELETE. Used: :1801

**Source/Game/UI/SurvivalStrings.inl:161**
- now: `{ "SelectStory", TEXT("STORY"), TEXT("القصة") },`
- new: DELETE. Used: :1793

**Source/Game/UI/SurvivalStrings.inl:162**
- now: `{ "SelectHint", TEXT("A / D browse · Enter choose · drag turn"), TEXT("A / D تصفّح · Enter اختيار · اسحب للتدوير") },`
- new: DELETE. Used: :1817

**Source/Game/UI/SurvivalStrings.inl:167**
- now: `{ "EricDesc" , TEXT("Hits harder up close, shrugs off blows and holds his aim steady."), TEXT("ضرباته أقوى في القتال القريب، يتحمّل الإصابات، وتصويبه ثابت.") },`
- new: DELETE. Used: select screen only (:1784)

**Source/Game/UI/SurvivalStrings.inl:171**
- now: `{ "EricBio" , TEXT("A former soldier. After the ash he trained Hawke's guards to keep his little sister breathing, until Hawke sold her. Now the men he trained hunt him."), TEXT("جندي سابق. بعد الرماد درّب حرّاس هوك حتى تبقى أخته الصغيرة تتنفس، إلى أن باعها هوك. والآن يطارده الرجال الذين درّبهم.") },`
- new: DELETE. Used: select screen only (:1796)
- (2026-12-25, if the text is ever used again; Lily was not sold) "A former soldier and the towers' engineer. After the ash he trained Hawke's guards to keep his little sister breathing, until Lily fled with something stolen from Hawke and her death was ordered. He went after her, and now he is alone." / "جندي سابق ومهندس الأبراج. بعد الرماد درّب حرّاس هوك كي تتنفّس أخته الصغيرة، حتى هربت ليلي بشيءٍ سرقته من هوك وأُمر بقتلها. خرج خلفها، وهو الآن وحده."

**Source/Game/UI/SurvivalStrings.inl:169**
- now: `{ "MiaTrait" , TEXT("Medic"), TEXT("مسعفة") },`
- new: DELETE. Used: select screen, and the bag of a played Mia (SurvivalInventoryUI.cpp:476)

**Source/Game/UI/SurvivalStrings.inl:170**
- now: `{ "MiaDesc" , TEXT("Heals herself and others more effectively."), TEXT("تعالج نفسها والآخرين بفعالية أكبر.") },`
- new: DELETE. Used: :1784

**Source/Game/UI/SurvivalStrings.inl:172**
- now: `{ "MiaBio" , TEXT("A children's nurse from Harlow Hospital. On Ash Day the gate was sealed with her inside; she lived 731 days sealed in a dead purifier plant and wrote a letter every night to whoever sealed it."), TEXT("ممرضة أطفال من مستشفى هارلو. يوم الرماد سُدّت البوابة وهي في الداخل؛ عاشت 731 يوماً في محطة تنقية ميتة، وكتبت كل ليلة رسالة إلى من سدّها.") },`
- new: DELETE. Used: :1796

**Source/Game/UI/SurvivalStrings.inl:335**
- now: `{ "Key_Swap", TEXT("Swap survivor"), TEXT("بدّل الناجي") },`
- new: DELETE. Used: SurvivalKeys.cpp:35 (key Q / left shoulder; the row in Settings - Controls)

**Source/Game/UI/SurvivalStrings.inl:684**
- now: `{ "InviteFriend", TEXT("Invite a Friend"), TEXT("ادعُ صديقاً") },`
- new: DELETE. Used: :1355 (pause menu)

**Source/Game/UI/SurvivalStrings.inl:685**
- now: `{ "JoinSteam", TEXT("On Steam: accept a friend's invite, or choose Join Game on them in your Steam friends list."), TEXT("على Steam: اقبل دعوة صديقك، أو اختر «الانضمام إلى اللعبة» عليه في قائمة أصدقائك بـSteam.") },`
- new: DELETE. Used: :335

**Source/Game/UI/SurvivalStrings.inl:761**
- now: `{ "MapSurvivor", TEXT("Other survivor"), TEXT("ناجٍ آخر") },`
- new: DELETE. Used: not used by any code today

**Source/Game/UI/SurvivalStrings.inl:977**
- now: `{ "Prop_heavygate_other", TEXT("Too heavy for you — Eric lifts it, you crawl under"), TEXT("ثقيلٌ عليكِ — إريك يرفعه، وأنتِ ازحفي من تحته") },`
- new: DELETE. Used: SurvivalStoryProp.cpp:710 (shown to whoever is not Eric)

**Source/Game/UI/SurvivalStrings.inl:978**
- now: `{ "Prop_heavygate_crawl", TEXT("Crawl under and pull the bolt"), TEXT("ازحفي من تحته واسحبي المزلاج") },`
- new: DELETE. Used: SurvivalStoryProp.cpp:706 (shown to a second player)

KEEP: `EricName`, `EricTrait` (the bag's side panel, SurvivalInventoryUI.cpp:475-476) and `MiaName` (built as Id+"Name" for the name of a survivor pawn, SurvivalCharacter.cpp:630, SurvivalPlayerController.cpp:6158).

New Game: the PlayTitle / Solo / Host screen has nothing left to ask. "New Game" on the main menu should go straight to "Start a new game?" when a save exists (NewGameReplaceTitle, :693) and then into the opening. No new text is needed.

## 1b. Change

**Source/Game/UI/SurvivalStrings.inl:123**
- now: `{ "HelpTabControls", TEXT("The mouse, the split screen, and every key on the keyboard and the joystick."), TEXT("الماوس والشاشة المقسومة وكل زر على لوحة المفاتيح ويد التحكم.") },`
- new: EN "The mouse, and every key on the keyboard and the joystick." / AR "الماوس وكل زر على لوحة المفاتيح ويد التحكم."

**Source/Game/UI/SurvivalStrings.inl:149**
- now: `{ "HelpDifficulty", TEXT("Story: you take less harm, get hungry and thirsty slower, and the grey ones fall sooner. Hard: the other way round. In a shared game the host's counts."), TEXT("القصة: ضرر أقل، وجوع وعطش أبطأ، والرماديون يسقطون أسرع. صعب: العكس. في اللعب الجماعي تُعتمد صعوبة المضيف.") },`
- new: cut the last sentence. EN "Story: you take less harm, get hungry and thirsty slower, and the grey ones fall sooner. Hard: the other way round." / AR "القصة: ضرر أقل، وجوع وعطش أبطأ، والرماديون يسقطون أسرع. صعب: العكس."

**Source/Game/UI/SurvivalStrings.inl:374**
- now: `{ "WearForWomen", TEXT("Made for women: only female survivors can wear it."), TEXT("مخصصة للنساء: ترتديها الناجيات فقط.") },`
- new: EN "Made for women: it does not fit Eric." / AR "مخصصة للنساء: لا تناسب إريك." (Used in the wardrobe and at the traders. Tidier still: do not list clothes he cannot wear.)

**Source/Game/UI/SurvivalStrings.inl:375**
- now: `{ "WearForMen", TEXT("Made for men: only male survivors can wear it."), TEXT("مخصصة للرجال: يرتديها الناجون فقط.") },`
- new: never shown once only Eric shops or dresses. Safe text if the key stays: EN "Made for men." / AR "مخصصة للرجال."

**Source/Game/UI/SurvivalStrings.inl:376**
- now: `{ "WrongGender", TEXT("That doesn't fit this survivor"), TEXT("هذه لا تناسب هذه الشخصية") },`
- new: EN "That doesn't fit Eric" / AR "هذا لا يناسب إريك"

**Source/Game/UI/SurvivalStrings.inl:981**
- now: `{ "Prop_labpanel", TEXT("Horizon lock: crack the code (Mia)"), TEXT("قفل هورايزن: فكّ الرمز (ميا)") },`
- new: Eric presses E and Mia comes and does it (SurvivalStoryProp.cpp:610-634), so say that. EN "Horizon lock: ask Mia to crack the code" / AR "قفل هورايزن: اطلب من ميا فكّ الرمز"

**Source/Game/UI/SurvivalStrings.inl:982**
- now: `{ "Prop_hosp_vent", TEXT("Crawl through the air vent (only Mia fits)"), TEXT("ازحف من فتحة التهوية (ميا فقط تستطيع الدخول)") },`
- new: EN "The air vent: ask Mia to crawl through (only she fits)" / AR "فتحة التهوية: اطلب من ميا أن تزحف منها (هي فقط تستطيع الدخول)"

These two stay as they are, both are right for Eric with Mia beside him: `Prop_lab_down_locked` (:958), `Prop_d4gate` (:979).

## 1c. Can no longer appear; delete only if the code path goes
A single player never reaches them, so they are harmless. Leave them with the replicated internals that stay.

**Source/Game/UI/SurvivalStrings.inl:221**
- now: `{ "SleepWaiting", TEXT("Waiting for the others to sleep..."), TEXT("بانتظار نوم الآخرين...") },`
- new: no change. Used: SurvivalBed.cpp:197, SurvivalHandCraftSeat.cpp:454

**Source/Game/UI/SurvivalStrings.inl:836**
- now: `{ "PromptCarTaken", TEXT("Someone is driving"), TEXT("أحدهم يقود") },`
- new: no change. Used: SurvivalVehicle.cpp:214

**Source/Game/UI/SurvivalStrings.inl:837**
- now: `{ "PromptRideAlong", TEXT("Ride along"), TEXT("اركب بجانب السائق") },`
- new: no change. Used: SurvivalVehicle.cpp:214 (checks only that a driver other than the viewer exists: make sure Mia never takes the wheel)

**Source/Game/UI/SurvivalStrings.inl:860**
- now: `{ "DialogueWaiting", TEXT("{0} is choosing..."), TEXT("{0} يختار...") },`
- new: no change. Used: SurvivalDialogueUI.cpp:536

**Source/Game/UI/SurvivalStrings.inl:861**
- now: `{ "DialogueVote", TEXT("Everyone votes (1-4 or click) - the most votes decide"), TEXT("الكل يصوّت (1-4 أو انقر) - الأكثرية تقرر") },`
- new: no change. Used: SurvivalDialogueUI.cpp:536

**Source/Game/UI/SurvivalStrings.inl:862**
- now: `{ "DialogueVoteWaiting", TEXT("Your vote is in. Waiting for the others..."), TEXT("وصل صوتك. ننتظر الباقين...") },`
- new: no change. Used: SurvivalDialogueUI.cpp:639

---

# 2. [BUILD] Mission texts (Content/Story/Quests.txt)

## 2a. "Press Q to go back to your own survivor", and waiting for the other player

**Content/Story/Quests.txt:733**
- now: `?c08_moved notice "تعود إلى شخصيتك بـ{Swap}" "Press {Swap} to go back to your own survivor"`
- new: DELETE

**Content/Story/Quests.txt:1091**
- now: `?c12_moved notice "تعود إلى شخصيتك بـ{Swap}" "Press {Swap} to go back to your own survivor"`
- new: DELETE

**Content/Story/Quests.txt:299**
- now: `?pro_mia_on&!pro_mia notice "ميا ما زالت في الطريق — ستلتقيان في الملاذ" "Mia is still on her way — you meet in Haven"`
- new: DELETE (written for a second player)

**Content/Story/Quests.txt:363**
- now: `?pro_eric_on&!pro_eric notice "إريك ما زال في الطريق — ستلتقيان في الساحة" "Eric is still on his way — you meet on the square"`
- new: DELETE (written for a second player)

**Content/Story/Quests.txt:726**
- now: `flag done_C08_ERIC "إريك ما زال في المزرعة" "Eric is still at the farm"`
- new: the wait is for a second player or a second half: drop the step once C08_R follows C08_ERIC. Safe text if it stays: AR "أكمل ما بدأته في المزرعة" / EN "Finish what you started at the farm"

**Content/Story/Quests.txt:1064**
- now: `flag done_C12_ERIC "إريك ما زال عند البوابة" "Eric is still at the gate"`
- new: same: drop the step once C12_M follows C12_ERIC. Safe text: AR "افتح البوابة الشمالية أولًا" / EN "Open the north gate first"

## 2b. The three stretches where the player IS Mia today
Quests P_MIA (:306-368), C08_MIA (:703-722) and C12_MIA (:1041-1060) are played as her, reached by `playas` (:296, :302, :359, :366, :701, :722, :1039, :1060). The words cannot be finished until it is decided how these beats are told (owner question 1). The story needs what happens in them: day 731 and her letters, Megan's key to the south gate, Walter out of his cell.

The texts below assume the reading that needs the fewest new words: **they are watched, not played**, from Eric's story, with the scenes, narration and voices that already exist (cinematics LS_P_MIA_Boiler and LS_P_MIA_Sun, conversations SC_MIA_P*, SC_MIA5_A/B, the radio talk SC_C12_S). All the walking, fighting and collecting orders in them go. Beware: SC_MIA5_A/B have voices but no cinematic of their own yet.

**Content/Story/Quests.txt:295**
- now: `?!pro_mia_on&!pro_mia timecard "قبل يومين — محطة التنقية الميتة (D2)" "Two days earlier — the dead purifier plant (D2)"`
- new: keep, as the card before the watched scene (condition removed)

**Content/Story/Quests.txt:301**
- now: `?pro_mia&pro_moved timecard "ساحة الملاذ — اليوم نفسه" "Haven's square — the same day"`
- new: keep, as the card that brings the player back to Eric on the square

**Content/Story/Quests.txt:306**
- now: `quest P_MIA "ميا — اليوم 731" "Mia — Day 731"`
- new: if watched, not a mission: it must not show in the journal, on the pause screen or under Continue. If the quest id is kept for old saves, the title may stay

**Content/Story/Quests.txt:331**
- now: `notice "الهواء في الخارج مسموم — في الكمامة فلترٌ واحد، راقبي شريطه" "The air outside is foul — one filter in the mask, watch its bar"`
- new: DELETE here, but it is the only place the filter bar is explained. Move it to JM1, right after :402, in the masculine: AR "الهواء في الخارج مسموم — في الكمامة فلترٌ واحد، راقب شريطه" / EN unchanged

**Content/Story/Quests.txt:334**
- now: `notice "الفلتر الاحتياطي يدخل الكمامة وحده حين ينفد الفلتر الذي فيها" "The spare goes into the mask by itself when the one in it runs out"`
- new: DELETE here; move after the one above, text unchanged (it addresses nobody)

- **:333, :335, :338, :339, :340, :344, :346, :347, :349** DELETE: her walk from D2 to the square ("خذيه قبل أن تخرجي", "اخرجي من باب المحطة", "مرّي بجانبهم", "اتبعي طريق النهر", "أكملي جنوبًا"...). The punch hint is already in Eric's part (:245). The crouch hint (:338) is not: move it to Eric's first quiet approach, for example before the two guards at the barn (:698 names {Stance} already).
- **:358, :365** DELETE: "Two days later" cards for a game begun as Mia.

**Content/Story/Quests.txt:691**
- now: `quest C08_ERIC "طريقان — إريك" "Two Roads — Eric"`
- new: title: AR "طريقان" / EN "Two Roads"

**Content/Story/Quests.txt:703**
- now: `quest C08_MIA "طريقان — ميا" "Two Roads — Mia"`
- new: no longer a mission in the journal (its scenes play inside C08)

**Content/Story/Quests.txt:707**
- now: `notice "ميا: المستشفى. وحدي. يجب أن أجد طريقًا إلى البوابة من الداخل" "Mia: the hospital. Alone. I have to find a way to the gate from the inside"`
- new: AR "ميا دخلت المستشفى وحدها، تبحث عن طريقٍ إلى البوابة من الداخل" / EN "Mia has gone into the hospital alone, to find a way to the gate from the inside"

**Content/Story/Quests.txt:710**
- now: `goto -96510 -272850 300 "باب الخدمة خلف المستشفى — الطريق الذي هربتِ منه يوم الرماد" "The service door at the back of the hospital — the way you got out on Ash Day" @-96510,-272694`
- new: DELETE

**Content/Story/Quests.txt:711**
- now: `goto -96510 -272000 350 "الدرج الخلفي إلى الطابق الثاني" "The back stairs to the second floor" @-96510,-272694`
- new: DELETE

**Content/Story/Quests.txt:715**
- now: `kill 3 "رماديون في الممر — وأنتِ وحدكِ" "Grey ones in the corridor — on your own" @-96510,-271300`
- new: DELETE

**Content/Story/Quests.txt:716**
- now: `goto -96520 -270900 400 "جناح الأطفال" "The children's ward" @-96520,-270600`
- new: DELETE

**Content/Story/Quests.txt:718**
- now: `kill 3 "الجناح ليس فارغًا" "The ward isn't empty" @-96600,-270400`
- new: DELETE

**Content/Story/Quests.txt:719**
- now: `have GateKey 1 "معطف ممرضة على العلّاقة قرب باب الجناح" "A nurse's coat on the stand by the ward door" @-96320,-270896`
- new: DELETE as an order. If the key must end in the bag for chapter 9, give it when Mia meets Eric at the gate: AR "أعطتك ميا مفتاح البوابة الجنوبية" / EN "Mia gave you the key to the south gate"

**Content/Story/Quests.txt:1020**
- now: `quest C12_ERIC "سقوط القلعة — البوابة الشمالية" "The Fall of the Citadel — The North Gate"`
- new: title: AR "سقوط القلعة — البوابة الشمالية" / EN "The Fall of the Citadel — The North Gate": may stay

**Content/Story/Quests.txt:1041**
- now: `quest C12_MIA "سقوط القلعة — السور الجنوبي" "The Fall of the Citadel — The South Wall"`
- new: no longer a mission in the journal

**Content/Story/Quests.txt:1047**
- now: `notice "ميا: فتحة التموين في السور الجنوبي. والتر في الزنزانات خلف المطبخ" "Mia: the supply hatch in the south wall. Walter is in the cells behind the kitchen"`
- new: AR "ميا عند فتحة التموين في السور الجنوبي، في طريقها إلى والتر في الزنزانات" / EN "Mia is at the supply hatch in the south wall, on her way to Walter in the cells"

**Content/Story/Quests.txt:1048**
- now: `goto -161500 -239300 600 "فتحة التموين في السور الجنوبي للقلعة" "The supply hatch in the Citadel's south wall" @-161500,-239300`
- new: DELETE

**Content/Story/Quests.txt:1049**
- now: `use hatch "ادخلي من الفتحة — إلى مخزن المطبخ" "Through the hatch — into the kitchen store" @-161500,-239300`
- new: DELETE

**Content/Story/Quests.txt:1051**
- now: `kill 3 "رماديون في المخزن" "Grey ones in the store" @-162300,-243400`
- new: DELETE

**Content/Story/Quests.txt:1052**
- now: `flag shot_tguard1 "حارس الزنزانات" "The cells' guard" @-162400,-243550`
- new: DELETE

**Content/Story/Quests.txt:1053**
- now: `flag shot_tguard2 "والثاني" "And the second" @-162100,-243300`
- new: DELETE

**Content/Story/Quests.txt:1054**
- now: `use celldoor "الزنزانة — والتر" "The cell — Walter" @-161990,-243600`
- new: DELETE

**Content/Story/Quests.txt:1058**
- now: `notice "والتر حر. باب المطبخ يفتح على الساحة" "Walter is free. The kitchen door opens onto the square"`
- new: AR "ميا أخرجت والتر. هما قادمان إلى الساحة من باب المطبخ" / EN "Mia got Walter out. They are coming to the square by the kitchen door"

- Prompts that go with it if nothing else uses them: `Prop_hatch` (SurvivalStrings.inl:954), `Prop_celldoor` (:955), `Prop_cellar_up` (:956).

## 2c. Missions both walk through, but written TO Mia (feminine Arabic): Eric plays them now
This is the easiest thing to miss: chapters 4 and 5 and "The Call" tell a woman what to do. The English is mostly neutral. The scenes themselves (Walter and Nora talking to Mia) stay: she is there.

**Content/Story/Quests.txt:573**
- now: `talk abunoah SC_MIA1_0 "والتر يريدكِ — المستوصف بلا طبيب" "Walter needs you — the infirmary has no doctor" @-91600,-72800`
- new: AR "والتر يريد ميا — المستوصف بلا طبيب" / EN "Walter is asking for Mia — the infirmary has no doctor"

**Content/Story/Quests.txt:579**
- now: `goto -88600 -69500 350 "افحصي الأطفال في المستوصف" "See to the children in the infirmary" @-88600,-69500`
- new: AR "ميا تفحص الأطفال في المستوصف — اذهب معها" / EN "Mia sees to the children in the infirmary — go with her"

**Content/Story/Quests.txt:581**
- now: `talk narges SC_MIA1_A "نورا العطّارة تعرف الأعشاب — اسأليها" "Nora the herbalist knows her herbs — ask her" @-85460,-79951`
- new: AR "نورا العطّارة تعرف الأعشاب — اذهب مع ميا إليها" / EN "Nora the herbalist knows her herbs — go to her with Mia"

**Content/Story/Quests.txt:585**
- now: `notice "أعطتكِ نورا ورق زيتونٍ مجففًا وفلترًا — الباقي في الغابة السوداء (A4)، وهواؤها ميّت" "Nora gave you dried olive leaves and a filter — the rest is in the Black Forest (A4), and the air there is dead"`
- new: AR "أعطتكما نورا ورق زيتونٍ مجففًا وفلترًا — الباقي في الغابة السوداء (A4)، وهواؤها ميّت" / EN "Nora gave you both dried olive leaves and a filter — the rest is in the Black Forest (A4), and the air there is dead"

**Content/Story/Quests.txt:587**
- now: `invehicle "الغابة السوداء بعيدة (2.6 كم) — خذي دراجةً أو سيارة" "The Black Forest is far (2.6 km) — take a bike or a car"`
- new: AR "الغابة السوداء بعيدة (2.6 كم) — خذ دراجةً أو سيارة" / EN unchanged

**Content/Story/Quests.txt:598**
- now: `goto -89500 -70300 600 "عودي إلى المستوصف — موقده يعمل" "Back to the infirmary — its stove is lit" @-89500,-70450`
- new: AR "عُد إلى المستوصف — موقده يعمل" / EN unchanged

**Content/Story/Quests.txt:599**
- now: `have MountainTea 1 "اطبخي شاي الجبل على الموقد (الصناعة)" "Brew mountain tea on the stove (crafting)" @-89500,-70450`
- new: AR "اطبخ شاي الجبل على الموقد (الصناعة)" / EN unchanged

**Content/Story/Quests.txt:600**
- now: `use mia1pot MountainTea "اسقي الأطفال — القِدر على الطاولة" "Give the children the tea — the pot on the desk" @-88050,-69420`
- new: AR "اسقِ الأطفال — القِدر على الطاولة" / EN unchanged

**Content/Story/Quests.txt:603**
- now: `evening "ابقي مع الأطفال حتى الليل (استريحي في سريركِ أو قرب نارٍ مشتعلة)" "Stay with the children till nightfall (rest in your bed or by a burning fire)"`
- new: AR "ابقَ مع ميا والأطفال حتى الليل (استرح في سريرك أو قرب نارٍ مشتعلة)" / EN "Stay with Mia and the children till nightfall (rest in your bed or by a burning fire)"

**Content/Story/Quests.txt:613**
- now: `notice "في الصباح عاد الأطفال إلى بيوتهم. صار المستوصف لكِ — وصار شاي الجبل في الصناعة" "By morning the children were home. The infirmary is yours now — and mountain tea is in your crafting"`
- new: AR "في الصباح عاد الأطفال إلى بيوتهم. صار المستوصف لميا — وصار شاي الجبل في الصناعة" / EN "By morning the children were home. The infirmary is Mia's now — and mountain tea is in your crafting"

**Content/Story/Quests.txt:625**
- now: `talk narges SC_MIA2_0 "اسألي نورا عن رموز الدفتر" "Ask Nora about the notebook's codes" @-85460,-79951`
- new: AR "اسأل نورا مع ميا عن رموز الدفتر" / EN "Ask Nora about the notebook's codes, with Mia"

**Content/Story/Quests.txt:628**
- now: `notice "أعطتكِ نورا فلترين — هواء المنطقة الصناعية أسوأ هواءٍ في المدينة" "Nora gave you two filters — the industrial zone has the worst air in the city"`
- new: AR "أعطتك نورا فلترين — هواء المنطقة الصناعية أسوأ هواءٍ في المدينة" / EN unchanged

**Content/Story/Quests.txt:630**
- now: `invehicle "عيادة هورايزن بعيدة (2.8 كم، شمال المدينة) — خذي دراجةً أو سيارة" "The Horizon clinic is far (2.8 km, the north of the city) — take a bike or a car"`
- new: AR "عيادة هورايزن بعيدة (2.8 كم، شمال المدينة) — خذ دراجةً أو سيارة" / EN unchanged

**Content/Story/Quests.txt:643**
- now: `goto -88600 -69500 600 "عودي إلى المستوصف — فكّي رموز الدفتر" "Back to the infirmary — decode the notebook" @-88600,-69500`
- new: AR "عُد إلى المستوصف — ميا ستفكّ رموز الدفتر" / EN "Back to the infirmary — Mia will decode the notebook"

**Content/Story/Quests.txt:784**
- now: `evening "انتظري الليل — الراديو يلتقط أبعد (استريحي في سريركِ أو قرب نارٍ مشتعلة)" "Wait for night — the radio carries further (rest in your bed or by a burning fire)"`
- new: AR "انتظر الليل مع ميا — الراديو يلتقط أبعد (استرح في سريرك أو قرب نارٍ مشتعلة)" / EN "Wait for night with Mia — the radio carries further (rest in your bed or by a burning fire)"

Also in the scene list of chapter 5: `SC_MIA2_B` (:635) is written as "split": Eric leads the brute away while Mia searches the files room, yet the step at :637 sends the player to the handbook. With Eric played, one of the two must do both. Smallest change: Eric finds the handbook, text unchanged.

## 2d. Dual, spoken to two players

**Content/Story/Quests.txt:749**
- now: `notice "الصباح. موعدكما أمام البوابة الجنوبية للمستشفى" "Morning. Meet at the hospital's south gate"`
- new: AR "الصباح. ميا تنتظرك أمام البوابة الجنوبية للمستشفى" / EN "Morning. Mia is waiting for you at the hospital's south gate"

The other duals speak of Eric and Mia together and are correct as they are: :596, :641 (time cards), :822 (Walter's invitation).

## 2e. Comments in Quests.txt [PLAN]
Say the new rule in :59-67 (prologues), :298 and :300 ("Two players", "Alone"), :356 and :364, :684-689 ("Two quests run side by side, one per survivor"), :732 (decision D-12). Suggested for :59-67: `# Prologue: the game is Eric's (single player since 2026-12-23). Mia is an NPC; her day 731 is watched, not played.`

---

# 3. [BUILD] Voice script and other texts in the data

## 3a. Barks for switching between the two

**Content/Story/Dialogue.tsv:116**
- now: `BK_ERIC_033 BK_ERIC_033 L إريك حسنًا، اذهبي أنتِ. اللاعب يبدّل إلى ميا (اللعب الفردي)`
- new: no code plays it (searched Source/Game). DELETE from the voice script with its two voice files, or leave: it is never heard

**Content/Story/Dialogue.tsv:117**
- now: `BK_ERIC_034 BK_ERIC_034 L إريك أنا خلفكِ. اللاعب يبدّل إلى ميا ويأمرها أن تتبعه`
- new: no code plays it (searched Source/Game). DELETE from the voice script with its two voice files, or leave: it is never heard

**Content/Story/Dialogue.tsv:185**
- now: `BK_MIA_033 BK_MIA_033 L ميا حسنًا، اذهب أنت. اللاعب يبدّل إلى إريك (اللعب الفردي)`
- new: no code plays it (searched Source/Game). DELETE from the voice script with its two voice files, or leave: it is never heard

**Content/Story/Dialogue.tsv:186**
- now: `BK_MIA_034 BK_MIA_034 L ميا أنا خلفك. اللاعب يبدّل إلى إريك ويأمرها أن تتبعه`
- new: no code plays it (searched Source/Game). DELETE from the voice script with its two voice files, or leave: it is never heard

Sources: Tools/Story/script/1_eric.txt:214-215 and 2_mia.txt:85-86; Tools/Story/msa/1_eric.txt:64-65, 2_mia.txt:62-63, dirs_1.txt:63-64 and :135-136; Tools/Story/english/lines_en.txt:62-63 and :130-131; Content/Story/Dialogue_en.tsv:116-117 and :185-186.

KEEP every "the companion helps / heals / picks up" bark of Mia (BK_MIA_032, _035 to _041). Eric's halves of those (BK_ERIC_039, _041) are spoken only by an AI Eric and fall silent; harmless.

## 3b. Narration: no change needed
NAR_MIA_P (Mia's introduction), NAR_C01 ("two roads meet"), NAR_C08 ("each one walks a separate road") tell the story, they promise nothing. NAR_MIA_P is needed as the voice over the watched day 731.

## 3c. "Split" in the scene notes [PLAN]
"مقسوم" in Tools/Story/script/3_story_a.txt:355, 3_story_b.txt:45 and :368, and in msa/dirs_2.txt:109 and :182, dirs_3.txt:114 is a scene note, not shown. New word: "بالتناوب" (cutting between the two). dirs_3.txt:114 also still names tunnels ("الأنفاق تحت القلعة"), removed on 2026-12-15.

## 3d. Achievement (Source/Game/Core/SurvivalAchievements.cpp:18)
`MIA_TUNNEL`, "Day 731" / "اليوم 731", is given by `done_P_MIA`. The name can stay; the condition must follow however day 731 is told, otherwise nobody can ever get it. Its row in Steam_Page.md is in section 4.

---

# 4. [STORE] Docs/Steam_Page.md

**Docs/Steam_Page.md:40**
- now: `| Players | Single-player, Online Co-op (2), Shared/Split Screen Co-op (2) |`
- new: "| Players | Single-player |"

**Docs/Steam_Page.md:49**
- now: `### Short description (≤ 300 characters — this one is 255)`
- new: "(≤ 300 characters — this one is 250)"

**Docs/Steam_Page.md:50**
- now: `On Ash Day, a soldier sealed a hospital gate on orders, and a nurse was behind it. Two years later they meet as strangers in a poisoned America. Scavenge, craft and build a home, and bring the air back to a dying city, solo with an AI partner or in co-op.`
- new: "On Ash Day, a soldier sealed a hospital gate on orders, and a nurse was behind it. Two years later they meet as strangers in a poisoned America. Scavenge, craft and build a home, and bring the air back to a dying city. A single-player survival story."

**Docs/Steam_Page.md:60**
- now: `- Three endings decided by what you choose; in co-op, by a vote.`
- new: "- Three endings decided by what you choose."

**Docs/Steam_Page.md:82**
- now: `**Play it your way**`
- new: "**Play it your way**" may stay as the heading of the two lines below

**Docs/Steam_Page.md:83**
- now: `- **Solo:** your partner is an AI companion who follows, fights, heals you and rides along. Switch between Eric and Mia any time.`
- new: "- **Single-player, but not alone:** you are Eric. Mia is your companion: she follows, fights, heals you and rides along."

**Docs/Steam_Page.md:84**
- now: `- **Split screen** on one PC, or **online co-op** through Steam.`
- new: DELETE

**Docs/Steam_Page.md:89**
- now: `- Solo with an AI partner · split screen · online co-op`
- new: "- Single-player · a companion who fights and heals beside you"

**Docs/Steam_Page.md:99**
- now: `في يوم الرماد، أغلق جنديٌّ بوابةَ مستشفى تنفيذاً لأمر، وكانت خلفها ممرضة. بعد عامين يلتقيان غريبَين في أمريكا المسمومة. ابحث واصنع وابنِ بيتاً، وأعِد الهواء إلى مدينة تحتضر، وحدك مع رفيق ذكي أو مع صديقك.`
- new: last words: "...وأعِد الهواء إلى مدينة تحتضر. قصة نجاة للاعب واحد."

**Docs/Steam_Page.md:109**
- now: `- ثلاث نهايات تحددها اختياراتك، وفي اللعب الجماعي بالتصويت.`
- new: "- ثلاث نهايات تحددها اختياراتك."

**Docs/Steam_Page.md:132**
- now: `- **وحدك:** شريكك رفيق ذكي يتبعك ويقاتل ويداويك ويرافقك. بدّل بين إريك وميا متى شئت.`
- new: "- **لاعب واحد، لكنك لست وحدك:** أنت إريك، وميا رفيقتك: تتبعك وتقاتل وتداويك وترافقك."

**Docs/Steam_Page.md:133**
- now: `- **شاشة مقسومة** على جهاز واحد، أو **لعب جماعي عبر الإنترنت** من خلال Steam.`
- new: DELETE

**Docs/Steam_Page.md:138**
- now: `- وحدك مع رفيق ذكي · شاشة مقسومة · لعب جماعي عبر الإنترنت`
- new: "- لاعب واحد · رفيقة تقاتل وتداوي إلى جانبك"

**Docs/Steam_Page.md:146**
- now: `1. Survival · 2. Open World · 3. Story Rich · 4. Post-apocalyptic · 5. Zombies · 6. Co-op · 7. Online Co-Op · 8. Base Building · 9. Crafting · 10. Open World Survival Craft · 11. Third Person · 12. Split Screen · 13. Multiple Endings · 14. Atmospheric · 15. Singleplayer · 16. Driving · 17. Hunting · 18. Romance · 19. Early Access · 20. Exploration`
- new: drop 6 Co-op, 7 Online Co-Op, 12 Split Screen; move Singleplayer up. "1. Survival · 2. Open World · 3. Story Rich · 4. Singleplayer · 5. Post-apocalyptic · 6. Zombies · 7. Base Building · 8. Crafting · 9. Open World Survival Craft · 10. Third Person · 11. Multiple Endings · 12. Atmospheric · 13. Driving · 14. Hunting · 15. Romance · 16. Early Access · 17. Exploration" (three places free)

**Docs/Steam_Page.md:190**
- now: `9. الشاشة المقسومة (ناجيين، منظرين).`
- new: "9. ميا تداوي إريك أو تقاتل بجنبه (الرفيقة)."

**Docs/Steam_Page.md:208**
- now: `**بعدها ناقصة (تحتاج مشهد مرتّب، مو بس كاميرا):** 1–2 الملاذ قبل/بعد (لازم حفظ بيه الملاذ مبني)، 5 مشهد إريك وميا (لقطة من سينمائية)، 8 السيارة/القارب، 9 الشاشة المقسومة.`
- new: replace "9 الشاشة المقسومة" with "9 ميا الرفيقة"

**Docs/Steam_Page.md:212**
- now: `الخطّاف (5 ث: البوابة تنسد) ← المدينة المطفأة ← البرج يرجع يشتغل ← إريك وميا ← البناء والصنع ← القتال واللعب الجماعي ← الشعار + "Wishlist now".`
- new: "... ← البناء والصنع ← القتال ويّا ميا ← الشعار + \"Wishlist now\"."

**Docs/Steam_Page.md:225**
- now: `| Network | Broadband (online co-op) | Broadband |`
- new: "| Network | Not needed to play | Not needed to play |", or drop the row. (True only once Steam sessions are out.)

**Docs/Steam_Page.md:262**
- now: `- **Why Early Access?** "Second Breath is a large story-driven survival game made by a solo developer. Early Access lets players shape its balance, co-op and the later chapters while the world keeps growing."`
- new: "... Early Access lets players shape its balance and the later chapters while the world keeps growing."

**Docs/Steam_Page.md:265**
- now: `- **Current state:** "All 15 chapters and three endings are playable, solo with an AI partner, split screen or online co-op, in Arabic and English." ⬜ (عدّلها حسب الحالة وقت الإطلاق)`
- new: "All 15 chapters and three endings are playable in single-player, in Arabic and English."

**Docs/Steam_Page.md:280**
- now: `| MIA_TUNNEL | Day 731 | اليوم 731 | Mia's prologue done (Id kept for Steam) |`
- new: last column: "Mia's day 731 seen (Id kept for Steam)"

Unchanged: the two-heroes paragraphs (:55-59 and :104-108) describe the story and stay true.

## Press kit, privacy text, trailer

**Docs/Press_Kit.md:19**
- now: `| **Players** | 1–2: solo with an AI partner, split screen, online co-op |`
- new: "| **Players** | 1: single-player, with an AI companion |"

**Docs/Press_Kit.md:26**
- now: `On Ash Day, a soldier sealed a hospital gate on orders — and a nurse was behind it. Two years later they meet as strangers in a poisoned America. Survive, bring the air back district by district, and uncover what the gate was really hiding — alone with an AI partner, in split screen or online.`
- new: cut the ending: "... and uncover what the gate was really hiding."

**Docs/Press_Kit.md:36**
- now: `- Built for two: AI partner, split screen, or online co-op.`
- new: "- Never alone: Mia follows, fights and heals beside you."

**Docs/Press_Kit.md:57**
- now: `| **اللاعبون** | 1–2: وحدك مع رفيق ذكي، شاشة مقسومة، أونلاين |`
- new: "| **اللاعبون** | لاعب واحد، ومعه رفيقة يقودها الذكاء الاصطناعي |"

**Docs/Press_Kit.md:62**
- now: `يوم الرماد، عسكري سدّ بوابة مستشفى بأمر... وكانت وراها ممرضة. بعد سنتين يلتقيان غريبين في أمريكا المسمومة. انجُ، وأعد الهواء حياً بعد حي، واكتشف ما كانت البوابة تخفيه حقاً — وحدك مع رفيق ذكي، أو بشاشة مقسومة، أو أونلاين.`
- new: cut the ending: "... واكتشف ما كانت البوابة تخفيه حقاً."

**Docs/Press_Kit.md:69**
- now: `- مصممة لاثنين: رفيق ذكي، شاشة مقسومة، أو أونلاين.`
- new: "- لست وحدك: ميا تتبعك وتقاتل وتداويك."

**Docs/Privacy_EULA.md:13**
- now: `| اللعب الأونلاين | ✅ | عبر Steam (معرّف Steam، عنوان الاتصال بين الجهازين) | Steam يتعامل ويّاها حسب سياسته |`
- new: DELETE the row, or "| اللعب الأونلاين | ❌ | — | اللعبة للاعب واحد |"

**Docs/Privacy_EULA.md:25**
- now: `> **Online play.** Online co-op uses Steam. Steam provides your Steam ID and connects players; this is governed by Valve’s Privacy Policy.`
- new: "> **No online play.** The game is single-player. If you use Steam features such as achievements or cloud saves, Valve’s Privacy Policy applies."

**Docs/Privacy_EULA.md:35**
- now: `3. **الممنوع:** إعادة البيع، فك الكود للغش بالأونلاين، استعمال أصول اللعبة بمنتج ثاني.`
- new: drop "بالأونلاين": "إعادة البيع، فك الكود، استعمال أصول اللعبة بمنتج ثاني."

**Docs/Trailer_Script.md:26**
- now: `| **5. اللعب** | 0:52–1:10 | النجاة، القتال، السيارات، محطات التنقية، اللعب لاثنين |`
- new: "النجاة، القتال، السيارات، محطات التنقية، ميا بجنبك"

**Docs/Trailer_Script.md:54**
- now: `| 20 | 1:03 | **الشاشة المقسومة:** اثنين يلعبون (لقطة الواجهة الوحيدة) | — | **Play solo, split screen, or online.** |`
- new: shot 20: "ميا تداوي إريك وسط القتال" with the card "**You are not alone.**"

**Docs/Trailer_Script.md:62**
- now: `2 "يوم الرماد، عسكري سدّ بوابة مستشفى بأمر." · 3 "وكانت وراها ممرضة." · 4 "وما يعرفون بعض." · 6 "بعد سنتين، الهوا صار سم." · 9 "رجّع الأبراج." · 11 "رجّع الناس." · 14 "سر واحد ممكن يخسّره كل شي." · 20 "العبها وحدك، أو بشاشة مقسومة، أو أونلاين." · 21 "كل باب يحتاج اثنين." · 23 "البوابة ما انسدّت على العدوى." · 24 "انسدّت على العلاج." · 25 "أضفها لقائمة أمنياتك على Steam".`
- new: 20 becomes "لست وحدك." (21 "كل باب يحتاج اثنين." stays: it is the story)

**Docs/Trailer_Script.md:83**
- now: `- [ ] الشاشة المقسومة (لقطة 20) بجويستكين.`
- new: "- [ ] لقطة 20: ميا تداوي إريك."

**Docs/Store_Art_Brief.md:38**
- now: من `Steam_Page.md`: الملاذ بالفجر · وسط البلد بالهوا المسموم · البرج قبل/بعد · إريك وميا قريب · العشاء ببيت المجموعة · موجة الليل بضوء النار · السيارة بالساعة الذهبية · الشاشة المقسومة · برج الفلتر يشتغل بمحطة التنقية · الخريطة بالمناطق المحررة.
- new: replace "الشاشة المقسومة" with "ميا الرفيقة"

---

# 5. [PLAN] Design and planning documents

## Docs/GDD.md

**Docs/GDD.md:15**
- now: `| **النوع** | **أكشن-مغامرة نجاة بعالم مفتوح** بقصة كاملة، لاعب واحد أو اثنين (إريك وميا): فردي ويّا رفيق ذكي، شاشة مقسومة، أو أونلاين |`
- new: "... بقصة كاملة، **لاعب واحد**: تلعب إريك، وميا رفيقة ذكية"

**Docs/GDD.md:21**
- now: `**ليش "أكشن-مغامرة" مو "نجاة" بس؟** الدورة (الدرس 2 و4): نحدد النوع من **"شنو اللي يجيب اللاعب للعبة؟"**. عندنا ثلاث أشياء: القصة والشخصيات، استرجاع المناطق، والنجاة. القصة هي اللي تميزنا — فإحنا بخانة **The Last of Us / Days Gone** بس بعالم مفتوح ويّا صديق، مو بخانة **DayZ / Rust** (نجاة بلا قصة). هذا "عقد" ويّا اللاعب: يتوقع ق [...]`
- new: drop "ويّا صديق"

**Docs/GDD.md:29**
- now: `| **2. اثنين وباب واحد (الناس)** | إريك وميا هم القلب: سر بينهم، وعلاقة تكبر من غرباء لحبيبين، والملاذ يصير عائلة | المقدمتين، الفصول المشتركة، الرفيق اللي يمشي وياك، والتر وزوي وأهل الملاذ، تسجيلات لورا | "هل هذا يقرّب إريك وميا، أو يكشف شي عنهم أو عن الباب؟" |`
- new: the pillar stays, it is about the two characters. In the examples "المقدمتين، الفصول المشتركة" becomes "مقدمة إريك ويوم ميا 731، الفصول المشتركة"

**Docs/GDD.md:43**
- now: `- **الدافع:** قصة سينمائية كاملة **بالعربي ومسموعة بالصوت** — نادر جداً بالألعاب الكبيرة. يلعب ويّا **صديق** (Discord) بالليل.`
- new: drop "يلعب ويّا صديق (Discord) بالليل."

**Docs/GDD.md:47**
- now: `**الجمهور الثاني — لاعبين النجاة الجماعية (عالمياً، بالإنكليزي):**`
- new: "**الجمهور الثاني — لاعبين نجاة القصة الفردية (عالمياً، بالإنكليزي):**"

**Docs/GDD.md:48**
- now: `- يلعبون **7 Days to Die، Project Zomboid، Valheim، Sons of the Forest** ويّا صديق.`
- new: "يلعبون **Days Gone، The Long Dark، State of Decay، Dying Light** وحدهم." The old names are played with friends; confirm the new ones when the market part is next revised

**Docs/GDD.md:49**
- now: `- **الدافع:** تقدم مشترك، "شنو صار بليلتنا". القصة عندهم مكافأة إضافية، مو السبب.`
- new: "**الدافع:** بناء شي بإيدهم والوصول لنهاية قصة."

**Docs/GDD.md:50**
- now: `- هذا الجمهور يحتاج: لعب جماعي يشتغل بدون مشاكل، تقدم واضح، حرية.`
- new: "هذا الجمهور يحتاج: تقدم واضح، حرية، وحفظ ما يخرب."

**Docs/GDD.md:55**
- now: `- اللعب الجماعي لازم يكون **ممتع**، مو بس "يشتغل".`
- new: DELETE

**Docs/GDD.md:65**
- now: `| 7 Days to Die / Project Zomboid | الجماعي، البناء، الندرة | قلة القصة، التعقيد للجديد |`
- new: drop "الجماعي،" from what we take

**Docs/GDD.md:68**
- now: `**الفراغ اللي نملاه:** ماكو لعبة نجاة بعالم مفتوح بجودة عالية، **بقصة كاملة وحوار عربي مسموع**، ويّا لعب لاثنين.`
- new: drop "ويّا لعب لاثنين"

**Docs/GDD.md:70**
- now: `**ترند ننتبه له:** ألعاب النجاة كثيرة على Steam — لازم القصة ولعب الاثنين يبيّنون من **أول صورة وأول 10 ثواني من التريلر**.`
- new: "لازم القصة وعلاقة إريك وميا يبيّنون من ..."

**Docs/GDD.md:103**
- now: `| J | دفتر المهمات والتسجيلات | Q | تبديل الشخصية (إريك ↔ ميا) |`
- new: drop the Q cell (the key is free)

**Docs/GDD.md:133**
- now: `| الرفيق الذكي | يمشي وياك، يركب، يدل الطريق، يجيب أغراض | 2 | 🟡 |`
- new: "ميا (NPC رفيقة): تمشي وياك، تركب، تدل الطريق، تجيب أغراض، تداويك"

**Docs/GDD.md:134**
- now: `| الحفظ | حفظ واحد للمضيف: العالم والأغراض والقصة وكل ناجي، حفظ تلقائي بالخلفية | — | ✅ |`
- new: "حفظ واحد: العالم والأغراض والقصة وإريك وميا ..."

**Docs/GDD.md:135**
- now: `| اللعب الجماعي | شاشة مقسومة + Steam (لوبي ودعوة) | 2 | 🟡 (ما انجرّب بجهازين) |`
- new: DELETE the row, or "انشال 23 ديسمبر 2026 (قرار: لاعب واحد)"

**Docs/GDD.md:140**
- now: `- **الهيكل:** مقدمتين (إريك، ميا) ← الجزء 1 "نَفَس" (ف1–4) ← الجزء 2 "الأرض المسروقة" (ف5–11) ← الجزء 3 "القلب" (ف12–14) ← الخاتمة "البيت" (ف15) + نهايتين. 31 مهمة رئيسية و62 جانبية (منها 9 مواقع بناء، 11 لغز، 3 مهمات قتال).`
- new: "مقدمة إريك (وبيها يوم ميا 731 كمشهد) ← ..."; count of main missions to be recounted

**Docs/GDD.md:178**
- now: `- **نافذة الاسترجاع بـSteam ساعتين:** أول ساعتين لازم تكون أقوى شي باللعبة — المقدمتين + ف1 + ف2 + أول مهمة بعدها.`
- new: "مقدمة إريك"

**Docs/GDD.md:192**
- now: - UE 5.8، C++، World Partition (+ بث السيرفر)، Listen Server لاثنين (`MaxPlayers=2`)، Steam (AppID تجريبي 480 لحد ما ناخذ رقمنا).
- new: drop "Listen Server لاثنين (`MaxPlayers=2`)"; Steam only for the store, achievements and cloud. (It also still says UE 5.8.)

**Docs/GDD.md:210**
- now: `6. وين وصلنا (4×4 كم، 16 محطة تنقية، قصة كاملة بلغتين، لاعبين).`
- new: drop "لاعبين"

## Docs/Master_Plan.md

**Docs/Master_Plan.md:60**
- now: `| الأونلاين | 🟡 مبني، ما انجرّب بجهازين |`
- new: "انشال (قرار 23 ديسمبر: لاعب واحد)"

**Docs/Master_Plan.md:71**
- now: `| **المرحلة A** ("انلعبت"، لحد 20 ديسمبر) | ~45% | القصة ما انلعبت كاملة، الأونلاين ما انجرّب، التسويق ما بدا |`
- new: drop "الأونلاين ما انجرّب"; the percentage can be recounted

**Docs/Master_Plan.md:86**
- now: `6. **اللعب الجماعي** انجرّب ساعات بجهازين (أونلاين) وبالشاشة المقسومة.`
- new: DELETE the 1.0 condition

**Docs/Master_Plan.md:112**
- now: - تجربة الأونلاين بجهازين ويّا صديق (`Docs/Online_Test_M02.md`).
- new: DELETE

**Docs/Master_Plan.md:116**
- now: `- **شرط الإنهاء:** القصة انلعبت كاملة مرة وحدة بلا softlock، والأونلاين انجرّب ساعة.`
- new: "القصة انلعبت كاملة مرة وحدة بلا softlock."

**Docs/Master_Plan.md:147**
- now: `- **ديمو:** المقدمتين + الفصل 1 + 2 (أول ساعة ونص)، يحفظ تقدّم اللاعب.`
- new: "مقدمة إريك + الفصل 1 + 2"

**Docs/Master_Plan.md:180**
- now: `| **2** (30 نوفمبر – 6 ديسمبر) | أصلّح ملاحظاتك بنفس اليوم · أصوّر مواد أول مقطع | تلعب الفصول 3–8 وتكتب سجل التوازن · تجربة الأونلاين ويّا صديق |`
- new: past week: leave, or strike the online trial

**Docs/Master_Plan.md:238**
- now: `| الأونلاين يخرب ويّا لاعبين حقيقيين | متوسط | تجربة جهازين بالمرحلة A، وPlaytest بالمرحلة D؛ إذا ما ضبط نعلنه "تجريبي" |`
- new: DELETE the risk

**Docs/Master_Plan.md:277**
- now: `| 3 | الأونلاين بالإطلاق: كامل لو "تجريبي"؟ | حسب تجربة الجهازين |`
- new: close it: "✅ ماكو أونلاين (23 ديسمبر)"

Also add a row to its decision/change log (around :294) with date 2026-12-23.

## Docs/Checklist.md

**Docs/Checklist.md:36**
- now: `- [~] الموجة 3 (14 نوفمبر): B-17، B-22 (أول نسخة Shipping وعبرت الفحص)، B-28، B-30 خلصت؛ B-29 وU-01 نصّها. M-01 نصّها بـAppID 480 (لوبي Steam ودعوات؛ وتصلّحت الاستضافة اللي كانت تعلّگ). باقي: M-02.`
- new: close M-01 and M-02 as cancelled

**Docs/Checklist.md:195**
- now: `- [~] اللعب الجماعي بالسيارات — (9 نوفمبر) اللاعب الثاني يركب جنب السايق (E على سيارة بيها سايق: "اركب جنب السايق")، ويطلع بـE (مو بسرعة عالية). تجرّب بالشاشة المقسومة: ركبت ميا جنب إريك بـ55 كم/س. باقي: تجربة أونلاين حقيقية، والدراجات بلا مقعد ثاني`
- new: cancel what is left (online, second seat)

**Docs/Checklist.md:215**
- now: `- [x] **شاشة مقسومة على نفس الجهاز** (27 أكتوبر): جنب بعض أو فوق وجوّه (من الإعدادات)، كل لاعب صورة 16:9 والباقي سواد (على شاشة 32:9 جنب بعض = شاشتين كاملة)، واجهة لكل لاعب، الجويستك الثاني يدوس X وتطلع الزوجة/الزوج جنبك — تجرّبت بالصور`
- new: leave as history, add "(انشالت 23 ديسمبر)"

**Docs/Checklist.md:218**
- now: `- [x] تخفيف الجودة لحالها وقت القسمة (7 نوفمبر): لما يدخل اللاعب الثاني، دقة الرسم تنزل لـ70% من اللي چانت (TSR يرجّع الوضوح) والحشيش أخف (60%) وأقرب (70%)؛ لما يطلع يرجع كلشي مثل ما چان. بالغابة على 5120×1440 مقسومة: **17 ← 26 إطار** (القراءة الثانية 23 ← 30.5). على 1080p: 36 ← 42. باقي: ما تجرّب خروج اللاعب الثاني ورجوع الجودة [...]`
- new: same

**Docs/Checklist.md:219**
- now: `- [ ] جويستكين (الاثنين بجويستك)، خروج اللاعب الثاني، حفظ كل لاعب لحاله`
- new: DELETE the open item

**Docs/Checklist.md:220**
- now: `- [ ] **تجربة لعب أونلاين حقيقية (لاعبين)**`
- new: DELETE the open item

**Docs/Checklist.md:237**
- now: `- [x] **الإيقاف**: بطاقة المهمة والمكان والوقت، و**اللعبة توقف فعلاً** إذا تلعب وحدك (أونلاين ما توقف)`
- new: drop "(أونلاين ما توقف)"

**Docs/Checklist.md:303**
- now: `- [x] تصويت النهاية (لعب جماعي) — (9 نوفمبر) باختيار الفصل 14 (SC_FN2_A) إذا أكثر من لاعب: الكل يصوّت، الأكثرية تقرر، والتعادل يقرره المضيف. اللي صوّت يشوف "صوتك وصل، ننتظر الباقين". تجرّب بلاعبين بالشاشة المقسومة (تعادل ← اختيار المضيف). ما تجرّب أونلاين حقيقي`
- new: leave as history, add "(انشالت)"

**Docs/Checklist.md:304**
- now: `- [x] 🆕 اللعب بميا (8 نوفمبر): الأبواب الخاصة بإريك (يرفع البوابة) يسويها إريك وحده إذا تلعب بميا، والفصول المقسومة تبدّل بينهم صح. تجرّب: الفصل 9 كامل بميا، والفصل 8 طريق ميا لحد التبديل لإريك. الجمل ما تحتاج تغيير لأن الاثنين حاضرين بالمشهد دايماً (الخيارات يحچيها إريك، وإنت تختار)`
- new: same

**Docs/Checklist.md:306**
- now: `- [ ] الفصل 1 والفصل 8 كاملين بميا من لعبة جديدة: اختباري التلقائي ما يكدر يسويها (مقدمة ميا تشتغل ويّاها)، تحتاج تجربها إنت`
- new: DELETE the open item

**Docs/Checklist.md:423**
- now: `- [x] 🆕 **مستويات الصعوبة** (8 نوفمبر): الإعدادات ← اللعبة ← الصعوبة: **قصة** (الضربة تأذي 40%، الجوع والعطش والفلتر بنص السرعة، الزومبي صحته 70%)، **عادي** (مثل قبل)، **صعب** (ضرر ×1.5، احتياجات ×1.3، صحة الزومبي ×1.25). اختيار المضيف يمشي على الكل، ويتغير فوراً حتى بلعبة محفوظة. تجرّب: الرقم بالسجل ومقدمة إريك خلصت على "قصة"،  [...]`
- new: drop "اختيار المضيف يمشي على الكل"

**Docs/Checklist.md:470**
- now: `- [~] مشاهد المستوصف: الكاميرا العادية تدخل بجسم الشخصية بالسقوف الواطية — (9 نوفمبر) صلّحتها: لما الكاميرا تقرب أقل من 45 سم من الراس (غرف ضيقة، سقف واطي) الشخصية تختفي من شاشتك إنت بس (شريكك بالشاشة المقسومة يشوفها)، وترجع لما الكاميرا تبعد 60 سم. ما تجرّبت بالعين: جرّبها بالمستوصف وگلي`
- new: drop the remark on the other screen

**Docs/Checklist.md:478**
- now: `- [x] نص "الاستضافة": "حتى 7 من أصدقائك" ← "حتى 3"`
- new: leave, history

The heading "الحفظ واللعب الجماعي" (just above :212) becomes "الحفظ". Line :217 "الانضمام بـX" loses those words. Line :55 is history. Add the new work as its own section 0 item.

## Docs/Marketing.md

**Docs/Marketing.md:39**
- now: `4. **لاعبين:** شاشة مقسومة + أونلاين + رفيق ذكي.`
- new: "4. **إريك وميا:** لاعب واحد، ورفيقة تقاتل وتداويك."

**Docs/Marketing.md:73**
- now: `| **منو** | اللاعب العربي 16–35، PC | لاعبين النجاة الجماعية عالمياً |`
- new: second audience: "لاعبين نجاة القصة الفردية عالمياً"

**Docs/Marketing.md:74**
- now: `| **يحب** | The Last of Us، Days Gone، Dying Light | 7 Days to Die، Project Zomboid، Valheim |`
- new: second column to match GDD:48

**Docs/Marketing.md:75**
- now: `| **يريد** | قصة بلغته، يلعب ويّا صديق | تقدم مشترك، حرية، بقاء |`
- new: first column "قصة بلغته"; second "بناء، حرية، بقاء"

**Docs/Marketing.md:77**
- now: `| **الرسالة** | "قصة كاملة بالعربي، بالصوت" | "Co-op survival with a story worth finishing" |`
- new: "A survival game with a story worth finishing"

**Docs/Marketing.md:111**
- now: `| 8 | الشاشة المقسومة: اثنين يلعبون | 20 ث | "العبها ويّا صديقك" |`
- new: clip 8: "ميا تنقذك بآخر لحظة" · 20 ث · "لست وحدك"

**Docs/Marketing.md:127**
- now: `| **الإعلان (Reveal)** | يناير 2027 مع الصفحة | 60–90 ث | الخطّاف (5 ث) ← العالم المطفأ ← الاسترجاع ← إريك وميا ← القتال واللعب الجماعي ← "Wishlist now" |`
- new: "... ← إريك وميا ← القتال ← \"Wishlist now\""

**Docs/Marketing.md:134**
- now: عشر لقطات مكتوبة بـ`Steam_Page.md`: الملاذ بالفجر، وسط البلد بالهوا المسموم، البرج قبل/بعد، إريك وميا قريب، العشاء، موجة الليل، السيارة بالساعة الذهبية، الشاشة المقسومة، برج الفلتر يشتغل بمحطة التنقية، الخريطة. **وضع التصوير، Epic، 4K، بلا واجهة.**
- new: replace with "ميا الرفيقة"

**Docs/Marketing.md:184**
- now: `| **Steam Next Fest** | يونيو 2027 (يتكرر فبراير/يونيو/أكتوبر) | **ديمو:** المقدمتين + ف1–2 (~ساعة ونص) + بث مباشر |`
- new: "مقدمة إريك + ف1–2"

## Docs/TDD.md

**Docs/TDD.md:15**
- now: `| **اللاعبين** | 1–2: فردي ويّا رفيق ذكي، شاشة مقسومة، أو أونلاين (Listen Server) |`
- new: "1: فردي ويّا رفيقة ذكية (ميا)"

**Docs/TDD.md:72**
- now: | `ASurvivalGameMode` | يبدي الجلسة (جديدة / Continue)، يولّد الناجين، الحفظ التلقائي بالخلفية، الرفيق الذكي (`UpdateCompanion`)، `PlayAs` (تبديل الناجي بالقصة)، الموت والرجوع |
- new: drop "`PlayAs` (تبديل الناجي بالقصة)" when the code goes

**Docs/TDD.md:92**
- now: - **النموذج:** Listen Server، الخادم هو صاحب الحقيقة (Server-authoritative). العميل يرسل طلبات (`Server*` RPC)، والخادم يقرر ويكرّر (Replicate).
- new: "**النموذج:** لعبة Standalone. الكود الداخلي مكتوب Server-authoritative (`Server*`، Replicated، HasAuthority) ويبقى مثل ما هو لأن الـStandalone هو الخادم."

**Docs/TDD.md:93**
- now: - **الحد:** `MaxPlayers = 2` (إريك وميا).
- new: "لاعب واحد (إريك)؛ ميا NPC"

**Docs/TDD.md:94**
- now: `- **Steam:** OnlineSubsystemSteam + SteamSockets (رجوع لـIpNetDriver إذا Steam مو موجود). AppID تجريبي **480** لحد ما ناخذ رقمنا. لوبي بالاستضافة، و"ادعُ صديق" من قائمة الإيقاف. الصوت مطفي.`
- new: Steam only for achievements and cloud; lobby and invite removed

**Docs/TDD.md:95**
- now: - **World Partition بالخادم:** `wp.Runtime.EnableServerStreaming=1` (+Out) — بدونها الاستضافة كانت تحمّل كل الخلايا وتعلّگ.
- new: written for hosting; whether the setting still matters is for the config brief

**Docs/TDD.md:96**
- now: `- **الشاشة المقسومة:** لاعب ثاني بالجويستك يدوس X وينضم، شاشتين 16:9 (فوق/تحت أو جنب جنب)، HUD لكل لاعب.`
- new: DELETE

**Docs/TDD.md:98**
- now: - **ما انجرّب:** جهازين حقيقيين (M-02). الخطة: `Docs/Online_Test_M02.md`.
- new: DELETE

**Docs/TDD.md:160**
- now: `- العملاء ما يحفظون؛ المضيف يحفظ الكل.`
- new: "اللعبة تحفظ كل شي بملف واحد."

**Docs/TDD.md:191**
- now: - كل الشاشات C++ (UMG + Slate): `SurvivalHUD`، `SurvivalScreens` (القوائم، اختيار الشخصية)، `InventoryUI`، `CraftingUI`، `MarketUI`، `MapUI`، `JournalUI`، `DialogueUI`، `ChapterCard`، `LoadingScreen` (MoviePlayer)، `PhotoMode`، `PadCursor`.
- new: drop "اختيار الشخصية"

**Docs/TDD.md:328**
- now: | الأونلاين ما انجرّب بجهازين | عالية | المرحلة A (`Master_Plan.md`) |
- new: DELETE

## Docs/QA_Playtest_Plan.md

**Docs/QA_Playtest_Plan.md:4**
- now: > وثائق قريبة: `Master_Plan.md` (المرحلة A "انلعبت")، `Review_2026-11-22.md` (السلبية 1)، `Online_Test_M02.md` (تجربة الأونلاين)، `Balance.md`، `TDD.md` القسم 10 (أدوات الاختبار).
- new: drop the online reference

**Docs/QA_Playtest_Plan.md:14**
- now: `2. الأونلاين انجرّب **ساعة بجهازين**.`
- new: DELETE the exit condition

**Docs/QA_Playtest_Plan.md:33**
- now: | **D** | الأونلاين بجهازين | إنت + صديق | الأسبوع 2 | `Online_Test_M02.md` |
- new: DELETE type D

**Docs/QA_Playtest_Plan.md:81**
- now: `| **1** | المقدمتين (إريك، ميا) + بطاقة الزمن | تعليمات أول مرة تطلع وتختفي؟ مخيم غابة B4؟ الفأس بالبداية من الحجار والغصنين (تصلّح 12 ديسمبر) يبين واضح؟؛ **ليلة إريك وحده: الفأس والخشب، النار، الملجأ بالمطرقة، السرير، الرماديين، الصيد** — والتر يطلع من جدار محطة D4 الغربي؟ ميا من محطة D2 الميتة على طريق النهر والفلتر |`
- new: "مقدمة إريك + مشهد يوم 731"

**Docs/QA_Playtest_Plan.md:86**
- now: `| **6** | ف8 (C08_ERIC، C08_MIA، C08_R) | **تبديل الشخصية باللعب الفردي** (المزرعة ← المستشفى)، مفتاح ميغان، الراديو |`
- new: "المزرعة، مشهد ميا بالمستشفى، مفتاح ميغان، الراديو"; mission ids to follow Quests.txt

**Docs/QA_Playtest_Plan.md:91**
- now: `| **11** | ف12 "سقوط القلعة" (كل أجزاءه) | **الطريقين** (البوابة / السور الجنوبي)، الساحة، دانيال ينضرب |`
- new: "البوابة الشمالية، ميا بالراديو، الساحة، دانيال ينضرب"

**Docs/QA_Playtest_Plan.md:146**
- now: `| محطات التنقية | 🟡 | مكتب التحكم، تشغيل/إطفاء، البرج الضعيف، السفر لكل برج، لاعبين اثنين (D4 وD3 وD2 انجرّبت 15 ديسمبر) |`
- new: drop "لاعبين اثنين"

**Docs/QA_Playtest_Plan.md:156**
- now: `| الشاشة المقسومة | 🟡 | جويستك ثاني، القوائم بالجويستك |`
- new: DELETE

**Docs/QA_Playtest_Plan.md:202**
- now: `- [ ] الأونلاين انجرّب ساعة بجهازين (ويّا النتايج مكتوبة).`
- new: DELETE

## Docs/Demo_Design.md

**Docs/Demo_Design.md:9**
- now: `**أكبر دفعة wishlists باللعبة.** الديمو لازم يخلّي اللاعب يريد يكمّل: يشوف القصة، ويحس بالنجاة، ويجرّب اللعب لاثنين — وينتهي بسؤال.`
- new: replace "ويجرّب اللعب لاثنين" with "ويتعلّق بإريك وميا"

**Docs/Demo_Design.md:15**
- now: `| مقدمة ميا | P_MIA | ~15–20 د |`
- new: "مشهد يوم 731 | — | ~2 د"; the total at :18 drops by about 15 minutes

**Docs/Demo_Design.md:27**
- now: `- **اللعب لاثنين:** ✅ فردي ويّا رفيق، شاشة مقسومة، أونلاين (إذا ضبط بالمرحلة D).`
- new: DELETE

**Docs/Demo_Design.md:49**
- now: - [ ] المقدمتين والفصل 1–2 بلا أي خطأ S1/S2 (`QA_Playtest_Plan.md`).
- new: "مقدمة إريك والفصل 1–2 ..."

## Docs/UI_UX_Design.md

**Docs/UI_UX_Design.md:13**
- now: `5. **الجويستك مواطن من الدرجة الأولى:** كل شي يشتغل بيه (لعب الاثنين بالشاشة المقسومة يعتمد عليه).`
- new: drop the words in brackets; the rule itself stays

**Docs/UI_UX_Design.md:25**
- now: `├─ لعبة جديدة ── تأكيد (إذا أكو حفظ) ── اختيار الشخصية ── شاشة التحميل ── اللعب`
- new: "لعبة جديدة ── تأكيد (إذا أكو حفظ) ── شاشة التحميل ── الفلم ── اللعب"

**Docs/UI_UX_Design.md:26**
- now: `├─ استضافة (أونلاين) ─────────────┘`
- new: DELETE

**Docs/UI_UX_Design.md:35**
- now: `├─ Esc الإيقاف: كمّل | احفظ | ادعُ صديق | الإعدادات | القائمة الرئيسية | خروج`
- new: drop "ادعُ صديق"

**Docs/UI_UX_Design.md:49**
- now: `| **اختيار الشخصية** | نفس ليل النار والاثنين بيه، المختار يتقدّم؛ نار حقيقية (Niagara) ويراعات؛ الاسم والقصة بلوحة | ✅ |`
- new: DELETE the row

**Docs/UI_UX_Design.md:57**
- now: `| **الإيقاف** | العالم مضبّب + بطاقة المهمة؛ كمّل، احفظ (المضيف)، ادعُ صديق، إعدادات، قائمة رئيسية، خروج | ✅ |`
- new: drop "(المضيف)" and "ادعُ صديق"

**Docs/UI_UX_Design.md:124**
- now: `| Q | تبديل الشخصية (فردي) |`
- new: DELETE

**Docs/UI_UX_Design.md:135**
- now: `- **الانضمام بالشاشة المقسومة:** الجويستك الثاني يدوس **X**.`
- new: DELETE

**Docs/UI_UX_Design.md:141**
- now: `- **المقدمتين تعلّمن:** إريك (القتال، التفتيش، المسدس)، ميا (الهوا، الفلتر، الإسعاف، المشي الهادي بالشوارع الميتة).`
- new: "المقدمة تعلّم إريك (القتال، التفتيش، المسدس)، والهوا والفلتر بمحطة D4 (ف1)"

## Docs/Level_Design.md

**Docs/Level_Design.md:25**
- now: `7. **الطريق يعلّم**: المقدمتين يعلّمون الأنظمة بالمكان (ميا: الهوا والفلتر بالشوارع الميتة من محطة D2 لـD4؛ إريك: القتال والتفتيش بالطريق).`
- new: same idea: the air and the filter are now taught in the D4 plant (JM1), not on the road from D2

**Docs/Level_Design.md:131**
- now: `- **القصة:** ف12 "سقوط القلعة": **طريقين** (إريك: البوابة الشمالية / ميا: السور الجنوبي وفتحة التموين) يلتقون بالساحة.`
- new: keep, with "ميا بلا لعب" beside the south wall

**Docs/Level_Design.md:142**
- now: `- **القصة:** ف8 (C08_MIA)، ف9 "بوابة الجنوب" — **أهم مكان عاطفي باللعبة**.`
- new: place kept: chapter 9 is played there; C08_MIA is a scene

## Docs/Quest_Design.md

**Docs/Quest_Design.md:46**
- now: | 0ب | P_MIA اليوم 731 | محطة D2 الميتة ← طريق النهر ← الساحة الفاضية | 🍲 الهوا والفلتر، 🔍 الطباشير، ⚔️ | SC_MIA_P4/5، `LS_P_MIA_Boiler` (غرفة التحكم بمحطة التنقية D2 على السطح)، `LS_P_MIA_Sun` (تدخل من بوابة محطة D4 للساحة) |
- new: mark "مشهد، مو لعب"

**Docs/Quest_Design.md:56**
- now: `| 8 | C08_MIA طريقين — ميا | جناح الأطفال (الطابق الثاني بمستشفى D2) | 🍲 الكمامة، ⚔️ 2×3، 🔍 المفتاح | SC_MIA5_A/B |`
- new: mark "مشهد، مو لعب"

**Docs/Quest_Design.md:71**
- now: `| 12 | C12_MIA السور الجنوبي | فتحة التموين ← مخزن المطبخ، القلعة | 🕵️ + ⚔️، 🔧 الزنزانة | — |`
- new: mark "بالراديو / مشهد، مو لعب"

Lines :13 and :32 (every puzzle needs the two of them) stay true with Mia as companion: she is called with E.

## Docs/Art_Bible.md

**Docs/Art_Bible.md:187**
- now: `- **العربي من اليمين لليسار** بكل الشاشات (اختيار الشخصية: الشخصية دايماً يسار، والنص يمين).`
- new: drop the example in brackets

**Docs/Art_Bible.md:197**
- now: `- **اختيار الشخصية:** 🆕 نفس ليل النار، الاثنين بالمشهد، نار حقيقية ويراعات، المختار يتقدّم (كانت خلفية سودا).`
- new: DELETE

## Docs/Audio_Design.md

**Docs/Audio_Design.md:87**
- now: `M1 القائمة (لحن البيت) · M2 اختيار الشخصية · M3 شاشة التحميل (تتكرر بدل الصمت) · M5 الموت (قصير، مرة وحدة) · E8 التترات.`
- new: drop "M2 اختيار الشخصية"

**Docs/Audio_Design.md:151**
- now: `- **الصراخ لما يشوفك** (ينسمع عند الكل بالأونلاين).`
- new: drop the words in brackets

## Docs/Music_List.md

**Docs/Music_List.md:78**
- now: `| S20 | 12 | الهجوم على القلعة (مقسوم) | أكشن طويل |`
- new: "(إريك بالبوابة وميا بالسور)"

**Docs/Music_List.md:103**
- now: `| M2 | اختيار الشخصية | خفيف، أقصر |`
- new: drop, or free the track for another screen

**Docs/Music_List.md:154**
- now: `| القائمة / اختيار الشخصية / شاشة التحميل | M1 / M2 / M3 (تتكرر بلا قطع) |`
- new: drop M2

## Docs/Music_Prompts.md

**Docs/Music_Prompts.md:411**
- now: `### M2 — اختيار الشخصية`
- new: keep as record, mark unused

## Docs/Launch_Checklist.md

**Docs/Launch_Checklist.md:22**
- now: `- [ ] AppID حقيقي بدل 480 (الأونلاين والإنجازات)`
- new: "(الإنجازات والحفظ السحابي)"

**Docs/Launch_Checklist.md:49**
- now: `- [ ] تأكد إن الصفحة تبيع، والتحميل يشتغل، والأونلاين يتصل`
- new: drop "والأونلاين يتصل"

## Docs/Timeline.md

**Docs/Timeline.md:37**
- now: `| **A — "انلعبت"** | 23 نوفمبر – 20 ديسمبر 2026 | 4 أسابيع | تلعب الفصول 3–15 بالنسخة المطبوخة، أونلاين بجهازين، جولة تصوير، أول 3 مقاطع (بعد تصليح الحركات)؛ ~~حساب Steamworks~~ ← فبراير 2027 | القصة انلعبت كاملة بلا تعليق، والأونلاين انجرّب ساعة | 🟠 هسه (~40%، متأخرة ~أسبوعين) |`
- new: drop the online trial and "والأونلاين انجرّب ساعة"

**Docs/Timeline.md:41**
- now: `| **E — Next Fest** | يونيو 2027 | شهر | ديمو (المقدمتين + الفصلين 1 و2)، بث، يوتيوبرز عرب | الديمو منشور، والـwishlists انقاست | ⬜ |`
- new: "مقدمة إريك + الفصلين 1 و2"

Line :25 is history and stays.

## Docs/Engine_Upgrade_5.9.md

**Docs/Engine_Upgrade_5.9.md:35**
- now: | الشاشة المقسومة | `USurvivalViewportClient::LayoutPlayers` (صندوقان 16:9) + حماية من كراش الشعر الخاص بـ5.8 | `Source/Game/UI/SurvivalViewportClient.cpp:15-50` |
- new: no longer to be tested

**Docs/Engine_Upgrade_5.9.md:61**
- now: | الشبكة | cvar جديد `net.SupportsListenServers`، وتغييرات في `QueuedActorChannel` و`NetRootObjectFactory` **[ملخّص]**. لا ذكر لوضع Iris الافتراضي | نستضيف listen server، فيجب التأكد أن القيمة = 1. |
- new: no longer matters

**Docs/Engine_Upgrade_5.9.md:87**
- now: | 7 | **الشاشة المقسومة** | `SurvivalViewportClient.cpp:20` حماية لكراش `InternalRenderSimpleLightsForHair` (خاص بـ5.8) | قد يكون انصلح وقد يكون لا | 🟠 | S | نُبقي الحماية. نختبر JM1 بشاشة مقسومة 10 دقائق مع إطلاق نار قرب شعر ميا. إزالة الحماية قرار لاحق وليست جزءاً من الترقية. |
- new: DELETE the test

**Docs/Engine_Upgrade_5.9.md:88**
- now: | 8 | **الأونلاين (Steam)** | `SurvivalSessions.cpp` (OSS v1: CreateSession/Invite/Join)، SteamSockets | لا تغيير معلن في OSS. `net.SupportsListenServers` جديد | 🟠 | S | `net.SupportsListenServers` = 1 في الـconsole. جلسة على جهازين ≥ 30 دقيقة حسب `Online_Test_M02.md` (Host ← Invite ← Join ← حفظ ← خروج). |
- new: DELETE the test

**Docs/Engine_Upgrade_5.9.md:212**
- now: 13. **أونلاين على جهازين** ≥ 30 دقيقة (`Online_Test_M02.md`): Host ← Invite عبر Steam ← Join ← قتال ← سيارة (راكب) ← حفظ ← خروج ورجوع. ✅ بلا انقطاع ولا اختلاف في الحالة بين الجهازين.
- new: DELETE day 5 step 13

**Docs/Engine_Upgrade_5.9.md:398**
- now: `7. جلسة الأونلاين أو دعوة Steam تفشل.`
- new: DELETE the stop condition

Also :140 (phase A condition), :193-197 (day 3 split screen), :210 (day 5 heading), :395 and :407. This matters in January: the split-screen day and the two-PC session drop out of the plan.

## Docs/Online_Test_M02.md
The whole file: delete, or put on top "ملغى 23 ديسمبر 2026: اللعبة للاعب واحد". References to it: Master_Plan:112, QA_Playtest_Plan:4 and :33, TDD:98, Engine_Upgrade_5.9:88 and :212, Review_2026-11-22:77, make_regression_59.py:64.

## Docs/Review_2026-11-13.md, Docs/Review_2026-11-22.md, Docs/Playtest, Docs/Purchase_List.md
The reviews are dated records: leave the text, add one line at the top ("من 23 ديسمبر: M-01، M-02، D-04، D-12، والنقاط عن اللعب الجماعي ملغاة"). Open entries that would mislead: Review_2026-11-22.md:75-78 (the trial with a friend) and :162 (decision 4). Purchase_List.md has nothing to change.

## Tools/QA/make_regression_59.py (makes Docs/QA/Regression_5.9.xlsx)
Drop the SPLIT-01..14 cases (:49-63) and the NET cases (from :64). In SOLO-03 (:31) replace "first co-op quest" with "JM1". Keep a "settings with pad" case (SPLIT-07): it is not about two players.

## Story documents

**Docs/Story/00_Story_Bible.md:182**
- now: `- **باللعب:** كل لغز يحتاج الاثنين: هو يرفع البوابة وهي تزحف، هي تفك القفل وهو يحميها. باللعب الفردي الثاني رفيق ذكي، وتكدر تبدّل بينهم.`
- new: "... وهو يحميها. اللاعب إريك دايماً، وميا رفيقة ذكية."

**Docs/Story/00_Story_Bible.md:183**
- now: `- **فصلين بطريقين** (ف8 وف12): كل واحد بمكان، مصممين للشاشة المقسومة.`
- new: "**فصلين بطريقين** (ف8 وف12): كل واحد بمكان؛ نلعب طريق إريك، وطريق ميا مشاهد وراديو."

**Docs/Story/00_Story_Bible.md:246**
- now: `| المقدمة: طريقين | 0أ إريك "العودة" (P_ERIC)، 0ب ميا "اليوم 731" (P_MIA). باللعب الفردي تلعب مقدمتك، بعدين بطاقة زمن، بعدين مقدمة الثاني |`
- new: "المقدمة: إريك \"العودة\" (P_ERIC)، وبعدها يوم ميا 731 كمشهد"

**Docs/Story/00_Story_Bible.md:255**
- now: `| 0ب | اليوم 731 | P_MIA | شون يموت ("ابقوا بالداخل")، اليوم 729، محطة D2 الميتة، طريق النهر، الطباشير على حايط محطة D4، والتر وهايلي بالساحة الميتة |`
- new: mark "مشهد"

**Docs/Story/00_Story_Bible.md:263**
- now: `| 8 | طريقين | C08_ERIC، C08_MIA، C08_R | هو: ليلي بالشق، يكمّل العد. هي: الجناح، مفتاح ميغان. الراديو: "...إنتي، صني." |`
- new: mark her part "مشهد"

**Docs/Story/00_Story_Bible.md:268**
- now: `| 12 | سقوط القلعة | C12، C12_ERIC، C12_MIA، C12_M | الدفتر: "إلى إريك." أول قبلة. البوابة الشمالية / السور الجنوبي ووالتر. الساحة |`
- new: mark her part "راديو / مشهد"

**Docs/Story/18_Eric_and_Mia.md:11**
- now: `> اللعب: فردي (الثاني رفيق ذكي، تبدّل بزر)، شاشة مقسومة، أو أونلاين. القصة لإريك وميا بس.`
- new: "اللعب: لاعب واحد (إريك). ميا رفيقة ذكية (NPC). القصة لإريك وميا بس."

**Docs/Story/18_Eric_and_Mia.md:93**
- now: `| المقدمة: طريقين | 0أ إريك (P_ERIC)، 0ب ميا (P_MIA) |`
- new: as the bible :246

**Docs/Story/18_Eric_and_Mia.md:106**
- now: `**0ب "اليوم 731" (P_MIA).** شون يموت ("ابقوا بالداخل")، اليوم 729، محطة D2 الميتة، طريق النهر جنوب (محطة المصب D3 هواها نظيف)، الطباشير على حايط محطة D4 ("في الملاذ أحياء. لا تخافوا."). الساحة الميتة، والتر وحده ويّا **هايلي** (يتيمة لگاها قبل أسبوع). ميا تخيّط إيد هايلي.`
- new: add "(مشهد، مو لعب)"

**Docs/Story/18_Eric_and_Mia.md:116**
- now: `**8 "طريقين" (C08).** هو: ليلي بالشق ("جيب جيش")، أول مرة يكمّل العد. هي: الجناح، بصمة سارة، **مفتاح ميغان**، والبوابة تحتاج واحد يرفعها. الراديو: "...إنتي، صني." "لگيت مفتاح البوابة. تعال."`
- new: add "طريق ميا يُعرض، ما يُلعب"

**Docs/Story/18_Eric_and_Mia.md:128**
- now: `**12 "سقوط القلعة" (C12).** الكتيبة + رجال الجبل. الدفتر: "إلى إريك." أول قبلة. ذكرى ليلة البوابة (صوت ميا ورا الزجاج). طريقين: البوابة الشمالية / السور الجنوبي (فتحة التموين، زنازين ورا المطبخ) ووالتر. دانيال ينضرب.`
- new: same

**Docs/Story/19_Haven_From_Scratch.md:52**
- now: `### 0ب "اليوم 731" — ميا (P_MIA)`
- new: add "(مشهد، مو لعب)"; the lines on what she learns go

**Docs/Story/Opening_Cinematic.md:306**
- now: `- In co-op, both must hold it.`
- new: DELETE

**Docs/Story/Opening_Cinematic.md:357**
- now: 13. Remove NAR_INTRO and its voices; `check_story.py`; new game as Eric, as Mia, and in co-op; packaged build.
- new: "new game as Eric; packaged build"

**Docs/Story/Opening_Cinematic.md:384**
- now: - The same opening is also in Mia's prologue | Content/Story/Quests.txt lines 309-316 (quest P_MIA, 'prologue 1') | `?!pro_eric dream NAR_INTRO`, then `bark NAR_MIA_P`, `startat -100367 -246350 1547 180`, `fade 7 3`, stats, GasMask, filter, `dream SC_MIA_P1`, `cinematic LS_P_MIA_Boiler SC_MIA_P2 0.5`. The conditions ?!pro_mia /  [...]
- new: the opening is no longer in Mia's prologue

**Docs/Story/Opening_Cinematic.md:391**
- now: `- How a new game reaches the opening | SurvivalGameMode.cpp SpawnSurvivorFor (129); SurvivalStory.cpp GetPrologueStart (2064), OnSurvivorJoined (2076); SurvivalPlayerController.cpp HideCharacterSelect (~5788); UI/SurvivalLoadingScreen.cpp BeginArrival / Tick | Character select -> survivor spawned at the prologue's startat -> Sta [...]`
- new: "New Game -> Eric spawned at the prologue's startat -> StartQuest(P_ERIC)"

**Docs/Story/19_Haven_From_Scratch.md:57**
- now: `> **لعب اثنين:** كل واحد يلعب مقدمته بنفس الوقت مثل هسه. ميا تخلص أول وتستنى بالساحة ويّا والتر، وتگدر تبدي تجمع خشب (حر).`
- new: DELETE

`Docs/Story/Prologue_Build_Plans.md` and `Prologue_Survival_Chain.md:167` are build notes of finished work: one line on top is enough ("co-op, client and split-screen checks no longer apply since 2026-12-23"). Do not rewrite their "Multiplayer save" sections.
`Docs/Story/16_Game_Script.xlsx` is generated (Tools/Story/build_script_table.py): it follows the script.

---

# 6. [PLAN] .claude/skills

**.claude/skills/ue-multiplayer-coop/SKILL.md:3**
- now: `description: Build, fix or review online co-op and split-screen networking in Second Breath (Unreal Engine 5 C++) — replication, RPCs, OnRep, authority/roles, Steam sessions (host/find/join), travel, lag compensation, client prediction, net update frequency, and testing with two players or simulated lag. Use whenever a feature must work for both players, when something "works on the host but not the client", or for s [...]`
- new: retire the skill. Its description offers it "whenever a feature must work for both players", so it would keep pulling co-op work back in. Delete the folder, or cut it to a short note under a new name: internals stay server-style, test Standalone, no sessions, no split screen

**.claude/skills/steam-release/SKILL.md:3**
- now: `description: Get Second Breath onto Steam — Shipping package settings, packaging and testing the build, Steamworks partner set-up, App ID and the Steam online subsystem, store page (capsules, screenshots, trailer, tags, keywords, description, languages, system requirements, AI disclosure), release checklist, pricing and regional prices, Coming Soon / wishlists, Playtest, demo and Next Fest, beta branches, Steam keys, [...]`
- new: drop "and the Steam online subsystem"

**.claude/skills/steam-release/SKILL.md:13**
- now: `- Packaging: Build Configuration **Shipping**, **Full Rebuild** and **For Distribution** for the release build (Development builds for testing), Use Pak/IoStore, compressed. **List of maps to include** = only the maps the game uses (Map_MainMenu + Map_World already; every new map incl. lobby/transition must be added); cultures to package = en + ar.`
- new: drop "incl. lobby/transition"

**.claude/skills/steam-release/SKILL.md:17**
- now: - **Test the packaged build for at least 30 min** — it behaves differently from PIE (missing cooked assets, timing, crashes). Use exetest.ps1, read the packaged `Saved/Logs/Game.log`, check saves, settings, fullscreen/window, gamepad, Arabic text, both languages, co-op over Steam on two PCs.
- new: drop "co-op over Steam on two PCs"

**.claude/skills/steam-release/SKILL.md:26**
- now: `- **Search keywords** players would type (survival, zombie, co-op, open world, story, Arabic, post-apocalyptic…) — never other games' names.`
- new: replace "co-op" with "single-player"

**.claude/skills/steam-release/SKILL.md:52**
- now: `- Rich presence, invites (co-op join via friends list) through the Steam OSS sessions (ue-multiplayer-coop skill).`
- new: "Rich presence is optional; no invites, no sessions."

**.claude/skills/steam-release/SKILL.md:58**
- now: `- [ ] Shipping build tested 30+ min on a clean PC, both languages, co-op over Steam.`
- new: drop "co-op over Steam"

**.claude/skills/ue-ui-menus/SKILL.md:3**
- now: `description: Design, build or fix UI in Second Breath (Unreal Engine 5, UMG/C++) — main menu, pause, settings (graphics/scalability, resolution, audio, controls/key binds, language), HUD, inventory/crafting/map/missions/shop screens, character select and character/attribute panels, dialogue and subtitles, loading screens, menus driven by gamepad and keyboard focus, widget animations and sounds, save/load slots, acces [...]`
- new: drop "character select and"

**.claude/skills/ue-ui-menus/SKILL.md:16**
- now: `- **Layout:** anchors + alignment 0.5 for centred items, Size Box / Scale Box / DPI scaling so 16:9, 21:9, 32:9 and split screen all work (memory: 32:9 + split screen 16:9 boxes); safe zones for TV.`
- new: drop split screen, keep the wide-screen ratios

**.claude/skills/ue-ui-menus/SKILL.md:19**
- now: `- **Main menu:** Continue (if a save exists), New Game (confirm if it overwrites), Co-op (host/join → sessions), Settings, Credits, Quit (confirm). Background = the menu scene (Eric + Mia by the fire). Music + subtle camera motion.`
- new: drop "Co-op (host/join → sessions)"

**.claude/skills/ue-ui-menus/SKILL.md:20**
- now: `- **Pause:** Resume, Settings, Save (host), Load, Main Menu (confirm, warn about unsaved progress), Quit. Solo pause really pauses; co-op pause does not stop the world.`
- new: drop "(host)" and "co-op pause does not stop the world"; pause always pauses

**.claude/skills/ue-ui-menus/SKILL.md:22**
- now: `- **Save/Load:** SaveGame objects in slots (the game: one host slot + backups — memory survival-save-system); show time played, chapter, date, a thumbnail.`
- new: "one slot + backups"

**.claude/skills/ue-ui-menus/SKILL.md:40**
- now: - **See it before calling it done:** ui-visual-check-harness (dev start words: pick, items, inventory, settings settingstab=N, shot) → read `Saved/DevShots/Screen.png`; check 16:9, ultrawide, split screen, Arabic and English, keyboard and pad; delete SurvivalDevStart.txt afterwards.
- new: drop split screen (and the dev word "pick", if it goes)

**.claude/skills/ue-ui-menus/SKILL.md:41**
- now: `- Checklist: [ ] focus + pad nav [ ] back/esc everywhere [ ] both languages fit [ ] text readable over bright scenes [ ] settings saved and re-applied on restart [ ] no input leak [ ] works for player 2 in split screen.`
- new: drop the last box

**.claude/skills/ue-combat-ai/SKILL.md:30**
- now: `3. Check in co-op (ue-multiplayer-coop skill): AI runs on the server, clients see replicated movement + montages.`
- new: drop step 3; :15 stays (the damage path is unchanged)

**.claude/skills/game-video/SKILL.md:32**
- now: `- **Pillar** (pick one): ① Story & love (Eric+Mia, voiced Arabic) ② The world comes back (tower ON, Haven grows, map colours in) ③ Survival action (hordes, night wave, guards, car, metro) ④ Co-op / split screen ⑤ Behind the scenes (one dev + AI, how it was built).`
- new: pillar 4: "④ Never alone (Mia the companion)"

**.claude/skills/game-video/templates/brief-script-storyboard.md:11**
- now: `| Pillar | ① Story & love · ② World comes back · ③ Survival action · ④ Co-op · ⑤ Behind the scenes |`
- new: same

**.claude/skills/game-video/templates/content-calendar.md:4**
- now: `Mix: ~80% planned (pillars) / ~20% trends. Rotate pillars ① Story ② World comes back ③ Action ④ Co-op ⑤ Behind the scenes.`
- new: same

"Online" in game-video/references/course-notes.md is about online courses: no change.

---

# 7. Outside the repository [STORE/PLAN]
Not opened for this list. The project notes name published pages that probably promise two players: the pitch deck (English and Arabic, 16 slides each), the phone copy of the documents, the project timeline page. Read and update them after the documents above are done. The assistant's memory notes on split screen, character select and co-op also need one line each.

# 8. Order of work
1. Settle how Mia's three stretches are told (owner question 1): it decides section 2b.
2. With the code change: section 1a with the screens (a key deleted without its use shows its raw name on screen), then 1b, 2a, 2c, 2d. Sections 1b, 2c and 2d do not depend on question 1.
3. Run `Tools/Story/check_story.py` (no "!!" lines) after Quests.txt; export the dialogue only if section 3a is done.
4. Before the next build, search the shown texts for leftovers: `Host|Join|Split|Swap|player` in SurvivalStrings.inl, and `{Swap}`, `playas`, `أنتِ`, `عودي`, `خذي`, `ابقي`, `انتظري` in Quests.txt.
5. Section 4 before the Steam page is sent. Sections 5 and 6 when convenient, but retire the co-op skill early.
