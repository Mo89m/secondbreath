# Mia: from played survivor to companion NPC

> **Old (note of 26 December 2026):** a work plan of 23 December, kept for its history; stages 0-3 are done, and Mia's own quests (P_MIA, C08_MIA, C12_MIA) are out of `Quests.txt`. What replaced its story is `Docs/Story/01_Canon.md`: Lily was never sold (she took Hawke's flash drive and fled); Eric and Mia first meet in the forest at the end of stage one, not at the fire pit in chapter 1; the first gun is Walter's pistol (JM1); the film is `OPEN_2`, not `OPEN_1`.

Read from the working tree on 2026-12-23. Nothing was run or built. Other work was in progress in `Source` and in the script files, so line numbers can shift by a few; search the quoted name.
Paths are relative to the project. `Q` = `Content/Story/Quests.txt`.

## 0. Decisions in short

1. Mia stays what she already is when one person plays: `BP_Survivor_Mia` (an `ASurvivalCharacter`, roster index 1) driven by `ASurvivalCompanionController`. **Do not rebuild her as `ASurvivalStoryNPC`.** Her MetaHuman face and lip sync, the cinematics ("Mia" binding), scene cameras, vehicles' passenger seat, crawl/vent/panel puzzles, clothes and save all work through this class.
2. Remove every way to control her: select, swap key Q / LB, second player, `playas`, prologue 1, `survivor 1` quests.
3. She does not exist before `JM1`. She is first seen at the dead fire pit on the D4 square (`partnerat`, Q:380).
4. `P_MIA` is cut from play. Its best scene (Sean's death) becomes a memory she tells in chapter 4. No new voice is needed for it.
5. Only two chapters have Mia-only play: 8 and 12. Those two are rewritten to Eric's side. All other chapters already play as Eric with her beside him.
6. She needs new work in four places: she can die for good today, she shares story items, she has no life in Haven, and she cannot be spoken to.

## 1. How the AI companion works today

| Question | Answer | Where |
|---|---|---|
| Who controls the other hero? | `ASurvivalCompanionController`, an AI controller on the other hero's normal Blueprint | `Player/SurvivalCompanion.cpp`, spawned at `Core/SurvivalGameMode.cpp:637` |
| When is she spawned? | A 1 s timer (`GameMode.cpp:443` -> `UpdateCompanion` :569). Needs: flag `together`, no flag `apart`, exactly one player, the player alive, on the ground, not in a car or a cinematic | `GameMode.cpp:572`, :615-622 |
| What sets `together`? | Only the step `partnerat`: first at JM1 (Q:380). Never cleared | `Story/SurvivalStory.cpp:1414-1420` |
| What sets `apart`? | End of C07 (Q:681) and C12 (Q:1017); cleared at Q:730 and Q:1065. While set she is saved and **destroyed**, not sent home | `GameMode.cpp:592-608` |
| Which hero is the companion? | "The one the player is not": `LeadIndex == 0 ? 1 : 0` | `GameMode.cpp:624` |
| Can the player switch? | Yes: Q / joystick LB, any time out of scenes, windows and cars | `UI/SurvivalKeys.cpp:35`, `SurvivalPlayerController.cpp:308-322`, :6029, `GameMode.cpp:674-698` |
| Second player | Split screen takes her over | `GameMode.cpp:700-715`, `UI/SurvivalViewportClient.cpp:119-135` |
| Orders to the partner | **None exist.** No stay / follow / attack command anywhere | - |
| Can you talk to her? | No. E does nothing on her; she only says barks | - |

What she does: follows (walks beyond 5.5 m, runs beyond 14 m, appears beside Eric beyond 45 m or after 12 s far away), rides as passenger in cars (not on bikes), shoots or punches grey ones within 14 m of either of them, shoots back at guards, treats Eric below 55 % health, picks up loose loot and puts it in Eric's bag, points at the prop a `use` step waits for after 20 s near it. Her health, food, water, air and filter are kept above a floor (`KeepAlive`).

### Faults found that matter once she is a permanent NPC

1. **She can die for good.** `KeepAlive` heals only on tick, below 30. One burst or a fall can take her to 0. Then `HandleDied` drops her whole bag, `ScheduleRespawn` returns because she has no player controller (`GameMode.cpp:173-181`), and `UpdateCompanion` sees a valid partner and does nothing. She lies dead until the game is loaded again. Then the vent (chapter 9), the lab panel (13) and the gate (1) cannot be done.
2. **Story items count her bag.** `give`, `tokens`, `bottle`, `stats` go to every survivor; `have` accepts whoever carries it; `take` may empty her bag instead of Eric's (`SurvivalStory.cpp:687-707`, :1247-1306, :1646). Without the swap key the player can never reach that bag.
3. **Her guns come only from those `give` steps** (Q:513, 539, 565...). She starts with an empty bag: `UpdateCompanion` never calls `GiveStarterKit`. If `give` becomes Eric-only without a replacement, she is unarmed.
4. **The waiting spot is not saved.** `bCompanionSpot` / `bWaitingAtSpot` live in memory only. Save between Q:380 and Q:381, load, and she stands beside Eric before they have met.
5. **She vanishes in view** when `apart` is set (up to 1 s after the chapter 7 quarrel).
6. In the ring fight (ERIC2, "bare hands only") the soldiers count as a fight for her: `FindThreat` returns them, so she may shoot them.
7. Ending B says she is at the northern clinic (SC_FN_B2), but `together` is still set, so she stands beside Eric afterwards.

## 2. Every place, by job

The raw line list is in Appendix A (code) and B (quests). This table says what to do with each group.

| Job | Where | Do |
|---|---|---|
| Roster | `Core/SurvivalRoster.cpp:10` | Keep both rows, same order. Add `constexpr Played = 0, Companion = 1`. Used by save, faces, names, cinematics |
| Choosing her | `UI/SurvivalScreens.cpp:1620-2000`, `UI/SurvivalSelectStage.cpp:249-270`, `PlayerController.cpp:157-160`, :327-334, :5811 | Remove with the select screen (other brief). New Game spawns index 0 |
| Resume as her | `GameMode.cpp:550-564`, `SurvivalSaveGame.h:364` (`PlayerSurvivors`) | Always 0. Leave the map in the file, stop reading it |
| Swap | `PlayerController.cpp:308-322`, :2305-2310 (`swapat=`), :6020-6029, `.h:340-343`, `Keys.cpp:35`, `Strings.inl:335`, `GameMode.cpp:674-698`, `.h:64-65` | Delete. Q and LB become free |
| Handing over | `GameMode.cpp:700-715`, `.h:66-67`, `ViewportClient.cpp:119-135` | Delete |
| `playas` | `SurvivalStoryData.cpp:164`, :498, `.h:37`, `SurvivalStory.cpp:1319-1325`, `GameMode.cpp:717-792`, `check_story.py:101`, :271 | Delete after the quests no longer use it |
| Prologue scopes | `SurvivalStory.cpp:88`, :150-170, :494-517, :2123-2165, :2655-2680 | Eric's prologue needs `FindPrologue(0)`, `GetPrologueStart`, `OnSurvivorJoined`: keep. The two-prologue wait (:492-517) never fires with one prologue: may stay or go. `ScopeFor` returns "everyone" with one player: may stay |
| `survivor N` quests | `SurvivalStoryData.cpp:248`, `SurvivalStory.cpp:568`, :2150-2160 | Unused after chapters 8 and 12 are rewritten. Remove the word |
| Spawn and life | `GameMode.cpp:567-672` | Keep, extend (section 4). `Index` becomes always 1 |
| Save | `SaveSubsystem.cpp:1046-1187` (one record per survivor), :1196-1203 | Keep record 1 for her. Add her state (section 4.6) |
| Dress | `SurvivalCharacter.cpp:6339-6360`, `SurvivalOutfitComponent`, `BP_Survivor_Mia` StartingWear; gear :7297, :7334 | Keep. The wardrobe acts on the player's pawn, so it is only Eric's: check the market does not offer women's clothes that nobody can wear |
| Hide bag for her | `HandCraft.cpp:117-122`, :2878-2888, `SK_HideBag_Mia`, flag `hide_bag_1` | `MaySewBag` becomes "is Eric and has none". The Mia mesh is unused: delete it, or set `hide_bag_1` in JM2 so she wears one |
| Gun stance | `SurvivalAnimInstance.cpp:79` | Keep |
| Barks | `Companion.cpp:228`, :289, :385; `StoryProp.cpp:212`, :387-393, :570, :594, :634 | Keep her line; the Eric line at :228, :289, :385 is never said again (`BK_ERIC_039/040/041`) |
| Two-hero props | `StoryProp.cpp:552-660`, :700-710; places in 3.3 | Keep the companion branch. Remove "the other player crawls" (:563-574, :695-699) and "she holds, the player crawls" (:599-603) |
| Prompts | `Strings.inl:977` and :978 (addressed to a woman player), :982 "Crawl through the air vent (only Mia fits)" | Delete 977/978. 982 becomes "Mia: through the air vent" (`Prop_hosp_vent`), since Eric now asks her |
| Bio, trait | `Strings.inl:169-172`; bag header `InventoryUI.cpp:471-476` | `MiaName` is needed (speaker lookup `PlayerController.cpp:6156`). Trait/Desc/Bio only served select: delete |
| Chapter cards | `ChapterCard.cpp:24` (P_MIA), :33 (C08_MIA), :89 | Delete the rows and the 101 key |
| Achievement | `Achievements.cpp:18` `MIA_TUNNEL` on `done_P_MIA` | Cannot be earned any more. Point it at `done_MIA1` ("The Fever") or delete; same row in `Docs/Steam_Page.md:280` |
| Music | `MusicSubsystem.cpp:55` `SC_MIA_P5` | Delete the row; the track T9 can move to `SC_C01_A` |
| Main menu | `Map_MainMenu`, `make_menu_scene.py:195-204`, `AS_Menu_Hug_Mia`, loading pictures `LoadingScreen.cpp:49` | **Keep.** Eric and Mia by the fire is the game's picture, not a selection |
| Dev words | `PlayerController.cpp:2184-2290` (`together`, `partnergun`, `droploot`), :3677 (`survivor=`), :4759-4762 | Keep the companion words. `survivor=` goes. `P_MIA` in :4762 goes |
| Save test scripts | `Tools/QA/DevRun/save1.sh:5-6`, `Tools/QA/make_regression_59.py:30` | Drop `survivor=`, drop SOLO-02 "New game Mia" |

## 3. The story, step by step

### 3.1 When and where they meet (story docs)

- `18_Eric_and_Mia.md` section 6: strangers. First meeting = chapter 1, on the dead D4 square: she stitches his wound.
- `19_Haven_From_Scratch.md` section 3-4: she got there **two days before him**, on foot from the dead D2 plant down the river road. Walter and Hailey were there. She lives with them by the plant gate.
- `P_ERIC` already prepares it: Walter says "There's a nurse by the fire pit, walked out of the dead city two days ago" (ERIC_P_160).
- This also fits the new stage one: Eric builds alone, decides to look for survivors (Q:263), sees the light, walks there. Mia is the first person he finds besides Walter.

So: **absent through all of P_ERIC; present from JM1 on.** The current flag order already does this.

### 3.2 P_MIA (Q:306-368): cut

Delete the quest and, in P_ERIC, replace Q:293-304 by one line: `start JM1`. **This must not be missed:** today `start JM1` needs flag `pro_mia` (Q:304), so cutting P_MIA alone stops the story after the prologue. Also Q:89: drop the `?!pro_mia` condition (the film plays once anyway).

What the player learned there, and where it goes:

| Fact in P_MIA | Known elsewhere? | New home |
|---|---|---|
| Sean dies in her arms, gives his notebook: "Horizon knows" (SC_MIA_P1) | **No.** Chapter 4 says "Sean's notebook" (Q:602) as if known | `dream SC_MIA_P1` right after `conv SC_C04_S` (Q:595). The lines before are Eric "On Ash Day..." / "What?" / "...nothing". The memory then answers it, and ends on "Why did you seal it?". Voiced, no new line. The dream finds the first speaker present, which is Mia |
| The gate was sealed with people inside, "Stay inside" | Yes: roof, chapter 2 (C01_N_090), and Eric's side FB_C12 | also in the dream above |
| 731 days in the D2 plant | SC_MIA_P5 only; BK_MIA_030; Q:1601 names the place | One spoken line in chapter 2's roof scene: "Two years behind a plant's door. Seven hundred and thirty-one days." (new, 1 line x 2 languages) |
| She writes every night to whoever sealed the gate | Yes, chapter 7 (C07_A_080) and 12 (C12_R) | Better as a surprise there. Optional: the loose page. In chapter 7, after the quarrel, play MIA_P_060 + MIA_P_062 ("If you're somewhere out there... wait for me. I have things to say to you.") as a found page. Both are voiced |
| Four tubes of Sean's blood | Yes, chapter 5 (MIA_2_020) | nothing |
| Sarah, "Auntie Sunny" | FB_MIA_1 in chapter 2 | nothing; stays as **her** memory |
| Walter's chalk "People in Haven" | The writing is still on the D4 plant's wall | nothing |
| She stitches Hailey's hand, "Sun." | JM1 starts with the hand (Q:378-381) | nothing |

What P_MIA **taught**: the filter bar and crouching. `hint Stance` stands only in P_MIA (Q:338). Move it to JM1 before the plant (Q:406) or to P_ERIC's forest edge (Q:268). Add one hint line on the filter bar at Q:401-402.

Files that fall out of use: `LS_P_MIA_Boiler`, `LS_P_MIA_Sun`; `make_p_mia_boiler.py`, section 2 of `make_openings.py`, `make_boiler_anims.py`, `make_sun_anims.py`; conversations NAR_MIA_P, SC_MIA_P2, P3A-D, P4, P5 with their voice and face clips. First take everything else out and run `check_story.py`; delete these last. **The D2 plant's control room stays**: SQ_RG_D2 uses it (Q:1601), and its spare filter is that job's loot.

The opening film: OPEN_1 has no separate Mia version. The only Mia part was a plan ("here our story begins" at the head of LS_P_MIA_Boiler, `Opening_Cinematic.md:271`) and the live forest part is Eric only. Nothing to redo.

### 3.3 Every chapter

"As is" means: works with Eric played and Mia beside him, no change.

| Quest | Mia in it | Change |
|---|---|---|
| P_ERIC | Named by Walter only | Q:89, Q:293-304 as in 3.2 |
| JM1 | Waits at the fire pit; meeting film LS_C01_Meeting; `d4gate`: Eric lifts, she crawls and pulls the bolt | As is. Needs the saved waiting spot (fault 4) |
| JM2 | Infirmary, dance, roof, FB_MIA_1 | Add the "731 days" line. After the infirmary site: her home is set (4.3) |
| ERIC1, HUNT1 | Beside him; says "I'm coming" | As is |
| MIA1 | Walter asks **her**; Nora talks to **her** (Eric is not in either scene). The player presses E as Eric | Playable as is: Eric stands by and listens. Scenes film her because she is found by name. Reword the marker texts to Eric's side: Q:573 "Walter needs you" -> "Walter needs Mia: go with her". Add the dream after Q:595 |
| MIA2 | Handbook, tape 7 | As is |
| ERIC2 | Mason tells her in the wounded tent (SC_C06_M, no Eric in it) | Put `partnerat -248800 -72580 <yaw> hold` (4.2) at the camp, Q:662. Plain `partnerat` is not enough: Eric's way to Ray passes 6 m from the tent and would release her. She is then out of the bare-hands fight, and Eric finds her in the tent and hears it from the door. Stronger than now |
| C07 | The quarrel. Then `apart` | Set `apart` inside a black (4.4) |
| **C08_ERIC / C08_MIA / C08_R** | **Mia played alone** | **Rewrite, 3.4** |
| C09 | Waits outside the gate; vent `hosp_vent` (OnlyIndex=1); hurt, carried out | Move `clearflag apart` here (3.4). Vent as is: Eric presses E, she goes. Check that she comes back down to him |
| MIA3 | She speaks on the radio; Eric listens | `partnerat` on the infirmary roof so she is already at the set |
| C10, C10_E, C10_R | Beside him | As is |
| C11 | Beside him; text says he takes towers, she the antidote, but the player does all | As is |
| C11_S | Text: "Eric goes alone, Mia is on the hill". In fact she follows him onto the bridge | `partnerat <east hill>` before Q:914 with the new `hold` (4.2). Her lines there are by radio |
| C11_W, _K, _V, _J | Beside him; she delivers the baby | As is. `have Bandages` must count Eric's bag only (4.1) |
| C12 | Roof kiss (LS_C12_RoofUp, LS_C12_RoofKiss) | As is |
| **C12_ERIC / C12_MIA / C12_M** | **Mia played alone** | **Rewrite, 3.5** |
| C13 | `labpanel` (OnlyIndex=1, 10 s): she cracks it, Eric covers. Reads the lever | As is |
| C14 | The choice is Eric's | As is |
| C15 | Roof, school, A+ films all have "Mia" bindings | As is. Ending B: set `apart` after LS_FN_B2 so she is at the northern clinic as Walter says |
| SQ_LET | She reads the letters aloud at the post office | As is in A / A+. In ending B she is away: `?ending_b clearflag apart` with a line, or give the hub to Eric as text only |
| Other side quests | None needs her as player | As is |

**Choices:** four conversations have choices: SC_ERIC_P5C, SC_ERIC1_B, SC_HUNT1_A, SC_FN2_A. Every option is spoken by Eric. **No choice is made as Mia.** Nothing to do.

**Two-hero props in the world:** only three. `d4gate` (`places_plants.txt:1549`, LifterIndex=0), `hosp_vent` (`places_ch9.txt:44`), `labpanel` (`places_ch13.txt:18`). All three already have a companion branch. They stay as they are baked.

**Cinematics:** "Mia" is a binding in LS_C01_Meeting, LS_C12_RoofUp/RoofKiss, LS_C15_Roof, LS_C15_School, LS_FN_AP1/AP2, LS_FN_B2, LS_P_MIA_Sun, LS_P_MIA_Boiler. The player code binds whoever has roster index 1 (`SurvivalCinematic.cpp:89-104`) and that is the companion. Only the two P_MIA ones go. There is no film cut in an Eric and a Mia version.

### 3.4 Chapter 8, new

Today: Eric at the farm -> `playas 1` -> Mia in the hospital ward -> radio night -> "press Q to go back".

New, Eric only:

```
quest C08_ERIC  after C07
  bark NAR_C08
  (new notice) Walter: she left before dawn, for the hospital. Alone.
  goto farm ... talk lama SC_HUNT2_A          (as now, Q:697-699)
  radio SC_C08_B                              (new use, see below)
quest C08_R  after C08_ERIC
  goto -88600 -69500 600 "The infirmary roof: her radio"
  evening
  conv SC_C08_R
  dream FB_C08
```

- Delete `survivor 0` (Q:693), Q:694, 700-701, all of C08_MIA (703-722), Q:726, 733-736.
- `after C08_MIA` (Q:725) becomes `after C08_ERIC`. **Otherwise the story stops here.**
- **Move `clearflag apart` from Q:730 to C09, directly before `partnerat` (Q:751).** Left where it is, she appears beside Eric within a second, while the story says she is in the hospital.
- What her walk showed: Sarah (told again at the gate, JM4_030), Megan's key, the case behind the gate (MIA_2_025), a gate too heavy for one. Put MIA_5_070 ("But the gate is heavy. It needs someone to lift it.") into SC_C08_R between C08_R_110 ("I found the key to the gate") and C08_R_120 ("...come."). Voiced already.
- Recommended: SC_C08_B ("If Eric were here, he'd... no... I need him") as an open radio he overhears on the way back. Voiced already, gives him the reason to speak that night. If it feels too much, leave it out: nothing depends on it.
- SC_MIA5_A and the rest of SC_MIA5_B are retired. The ward itself is still played in C09 (Q:763-766).
- `GateKey` lies on the coat stand in the ward (`places_ch8.txt:44`). In C09 the player would find the key she already has: remove that pickup at the next world bake.

### 3.5 Chapter 12, new

Today: Eric at the north gate -> `playas 1` -> Mia through the hatch, frees Walter -> back to Eric in the square.

New: Eric plays the north gate. Mia's half is heard on the radio, which is already written and voiced: SC_C12_S ("Behind the kitchen... I found the cells!") at Q:1032.

- Delete `survivor 0` (1022), 1023, 1038-1039, all of C12_MIA (1041-1060), 1064, 1091-1094.
- `after C12_MIA` (Q:1063) becomes `after C12_ERIC`. **Otherwise the story stops here.**
- At the start of C12_M, do what her half did: `setflag shot_tguard1`, `setflag shot_tguard2`, `setprop celldoor off`, `clearflag gone_abunoah`; then the existing `movenpc abunoah` (1066).
- Replace the bare `clearflag apart` (1065) by `clearflag apart` + `partnerat -164450 -265300 90`, so she stands by Walter when Eric arrives, for SC_JM9_B ("I brought you some bread").
- The hatch, kitchen store and cells stay in the world as a place to search. If the owner wants them played, the cheap way is a stretch of C12_M where Eric goes in and meets her at the cell; it needs one new scene.

## 4. What she becomes: the companion NPC

### 4.1 Items and arms (`SurvivalStory.cpp`)

- `give`, `tokens`, `bottle`, `stats`, `have`, `take`: only `IsPlayedByPlayer()`.
- `wear`, `filter`: both, as now (her mask).
- Guns, ammunition and medicine in `give`: also to her, as now (that is how she is armed).
- `KeepAlive`: never fewer than one spare magazine for the gun she holds.
- She starts at JM1 without a gun, fists only, as today. First gun with ERIC1.

### 4.2 Her states

Replace "exists beside you / destroyed" by one state in the game mode, driven by story flags:

| State | When | What she does |
|---|---|---|
| Absent | before JM1; flag `apart` | not in the world |
| Waiting | `partnerat x y yaw` | stands there until Eric is within 10 m, then With Eric |
| Holding | `partnerat x y yaw hold` (new) | stands there until the next `partnerat`, or `partnerfree` (new). ERIC2: free her after SC_C06_M; C11_S: after SC_HUNT4_A |
| With Eric | flag `together`, outside Haven | all of today's behaviour |
| At home | With Eric, and Eric is inside Haven, no story step or scene needs her | daily life, 4.3 |

### 4.3 At home in Haven

Starts when `infirmary` is built (JM2, Q:436). Eric within about 120 m of (-92000,-72500):

- **Day:** at the infirmary (-88600,-69500), hands busy (`AS_UseBandage`), or standing by the stove. The door spot is (-89600,-70230).
- **Evening:** sits by the square's fire (-91600,-72800): `sitlog2` / `sitground2` clips from `StoryPoses` (`SurvivalStoryNPC.cpp:34-53`).
- **Night:** in a bed that is not Eric's, `AS_Sleep`. After `gh_rooms` her room is in the Group House, floor 2 (`make_hq.ps1:170`). No free bed: stays by the fire.
- **Building or carrying near her:** she may keep to today's follow. No help with building in the first version.
- Eric leaves Haven: she gets up and joins him. The existing catch-up (45 m / 12 s) covers it, but it must place her out of view.
- Grey ones in Haven, or Eric hurt: straight back to fighting and tending.

Clips play through `ASurvivalCharacter::PlayStoryAction` (`SurvivalCharacter.h:698`). Each pose needs a look in play on her body: sit height, feet, fingers.

### 4.4 Coming and going

`apart` and the catch-up never remove or place her in view. Either under a black, or when she is off camera. In C07 and C08: `fade 7 3 keep`, then `setflag apart`.

### 4.5 Talking and simple requests

- E on Mia (she becomes a focus target like an NPC): "Talk". One short line by situation, or a waiting `talk mia <conversation>` step.
- **Free material:** of 40 BK_MIA lines only five are used by the code (031, 032, 039, 040, 041), and of 21 BK_EM lines none is. All are voiced. The BK_EM ones are small talks between the two, ready to play as conversations at the fire or on the road: 010-020 tuna; 030-050 "I'm cold"; 060-070 another tower; 080-100 the hand; 110-140 the peaches; 150-160 scary place; 170-180 the watch; 190-210 rain. Gate them by chapter: 030-050 and 190-210 only after chapter 9; none during `apart`.
- Usable alone: BK_MIA_009, 012, 019, 020, 023, 024, 026, 027, 029, 034, 035, 036, 038. Not usable: her own hunger, bag and reload lines (003-005, 013-018, 021).
- "Wait here / come with me" with a second key: useful at bases and in sneaking parts, small to build on `WaitAt`. Second step, not needed for the change.

### 4.6 Safety and save

- **She never dies.** In `USurvivalStatsComponent::ApplyDamageFrom` (:151): for a pawn with the companion controller, health stops at 1. At 1 she kneels for 8 s, grey ones leave her, then she is up at 30. No fail state, no reviving duty.
- `UpdateCompanion`: a dead or missing partner while `together` is replaced, not kept. The vent and panel call it before giving up (`StoryProp.cpp:618-621` now only logs and the player is stuck).
- Save her state, waiting spot and yaw next to record 1. On load a waiting Mia is at her spot.
- Raise `USurvivalSaveGame::CurrentVersion` to 5. A save from before may be played as Mia or stand in P_MIA / C08_MIA / C12_MIA; those quests are gone and the story would stand still silently. The project's own rule (2026-12-20) is that a new build starts a new game: do not offer Continue for versions below 5.

## 5. What stays untouched

Replication marks, `HasAuthority`, Server/Client functions; the roster and its order; `ASurvivalCompanionController`'s follow, fight, heal, ride, fetch, point-the-way; the three two-hero props; all conversations not named above; all "Mia" sequences except the two of P_MIA; `BP_Survivor_Mia`, her clothes, gun straps, faces; the main menu scene; redirects in `Config/DefaultEngine.ini:344-346`.

## 6. Order of work and checks

1. `Quests.txt`: P_ERIC end, P_MIA out, chapters 8 and 12, `clearflag apart` moved, `partnerat` in ERIC2 / MIA3 / C11_S, dream in MIA1. Script files `Tools/Story/script/2_mia.txt`, `3_story_a.txt`, `3_story_b.txt`; run both exporters; `check_story.py` must show no `!!`.
2. Code: game mode always index 0 / 1; item steps; never dies; saved spot; save version. Needed in the same build as 1.
3. Code out: swap, hand-over, `playas`, `survivor`, select, chapter cards, achievement, strings.
4. Then E to talk, the BK_EM talks, home life, comings and goings out of view.
5. New voice: about 1-2 lines in each language (731 days; Walter in chapter 8 if spoken).
6. Assets and tools of P_MIA out, after a reference check. World bake: GateKey pickup.
7. Docs: `18_Eric_and_Mia.md` (line 11 "how it is played", 0b, chapters 8 and 12), `00_Story_Bible.md` 5.2, 5.3, 6.1, `19_Haven_From_Scratch.md` 3 (0b and the two-player note), `Demo_Design.md:15`, `Quest_Design.md:56`, `GDD.md:15, 103`, `TDD.md:72, 93`, `Steam_Page.md:83, 280`.

To check in play (none of this was run):

- New game as Eric, end of P_ERIC goes straight into JM1; Mia is at the pit, not beside him; save there, load, still at the pit.
- d4gate, hosp_vent, labpanel with her near, far away and in a fight.
- Shoot at her / throw her off a roof: she gets up.
- C07 to C09: not seen anywhere between; at the gate outside, not inside the hospital.
- C12: Walter and Mia both present for SC_JM9_B; Walter not still flagged gone.
- `have` / `take` with the item only in Eric's bag, in MIA1, C11_J, SQ_YUS.
- Every quest reaches C15 in a story sweep.

## Appendix A. Code lines (all that name Mia, the companion / partner, the roster index or her quests)

Line numbers only, by file; `SurvivalCompanion.cpp/.h` are wholly hers.

- `Core/SurvivalAchievements.cpp`: 18
- `Core/SurvivalGameMode.cpp`: 22, 135, 176, 219, 401, 443, 567, 569, 572, 584, 585, 586, 588, 589, 592, 594, 595, 598, 600, 605, 606, 610, 615, 623, 625, 637, 643, 644, 647, 649, 652, 654, 655, 658, 660, 661, 664, 667, 668, 669, 670, 671, 674, 676, 678, 679, 680, 685, 687, 688, 689, 691, 694, 696, 700, 702, 703, 704, 710, 711, 712, 713, 717, 720, 733, 743, 744, 746, 749, 751, 753, 766, 787
- `Core/SurvivalGameMode.h`: 59, 60, 63, 64, 65, 66, 67, 68, 69, 70, 72, 76, 81, 82, 83, 84, 85
- `Core/SurvivalGameState.cpp`: 50, 55
- `Core/SurvivalRoster.cpp`: 10, 11, 12, 31
- `Core/SurvivalRoster.h`: 26
- `Core/SurvivalSaveGame.h`: 289
- `Core/SurvivalSaveSubsystem.cpp`: 315, 319, 1048
- `Items/SurvivalResourceNode.cpp`: 481
- `Items/SurvivalShops.cpp`: 39, 41
- `Player/SurvivalAnimInstance.cpp`: 79
- `Player/SurvivalCharacter.cpp`: 628, 630, 1706, 4016, 4592, 4607, 4612, 6339, 6359, 6360, 7260, 7267, 7282, 7297, 7331, 7334
- `Player/SurvivalCharacter.h`: 235, 670, 674, 675, 678, 1012, 1140, 1209, 1218, 1311
- `Player/SurvivalFirearmComponent.h`: 50, 54
- `Player/SurvivalPlayerController.cpp`: 90, 308, 314, 317, 321, 2184, 2186, 2188, 2190, 2204, 2205, 2206, 2207, 2210, 2212, 2220, 2223, 2226, 2232, 2281, 2286, 2310, 2589, 2599, 2600, 2606, 2610, 2611, 2612, 4311, 4759, 4762, 6015, 6020, 6029, 6156, 6158, 6173, 6449, 6577, 6585, 6588, 6619, 6898, 6994
- `Player/SurvivalPlayerController.h`: 340, 341, 343
- `Story/SurvivalCinematic.cpp`: 52, 54, 86, 87, 88, 98
- `Story/SurvivalCinematic.h`: 14, 27
- `Story/SurvivalGuardBrain.cpp`: 611, 619, 1003, 1027, 1096, 1201, 1226
- `Story/SurvivalStory.cpp`: 88, 90, 165, 447, 494, 499, 568, 575, 579, 583, 584, 629, 867, 875, 1319, 1320, 1323, 1414, 1415, 1417, 1420, 2123, 2126, 2135, 2145, 2156, 2165, 2668, 2670, 2679
- `Story/SurvivalStory.h`: 87, 89, 131, 186, 269
- `Story/SurvivalStoryData.cpp`: 164, 170, 248, 443, 444, 481, 498, 499
- `Story/SurvivalStoryData.h`: 37, 44, 45, 159
- `Story/SurvivalStoryNPC.cpp`: 540
- `Story/SurvivalStoryNPC.h`: 89, 135
- `Story/SurvivalStoryProp.cpp`: 337, 365, 387, 390, 393, 567, 570, 576, 577, 578, 581, 583, 585, 586, 589, 594, 599, 601, 602, 606, 612, 614, 617, 618, 620, 625, 627, 634, 636, 670, 708, 1034
- `Story/SurvivalStoryProp.h`: 69, 86, 89, 94, 98, 99, 100, 104, 186, 187, 190, 203
- `UI/SurvivalChapterCard.cpp`: 24, 28, 29, 33, 89
- `UI/SurvivalInventoryUI.cpp`: 471, 472, 474
- `UI/SurvivalLoadingScreen.cpp`: 49
- `UI/SurvivalMenuSurvivor.cpp`: 25, 55
- `UI/SurvivalMenuSurvivor.h`: 11, 23, 24, 31
- `UI/SurvivalScreens.cpp`: 251, 1628, 1766, 1830, 1836, 1978
- `UI/SurvivalSelectStage.cpp`: 255, 257, 264
- `UI/SurvivalStrings.inl`: 168, 169, 170, 172, 958, 974, 979, 981, 982
- `UI/SurvivalViewportClient.cpp`: 119, 120, 122, 125, 126, 127, 128, 130
- `UI/SurvivalViewportClient.h`: 13
- `Vehicles/SurvivalVehicle.h`: 72, 83
- `World/SurvivalHandCraft.cpp`: 117, 121, 2884
- `World/SurvivalHandCraft.h`: 132
- `World/SurvivalMusicSubsystem.cpp`: 54, 55, 83
- `World/SurvivalPurifier.cpp`: 118

## Appendix B. Quests.txt lines that name Mia, the partner or a hero switch

- 1: `# The story's quests, read by the game (SurvivalStoryData). Story: Docs/Story/18_Eric_and_Mia.md (Eric and Mia). Ids that carried the old heroes' init`
- 33: `#   (flag "together": Eric and Mia walk together — playing alone, the other one comes along as the AI partner; "apart": not)`
- 60: `#   prologue <roster index>      0 Eric, 1 Mia`
- 63: `# "playas" put you in the other one's (Mia's is two days before Eric's: Walter's "came up out of the ground two days`
- 88: `# when the story moves you on from Mia's prologue; its black holds till Eric lies in the grass (LS_OPEN_Forest, live).`
- 195: `flag panel_made "Lay four stacks of boards close together, then carry vine rope to them (E again and again): tie them into a panel for the house" @-25`
- 222: `flag rain_tank "Saw four stacks of boards, lay them close together, then carry vine rope to them (E again and again): build a tank that catches the ra`
- 231: `flag shelf_made "Two stacks of boards close together and vine rope: build a shelf (E again and again)" @-252000,-25900`
- 293: `# Alone, Mia's prologue not played yet: two days back, in the dead D2 purifier plant.`
- 296: `?!pro_mia_on&!pro_mia playas 1 -100367 -246350 1547 180`
- 297: `?!pro_mia_on&!pro_mia start P_MIA`
- 298: `# Two players, Mia's still going: Eric waits in Haven.`
- 299: `?pro_mia_on&!pro_mia notice "Mia is still on her way — you meet in Haven"`
- 300: `# Alone, Mia's was played first: back to her on the square, the moment Eric walks in.`
- 302: `?pro_mia&pro_moved playas 1 -101100 -68500 700 0`
- 306: `quest P_MIA "Mia — Day 731"`
- 322: `bark NAR_MIA_P`
- 328: `dream SC_MIA_P1`
- 329: `# Day 731 in the dead D2 plant's control room as a cinematic (LS_P_MIA_Boiler, Tools/Cinematics/make_p_mia_boiler.py; editable in Sequencer).`
- 330: `cinematic LS_P_MIA_Boiler SC_MIA_P2 0.5`
- 332: `# (7.2 C) the spare filter waits by the plant's roller door (Tools/Plant/make_plants.py, Mia's den).`
- 337: `bark SC_MIA_P3A`
- 342: `bark SC_MIA_P3B`
- 343: `bark SC_MIA_P3C`
- 345: `bark SC_MIA_P3D`
- 348: `conv SC_MIA_P4`
- 350: `# Onto the sunny square as a cinematic (LS_P_MIA_Sun, Tools/Cinematics/make_openings.py): it has its own Hailey and Walter,`
- 354: `cinematic LS_P_MIA_Sun SC_MIA_P5 0.5`
- 359: `?!pro_eric_on&!pro_eric playas 0 -248000 -26000 2260 180`
- 366: `?pro_eric&pro_moved playas 0 -100600 -69600 760 0`
- 371: `# Part 1 — Breath (chapters 1-4) and the start of part 2. Eric and Mia play every chapter together.`
- 378: `# (Haven from scratch) Mia is by the square's dead fire pit, stitching Hailey's hand when Eric comes in.`
- 380: `partnerat -91800 -72600 20`
- 411: `use d4gate "A rusted iron gate in front of the control room — Eric lifts it, Mia crawls under and pulls the bolt" @-100097,-68650`
- 431: `# Mia's infirmary: the old clinic stands (its stove and roof are whole), the sick need a room and beds beside it.`
- 433: `talk abunoah SC_JM2_I "Walter: Mia needs an infirmary" @-91600,-72800`
- 469: `dream FB_MIA_1`
- 570: `quest MIA1 "The Fever"`
- 573: `talk abunoah SC_MIA1_0 "Walter needs you — the infirmary has no doctor" @-91600,-72800`
- 581: `talk narges SC_MIA1_A "Nora the herbalist knows her herbs — ask her" @-85460,-79951`
- 605: `conv SC_MIA1_B`
- 616: `notice "Mia: we're not going to the Black Forest every time a child is sick. We grow the herbs here"`
- 621: `quest MIA2 "Patient Zero's Notebook"`
- 622: `after MIA1`
- 624: `notice "Mia: Sean's notebook is all codes... Nora knew Horizon's people — maybe she knows what they mean"`
- 625: `talk narges SC_MIA2_0 "Ask Nora about the notebook's codes" @-85460,-79951`
- 635: `bark SC_MIA2_B`
- 639: `conv SC_MIA2_A`
- 651: `# them down (flag shot_ringN). Chapter 7 ends with the couple apart (flag "apart": the AI partner leaves).`
- 654: `after MIA2`
- 671: `goto -248800 -72580 350 "Mia is in the wounded tent" @-248800,-72580`
- 674: `notice "Mia came out of the tent... and didn't say a word"`
- 681: `setflag apart`
- 682: `notice "Mia sleeps at the infirmary alone now"`
- 688: `# moves you to the other ("playas"; flags c08_eric / c08_mia say who went first). The radio night (C08_R) waits for both.`
- 689: `# The new step "playas <roster index> x y z yaw" and conditions "?!flag" (only when the flag is not set).`
- 693: `survivor 0`
- 694: `setflag c08_eric`
- 696: `notice "Mia stayed in Haven. Eric goes to the farm alone — Lily is still there"`
- 700: `?!c08_mia setflag c08_moved`
- 701: `?!c08_mia playas 1 -96510 -273000 1550 90`
- 703: `quest C08_MIA "Two Roads — Mia"`
- 705: `survivor 1`
- 706: `setflag c08_mia`
- 707: `notice "Mia: the hospital. Alone. I have to find a way to the gate from the inside"`
- 712: `conv SC_MIA5_A`
- 720: `conv SC_MIA5_B`
- 721: `?!c08_eric setflag c08_moved`
- 722: `?!c08_eric playas 0 -153600 -73100 900 90`
- 725: `after C08_MIA`
- 730: `clearflag apart`
- 731: `notice "Mia found the key... and Eric is coming"`
- 733: `?c08_moved notice "Press {Swap} to go back to your own survivor"`
- 734: `clearflag c08_eric`
- 735: `clearflag c08_mia`
- 736: `clearflag c08_moved`
- 750: `# The partner waits outside the gate (after chapter 8 it would turn up next to the player inside the hospital).`
- 751: `partnerat -92600 -265300 -90`
- 762: `use hosp_vent "Rubble blocks the stairs — only Mia fits through the air vent to clear it from the other side" @-92600,-267360`
- 767: `notice "Mia is hurt. She can barely walk — get her out into the sun"`
- 776: `# "The Call" (Mia's mission after chapter 9, script 2_jane.txt NAR_MIA3 / SC_MIA3_A): the first serum healed the`
- 777: `# children; that night Mia speaks into the radio on the infirmary roof and Dr. Laura Hadley answers, alive. Eric`
- 780: `quest MIA3 "The Call"`
- 782: `bark NAR_MIA3`
- 783: `notice "Mia: the voice on the radio hasn't come back since the night of the fire... this time I'll speak first"`
- 786: `conv SC_MIA3_A`
- 798: `after MIA3`
- 913: `notice "Hawke asks for a meeting on the north bridge. Eric goes alone — Mia is on the hill with the sniper rifle"`
- 970: `notice "The highland village (A2) is free. On a night of rain, a mother at the clinic is giving birth — Mia runs"`
- 975: `conv SC_MIA6_A`
- 988: `# the Citadel's north gate (prop "northgate", guards cguard1..4, flag c12_assault), Mia through the supply hatch in the`
- 990: `# brings him back); then together in the square (guards cguard5..8 + Vera, flag c12_square). Daniel is hit there`
- 1017: `setflag apart`
- 1018: `notice "Before dawn: Eric to the north gate with the battalion, Mia to the south wall alone"`
- 1022: `survivor 0`
- 1023: `setflag c12_eric`
- 1038: `?!c12_mia setflag c12_moved`
- 1039: `?!c12_mia playas 1 -161300 -239000 1406 -90`
- 1041: `quest C12_MIA "The Fall of the Citadel — The South Wall"`
- 1043: `survivor 1`
- 1044: `setflag c12_mia`
- 1047: `notice "Mia: the supply hatch in the south wall. Walter is in the cells behind the kitchen"`
- 1059: `?!c12_eric setflag c12_moved`
- 1060: `?!c12_eric playas 0 -164600 -265400 1406 90`
- 1063: `after C12_MIA`
- 1065: `clearflag apart`
- 1091: `?c12_moved notice "Press {Swap} to go back to your own survivor"`
- 1092: `clearflag c12_eric`
- 1093: `clearflag c12_mia`
- 1094: `clearflag c12_moved`
- 1111: `use labpanel "A Horizon lock on the blast door — Mia cracks the code while Eric covers her" @-203430,-357300`
- 1114: `use lever9 "Mia reads the screen: C-2 pressure valve... which lever?" @-206500,-358880`
- 1263: `# They run beside the story. Eric and Mia's: SQ_ERIC3 "The Collector" at the D3 river mouth (Jack's shop; Hector and the`
- 1297: `# the harbour post office Mia reads the ones nobody can take (conversation SQ_LET_HUB, the old id), then`
- 1375: `after MIA1`
- 1377: `# Review B-10: the world has 2 wolf's tears and MIA1's tea used one, so 1 until the plant grows wild in A4 (needs the editor bake).`
- 1601: `goto -100357 -246650 600 "The dead D2 plant's control room — where Mia lived; the tower's spare filter is stored there" @-100357,-246650`

## Appendix C. Conversations

Mia speaks 338 lines in 145 conversations.

- **Without Eric in them:** SC_MIA_P1, SC_MIA_P2, SC_MIA_P3A, SC_MIA_P3B, SC_MIA_P3C, SC_MIA_P3D, SC_MIA_P4, SC_MIA_P5, FB_MIA_1, SC_JM1_U, SC_MIA1_0, SC_MIA1_A, SC_MIA1_B, SC_C06_M, SC_MIA5_A, SC_C08_B, SC_MIA5_B, FB_C15, SC_FN_AP, SQ_LET_01, SQ_LET_HUB; and all her BK_MIA_* and her BK_EM_* single lines.
- **With Eric:** SC_MIA3_A, SC_C01_A, SC_JM1_S, SC_JM1_T, SC_JM1_A, SC_JM1_C, SC_JM1_G, SC_JM1_D, SC_C01_N, SC_JM2_I, SC_JM2_N, SC_JM2_C, SC_C02_D, SC_JM2_B, SC_ERIC1_0, SC_ERIC1_A, SC_ERIC1_B, SC_ERIC1_C, SC_C03_H, SC_HUNT1_0, SC_HUNT1_B, SC_HUNT1_A, SC_C04_F, SC_C04_S, SC_MIA2_0, SC_MIA2_B, SC_MIA2_A, SC_ERIC2_A, SC_C07_A, SC_C08_R, SC_JM4_A, SC_C09_F, SC_C09_S, SC_JM4_B, SC_JM4_C, SC_JM5_A, SC_JM5_B, SC_JM5_C, SC_JM5E, SC_JM5_R, SC_JM5_N, SC_JM6_A, SC_JM6_B, SC_JM6_C, SC_ERIC4_A, SC_HUNT4_A, SC_JM8_A, SC_MIA6_A, SC_JM9_A, SC_C12_R, SC_C12_RK, FB_C12, SC_C12_S, SC_JM9_B, SC_JM9_D, SC_FN1_A, SC_C13_P, SC_FN1_B, SC_FN1_C, SC_FN1_D, SC_FN2_A, SC_FN_A1, SC_FN_A3, SC_FN_A5, SC_FN_A4, SC_FN_B1, SC_JM7_A, SC_JM7_B, SC_ERIC3_B, SC_HUNT3_A, SQ_RAD_1_E, SQ_ERIC_1_E
- Voice: every line has a voice under `Content/Survival/Audio/Voice/{AR,EN}/V_<line id>` and a face clip under `Content/Survival/Animations/Face/{AR,EN}/FA_<line id>`. The clip goes with the line id, so a line moved to another conversation keeps its voice.

## Appendix D. Tools and docs that name her

- `Tools/Anim/cine_import.py`: 4 lines, first 1, 2, 11, 13
- `Tools/Anim/export_c01_refs.py`: 1 lines, first 3
- `Tools/Anim/export_c15_refs.py`: 1 lines, first 2
- `Tools/Anim/export_hero_bodies.py`: 1 lines, first 1
- `Tools/Anim/export_kiss_refs.py`: 1 lines, first 2
- `Tools/Anim/export_prologue_refs.py`: 1 lines, first 2
- `Tools/Anim/export_school_refs.py`: 1 lines, first 2
- `Tools/Anim/import_c15_anims.py`: 1 lines, first 2
- `Tools/Anim/import_gear.py`: 2 lines, first 2, 14
- `Tools/Anim/import_kiss_anims.py`: 2 lines, first 2, 14
- `Tools/Anim/import_menu_anims.py`: 1 lines, first 2
- `Tools/Anim/import_prologue_anims.py`: 1 lines, first 3
- `Tools/Anim/make_boiler_anims.py`: 13 lines, first 1, 8, 41, 70, 299, 2696
- `Tools/Anim/make_c01_anims.py`: 8 lines, first 1, 4, 7, 33, 162, 410
- `Tools/Anim/make_c15_anims.py`: 15 lines, first 24, 125, 139, 141, 142, 159
- `Tools/Anim/make_gear.py`: 5 lines, first 3, 32, 34, 35, 36
- `Tools/Anim/make_hide_bag.py`: 1 lines, first 3
- `Tools/Anim/make_kiss_anims.py`: 58 lines, first 3, 5, 30, 65, 104, 137
- `Tools/Anim/make_menu_anims.py`: 5 lines, first 4, 11, 33, 91, 365
- `Tools/Anim/make_school_anims.py`: 4 lines, first 1, 3, 8, 29
- `Tools/Anim/make_story_anims.py`: 2 lines, first 380, 396
- `Tools/Anim/make_sun_anims.py`: 35 lines, first 1, 3, 8, 15, 40, 53
- `Tools/Anim/pairlib.py`: 4 lines, first 1, 4, 41, 552
- `Tools/Anim/turn_c15_chair.py`: 1 lines, first 2
- `Tools/Audit/move_stage10_mannequin.txt`: 1 lines, first 3
- `Tools/Cinematics/heroes_in_sequences.py`: 2 lines, first 3, 13
- `Tools/Cinematics/make_c01_meeting.py`: 18 lines, first 1, 3, 4, 7, 30, 40
- `Tools/Cinematics/make_c12_roof_kiss.py`: 12 lines, first 10, 23, 36, 37, 52, 54
- `Tools/Cinematics/make_c15_roof.py`: 11 lines, first 3, 56, 58, 62, 66, 165
- `Tools/Cinematics/make_c15_school.py`: 9 lines, first 3, 5, 21, 66, 177, 208
- `Tools/Cinematics/make_fn_ap.py`: 10 lines, first 4, 49, 214, 218, 229, 235
- `Tools/Cinematics/make_fn_b2.py`: 6 lines, first 4, 5, 19, 55, 166, 176
- `Tools/Cinematics/make_light.py`: 1 lines, first 59
- `Tools/Cinematics/make_openings.py`: 9 lines, first 5, 7, 50, 276, 278, 285
- `Tools/Cinematics/make_p_mia_boiler.py`: 9 lines, first 1, 4, 6, 7, 8, 16
- `Tools/Cinematics/make_walter.py`: 1 lines, first 57
- `Tools/Face/eric_mia_ids.txt`: 99 lines, first 72, 73, 74, 75, 76, 77
- `Tools/Face/face_postprocess.py`: 1 lines, first 1
- `Tools/Face/make_face_clips.py`: 1 lines, first 6
- `Tools/HandTools/import_hide_bag.py`: 1 lines, first 16
- `Tools/Imports/hero_outfits.py`: 3 lines, first 48, 64, 81
- `Tools/Imports/make_quarter_station_items.txt`: 2 lines, first 1, 3
- `Tools/Imports/mia_colors.py`: 3 lines, first 1, 21, 41
- `Tools/Imports/mia_outfit.py`: 1 lines, first 1
- `Tools/Imports/mia_shape.py`: 1 lines, first 1
- `Tools/Imports/mia_shoes.py`: 3 lines, first 1, 12, 57
- `Tools/Imports/mia_shorts_colors.py`: 2 lines, first 1, 8
- `Tools/Imports/set_metahuman_looks.py`: 1 lines, first 2
- `Tools/Plant/make_plants.py`: 4 lines, first 119, 121, 142, 149
- `Tools/QA/make_regression_59.py`: 3 lines, first 30, 121, 123
- `Tools/Story/build_script_table.py`: 6 lines, first 1, 20, 21, 132, 142, 247
- `Tools/Story/export_dialogue_en.py`: 1 lines, first 12
- `Tools/Story/export_script_dialogue.py`: 2 lines, first 36, 44
- `Tools/Story/hero_ids.json`: 158 lines, first 2, 3, 4, 5, 6, 7
- `Tools/Story/set_shots.py`: 4 lines, first 8, 9, 11, 20
- `Tools/Story/shots_rest.py`: 13 lines, first 4, 7, 14, 18, 25, 28
- `Tools/Story/english/lines_en.txt`: 165 lines, first 58, 64, 65, 71, 72, 73
- `Tools/Story/msa/1_eric.txt`: 3 lines, first 60, 66, 67
- `Tools/Story/msa/2_mia.txt`: 80 lines, first 2, 3, 4, 5, 6, 7
- `Tools/Story/msa/3_story_a_1.txt`: 4 lines, first 4, 16, 62, 143
- `Tools/Story/msa/3_story_a_2.txt`: 39 lines, first 21, 22, 23, 24, 25, 26
- `Tools/Story/msa/3_story_b_1.txt`: 11 lines, first 24, 25, 26, 30, 31, 32
- `Tools/Story/msa/3_story_b_2.txt`: 11 lines, first 36, 55, 100, 125, 131, 132
- `Tools/Story/msa/3_story_b_3.txt`: 5 lines, first 36, 54, 87, 113, 120
- `Tools/Story/msa/3_story_b_4.txt`: 4 lines, first 14, 17, 34, 83
- `Tools/Story/msa/4_side_2.txt`: 3 lines, first 32, 70, 73
- `Tools/Story/msa/dirs_1.txt`: 95 lines, first 62, 63, 64, 65, 66, 67
- `Tools/Story/msa/dirs_2.txt`: 51 lines, first 9, 27, 30, 44, 49, 66
- `Tools/Story/msa/dirs_3.txt`: 41 lines, first 3, 6, 7, 21, 26, 27
- `Tools/Story/msa/dirs_4.txt`: 4 lines, first 2, 25, 92, 95
- `Tools/Story/msa/quests_ar.txt`: 15 lines, first 15, 88, 105, 106, 108, 109
- `Tools/Story/Retired/hero_ids.py`: 5 lines, first 4, 11, 14, 26, 145
- `Tools/Story/script/1_eric.txt`: 9 lines, first 210, 213, 214, 215, 216, 217
- `Tools/Story/script/2_mia.txt`: 97 lines, first 1, 3, 4, 5, 6, 8
- `Tools/Story/script/3_story_a.txt`: 153 lines, first 26, 27, 28, 30, 32, 33
- `Tools/Story/script/3_story_b.txt`: 211 lines, first 29, 30, 31, 32, 34, 35
- `Tools/Story/script/4_side.txt`: 33 lines, first 3, 14, 18, 20, 41, 43
- `Tools/Video/capture_short_bridge.py`: 3 lines, first 2, 12, 33
- `Tools/Video/make_short_bridge_v2.py`: 2 lines, first 1, 17
- `Tools/Voice/elevenlabs_voice.py`: 1 lines, first 13
- `Tools/Voice/README.md`: 1 lines, first 24
- `Tools/Voice/voices.txt`: 1 lines, first 15
- `Tools/Voice/voices_en.txt`: 2 lines, first 2, 11
- `Tools/WorldGen/make_blue_house.ps1`: 1 lines, first 4
- `Tools/WorldGen/make_ch11.ps1`: 1 lines, first 1
- `Tools/WorldGen/make_ch12.ps1`: 3 lines, first 7, 60, 94
- `Tools/WorldGen/make_ch13.ps1`: 2 lines, first 122, 125
- `Tools/WorldGen/make_ch15.ps1`: 2 lines, first 65, 66
- `Tools/WorldGen/make_ch6.ps1`: 1 lines, first 6
- `Tools/WorldGen/make_ch8.ps1`: 2 lines, first 1, 2
- `Tools/WorldGen/make_ch9.ps1`: 2 lines, first 2, 109
- `Tools/WorldGen/make_chalk.ps1`: 1 lines, first 1
- `Tools/WorldGen/make_haven_square.ps1`: 2 lines, first 1, 162
- `Tools/WorldGen/make_hq.ps1`: 1 lines, first 170
- `Tools/WorldGen/make_menu_scene.py`: 2 lines, first 1, 195
- `Tools/WorldGen/make_mia1.ps1`: 6 lines, first 1, 5, 18, 20, 40, 53
- `Tools/WorldGen/make_mia2.ps1`: 5 lines, first 1, 7, 82, 102, 120
- `Tools/WorldGen/make_portmercy.ps1`: 1 lines, first 1
- `Tools/WorldGen/make_school_gym.py`: 4 lines, first 7, 8, 110, 121
- `Tools/WorldGen/make_side_quests.ps1`: 1 lines, first 1
- `Tools/WorldGen/make_south_places.ps1`: 1 lines, first 7
- `Tools/WorldGen/places_mia1.txt`: 15 lines, first 4, 5, 6, 7, 8, 9
- `Tools/WorldGen/places_mia2.txt`: 83 lines, first 4, 7, 8, 9, 10, 11
- `Tools/WorldGen/places_mia_haven.txt`: 1 lines, first 1
- `Tools/WorldGen/places_tapes.txt`: 2 lines, first 20, 34
- `Tools/WorldGen/rooms_up.py`: 1 lines, first 129
- `Tools/WorldGen/Retired/make_d4gate.ps1`: 1 lines, first 2
- `Tools/WorldGen/Retired/make_mia_tunnel.ps1`: 1 lines, first 1
- `Tools/WorldGen/Retired/make_quarter_station.ps1`: 7 lines, first 1, 6, 20, 33, 45, 87
- `Tools/WorldGen/Retired/places_tunnel_kids.txt`: 1 lines, first 1
- `Docs/Art_Bible.md`: 3 lines, first 113, 125, 138
- `Docs/Audio_Design.md`: 1 lines, first 171
- `Docs/Checklist.md`: 46 lines, first 18, 20, 21, 33, 53, 54
- `Docs/Combat_Anim_Map.md`: 8 lines, first 22, 129, 403, 404, 651, 669
- `Docs/Content_Audit.md`: 2 lines, first 97, 197
- `Docs/Demo_Design.md`: 2 lines, first 15, 22
- `Docs/Engine_Upgrade_5.9.md`: 3 lines, first 87, 197, 396
- `Docs/GDD.md`: 3 lines, first 103, 140, 143
- `Docs/Level_Design.md`: 7 lines, first 25, 96, 125, 131, 141, 142
- `Docs/Localization.md`: 1 lines, first 57
- `Docs/Marketing.md`: 2 lines, first 52, 107
- `Docs/Master_Plan.md`: 4 lines, first 205, 289, 299, 302
- `Docs/Music_List.md`: 6 lines, first 51, 59, 64, 67, 68, 95
- `Docs/Music_Prompts.md`: 2 lines, first 209, 268
- `Docs/Press_Kit.md`: 1 lines, first 29
- `Docs/Purchase_List.md`: 9 lines, first 35, 39, 56, 59, 69, 70
- `Docs/Puzzle_Quests.md`: 1 lines, first 73
- `Docs/QA_Playtest_Plan.md`: 4 lines, first 81, 84, 86, 87
- `Docs/Quest_Design.md`: 9 lines, first 46, 51, 52, 56, 59, 68
- `Docs/Review_2026-11-13.md`: 33 lines, first 97, 98, 109, 122, 132, 134
- `Docs/Review_2026-11-22.md`: 2 lines, first 92, 95
- `Docs/Steam_Page.md`: 4 lines, first 55, 83, 280, 319
- `Docs/TDD.md`: 2 lines, first 203, 353
- `Docs/Trailer_Script.md`: 7 lines, first 41, 46, 49, 50, 55, 57
- `Docs/UI_UX_Design.md`: 2 lines, first 141, 195
- `Docs/VO_Brief.md`: 7 lines, first 19, 28, 33, 45, 57, 61
- `Docs/World_Fill_From_Unused.md`: 8 lines, first 97, 117, 187, 197, 250, 294
- `Docs/World_Fill_Plan.md`: 8 lines, first 15, 58, 59, 62, 73, 74
- `Docs/Playtest/Exe_1216.md`: 4 lines, first 15, 16, 19, 32
- `Docs/Playtest/S1.md`: 3 lines, first 1, 14, 37
- `Docs/Story/00_Story_Bible.md`: 34 lines, first 24, 35, 39, 99, 100, 104
- `Docs/Story/14_Names.md`: 4 lines, first 4, 5, 15, 84
- `Docs/Story/18_Eric_and_Mia.md`: 29 lines, first 3, 7, 8, 10, 29, 33
- `Docs/Story/19_Haven_From_Scratch.md`: 18 lines, first 4, 52, 54, 55, 57, 62
- `Docs/Story/Opening_Cinematic.md`: 17 lines, first 271, 275, 310, 357, 384, 386
- `Docs/Story/Prologue_Build_Plans.md`: 8 lines, first 75, 638, 686, 728, 735, 760
- `Docs/Story/Prologue_Survival_Chain.md`: 2 lines, first 167, 170
- `Docs/Tripo/02_Next_Props.md`: 2 lines, first 17, 25
- `Docs/Tripo/03_Tripo_Needs.md`: 2 lines, first 53, 71
- `Docs/Tripo/README.md`: 1 lines, first 80
- `Docs/Video/2026-12-07_hook_crossing.md`: 3 lines, first 25, 56, 58
