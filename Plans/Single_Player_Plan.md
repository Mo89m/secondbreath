# Single player, Eric only, Mia an NPC: the one plan

> **Old (note of 26 December 2026):** a work plan of 23 December, kept for its history; stages 0-3 are done, and Mia's own quests (P_MIA, C08_MIA, C12_MIA) are out of `Quests.txt`. What replaced its story is `Docs/Story/01_Canon.md`: Lily was never sold (she took Hawke's flash drive and fled); Eric and Mia first meet in the forest at the end of stage one, not at the fire pit in chapter 1; the first gun is Walter's pistol (JM1); the film is `OPEN_2`, not `OPEN_1`.

**Owner, 2026-12-23: the later story may change a lot; work stays in stage one of the game (building the haven), one stage at a time. So only stages 0-3 below are done now. Stages 4-6 and both questions in section C wait until the work reaches those chapters.** The briefs named below are Single_Player_ui.md, _mia.md, _words.md in this folder.

Written 2026-12-23 from reading the code and the three briefs. Nothing was built or run.
Briefs (same folder), cited as UI §n, MIA §n, WORDS §n: `sp_ui.md`, `sp_mia.md`, `sp_words.md`. They hold the replacement code and the texts; this file says the order, what to change in them, and the tests. **Where they differ, this file wins.**
Paths: `Source/Game/` unless they start with Content, Config, Tools, Docs, Saved. Line numbers = working tree of 2026-12-23; search for the quoted name. `Q` = Content/Story/Quests.txt.

## A. Corrections to the briefs (read first)

1. **A changed Quests.txt does not break a save by itself.** `ASurvivalStory::RestoreState` (Story/SurvivalStory.cpp:2722-2778) finds a saved step again by its fingerprint. MIA §4.6 says the story "would stand still": true only for quests that no longer exist.
2. **The fingerprint holds the step type's NUMBER** (SurvivalStoryData.h:134-138). Taking `PlayAs` out of the middle of `ESurvivalStepType` (h:37) shifts every type after it (goto is safe; cinematic, fade, site, see, deer, film are not) and an old save jumps to a wrong step. **Reuse the slot: rename `PlayAs` to `PartnerFree`** (needed anyway). It must stay the last of its line. New types only at the end, after `Film`.
3. The fingerprint also holds the Arabic text and the condition. Do not reword P_ERIC steps in this work, except its end. Dropping `?!pro_mia` at Q:89 only matters for a save made inside the opening film: acceptable.
4. **`partnerat` far from Eric puts Mia under the ground.** `WaitAt` (Player/SurvivalCompanion.cpp) traces from her own height +400. In C09 she comes from Haven (about 850) to the hospital gate (about 1450), 2 km away, in cells that are not loaded; she is no streaming source. Today it is hidden because the player stands nearby. Fix in stage 4 (deferred spot).
5. MIA §3.3 puts ERIC2's `partnerat ... hold` at Q:662. That is right only because Eric is then at the camp; never put it at the quest's start (she would vanish from his side 1.5 km earlier).
6. MIA §3.4 adds `goto the infirmary roof` to C08_R: **do not**. The scene notes set Eric on the hill above the farm. Keep `evening` + `conv` as they are.
7. MIA3 needs no `partnerat`: she already walks with him.
8. WORDS §3b keeps NAR_MIA_P for a "watched day 731"; MIA §3.2 cuts it. Follow MIA.
9. WORDS keeps the keys PromptCarTaken, PromptRideAlong, SleepWaiting, DialogueVote; UI §8 deletes three of them. Rule: a key goes in the same commit as its last use (PromptCarTaken stays).
10. A bare new game had Mia's own save record from P_MIA. Now she first appears with her Blueprint's defaults (clothes, full health, no mask until JM1's `wear GasMask`). Look at her once at the pit.
11. `gone_abunoah` is set at Q:842 and cleared only in C12_MIA (Q:1057): the clear must move to C12_M or Walter stays gone for the rest of the story.
12. `Tools/Story/sweep_stricthands.sh` still names old ids (P_TH, JA1...): it cannot run today. New list in stage 4.
13. **`Tools/QA/DevRun/run2.sh` ends with `git checkout -- Saved/SaveGames/`** (unless `keep`): it throws away saves that are not committed, and the saves there now are not. Stage 0 comes before any test.

## B. Rules for every stage

- CRLF sources and Quests.txt: Edit or Python, never `sed -i`. Compare CR counts with HEAD before the commit.
- Replicated properties, Server/Client/Multicast functions and `HasAuthority` stay.
- A stage ends with: build clean (`Result: Succeeded`), its tests, no `Fatal|Ensure|SurvivalQuest: unknown` in the log, one commit. A failing stage is not committed; the one before it is a playable game.
- Test shape: `bash run2.sh <log> <max s> "<dev words>" "<end regex>"` then grep `Saved/Logs/<log>.log`. The word `storykeys` skips films and talks; add it only where the film itself is not tested. Regexes below are log lines; check each once against the source as it is written.
- Order matters: 0, 1, 2, 3 are independent of the story; **4 is one commit**; 5 needs 4; 6 needs 5; 7 last.

---

## Stage 0. Make it safe to start

1. The tree holds much other unfinished work (fishing, map by walking, diving, campfire, rain pool). Finish or park it: **commit it by itself first**, or later stages cannot be undone cleanly. SurvivalGameMode, PlayerController, SaveSubsystem and Quests.txt are the shared files.
2. Copy `Saved/SaveGames` to a folder outside the tree, for example `scratchpad/saves_before_sp/`. Read there: SurvivalWorld and SurvivalCheckpoint are version 4, Eric, only P_ERIC running; Older1 and Older2 are version 2 with old ids, played as Mia. These four are the test files for old saves.
3. Baseline to compare with: `python Tools/Story/check_story.py` (note its `!!` lines), `bash Tools/QA/DevRun/save1.sh base`, and one New Game by hand with the select screen.

Done when: tree clean, copies made, baseline outputs kept.

---

## Stage 1. New Game is Eric; the select screen is gone

After it: title > New Game > loading > opening film > Eric in the forest. Split screen, Join and the swap key still exist and still work as today.

**Edits**
- `Core/SurvivalGameMode.cpp:552-564` TryResumePlayer: UI §2, but until stage 4 a save may still say Mia (the `playas` steps live on):
  ```cpp
  const int32 Saved = Save ? Save->FindPlayerSurvivor(PlayerKey(PC)) : INDEX_NONE;
  if (PC && !PC->GetPawn() && TrySpawnSurvivor(PC, Saved == INDEX_NONE ? 0 : Saved)) { log "SurvivalSave: ... plays <name>" }
  ```
  The second split-screen player must not hit this with index 0 taken: keep his way in (HandCompanionTo) and only use the `0` when this is the first local player.
- `Player/SurvivalPlayerController.cpp`: 156-166, 237-240, 325-334, 5811-5867, and the `CharacterSelect` tests at 310, 368, 398, 404, 5876, 5951, 6174, 7333; dev step 0 (3630-3688). `.h`: 10, 19, 29, 211-212, 216, 387. Code in UI §2, §3, §9.
- `UI/SurvivalScreens.h/.cpp`: delete USurvivalPictureButton and USurvivalCharacterSelectWidget (h:214-304, cpp:1514-2001) and the include at cpp:42.
- Delete `UI/SurvivalSelectStage.h/.cpp`. In `UI/SurvivalMenuSurvivor.*` drop `bStageLight` (h:30, cpp:89): only the stage set it.
- `World/SurvivalMusicSubsystem.h/.cpp`: `Select` mood out; M2 joins the Loading mood (UI §3).
- `UI/SurvivalStrings.inl`: character-select block 155-162, EricDesc, MiaDesc, EricBio, MiaBio.
- Comment at Story/SurvivalStory.cpp ~2168.

**Dev words after it:** `pick` and `survivor=N` are accepted and ignored (1 warns), so every older test line, save1.sh, audit_batches.py and Engine_Upgrade keep working. `survivor=1` clip audits on Mia's body no longer work: audits of her clips need her as companion (`together partnergun ...`); say so in the head of Tools/Anim/audit_batches.py.

**Tests**
| Words | Proves |
|---|---|
| `menunew loading` (no save, then with a save: the question comes, answer Start) | film starts, then Eric stands in the forest, input works, no cursor; log `plays Eric`, `P_ERIC`, day 1 at the start hour; the chapter card is seen (it waits for the loading screen, ChapterCard.cpp:273) |
| `pick survivor=0 storykeys quest=P_ERIC:68` | old test lines run |
| `menucontinue`, then the pause menu's Restart Mission | loads where he was; the mission-start save made 4 s after the quest start holds Eric's start place, not 0,0,0 |
| `bash save1.sh s1` | same result as the baseline |
| die once (`hurtme=1` near a grey one, or water at 0) | he comes back as Eric |
| `quest=P_ERIC:<index of the last cinematic>` with `storykeys` | today's jump to Mia still works until stage 4 |

---

## Stage 2. No online, no split screen

**Edits, one commit** (UI §1, §5, §6, §7 with code)
- Delete `Core/SurvivalSessions.h/.cpp`; uses: Core/SurvivalGameState.cpp:2, 20-24; PlayerController.cpp:127, 7212-7217; Screens.cpp:2, 1352-1362.
- Delete `UI/SurvivalViewportClient.h/.cpp` **together with** Config/DefaultEngine.ini:89; PlayerController.cpp:113, 836, 2172.
- Config/DefaultEngine.ini: `[OnlineSubsystem]`, `[Voice]`, `[OnlineSubsystemSteam]`, net driver blocks, console variables 150-151; add `bUseSplitscreen=False` under `[/Script/EngineSettings.GameMapsSettings]`. Config/DefaultGame.ini:105-106 out. **Keep** `wp.Editor.IsStreamingGenerationLogAllowed=0`.
- Game.Build.cs (OnlineSubsystem, OnlineSubsystemUtils, EngineSettings); Game.uproject (four plugin entries: delete them, never `Enabled:false`). Regenerate project files.
- Title screen: Play and Join screens out, New Game direct; `bHosted` out everywhere (Screens, SaveSubsystem, SaveGame, GameMode); `listen?` out (Screens.cpp:1497, 2049).
- Settings: split row, `bSplitSideBySide`. `UI/SurvivalWidgets.cpp:209-218`, `UI/SurvivalFilm.cpp:82-84`, `UI/SurvivalHUD.cpp:758-760`, `Story/SurvivalStoryData.cpp:587-597`.
- `Core/SurvivalGameMode.*`: HandCompanionTo out; the "first local player" condition of stage 1 falls away. PlayerKey stays ("Host" is the key in saves).
- Dev words out: `joinat=`, `p2ride`, `split=`, the second player in `storyhands`, `nosplitq`.
- Strings: JoinGame, Play*, Solo*, Host*, Join*, Split*, HelpSplitScreen, InviteFriend, JoinSteam, MapSurvivor. **HelpSplitScreen is asked for by a name put together at run time ("Help" + row key): delete it with the row, not before.** Change HelpTabControls and HelpDifficulty (WORDS §1b).

**Old saves:** a hosted save has a field the class no longer has; it is skipped and the game opens solo. No version change yet.

**Tests**
| Words | Proves |
|---|---|
| start the game with no words, look at title, Settings (all tabs), Pause | the game starts at all (viewport class + ini); no Join, no split row, no invite; layout still fills 1600x900 and 21:9 |
| `menunew loading`, `menucontinue` | both still go in |
| pad in hand: walk, X does what it does for player 1, menus with the pad cursor | the pad is not asking for a second player |
| `pick storykeys quest=JM1` | Mia still follows (UpdateCompanion untouched) |
| log | no `SurvivalSessions`, no `SteamSockets`, no missing class |
| `grep -rnE "Sessions\b.*Survival\|ViewportClient\|bHosted\|SplitSide\|JoinSecond\|listen\?" Source Config` | nothing of ours |

---

## Stage 3. What is left on screen from two players

**Edits** (UI §10, §8)
- Ending vote out: DialogueUI.h:90-91, .cpp:52-54, 536, 628, 635-641; SurvivalStory.cpp:389-399, 2272-2282, 2308-2313, 2515-2590; h:250-257. Keep "ended without a choice: it plays again" (2617-2635). Rename IsVoteConversation to IsEndingChoice.
- Film: "waiting for the other survivor" out (SurvivalFilm.cpp:85-87, 387-412), `bSkipped` with it.
- Sleep toast (World/SurvivalBed.cpp:197, SurvivalHandCraftSeat.cpp:454) and SleepWaiting.
- Car prompt (Vehicles/SurvivalVehicle.cpp:209-215) and PromptRideAlong. Mia still rides along.
- Map (UI/SurvivalMapUI.cpp:992-1034, 106-107, h:140-141): other players' dots become **one dot for Mia** when she is in the world.
- Strings DialogueVote, DialogueVoteWaiting. Dev word `storychoice2`.

**Tests**
| Words | Proves |
|---|---|
| `pick flags=together quest=C14 storykeys storychoice=1` (then 2) | one press decides; the ending goes on |
| same without a choice for its whole time | the talk plays again |
| `menunew loading`, hold Space in the film | it ends at once, Eric stands in the forest |
| `pick flags=together goto=<Haven> worldmap` + screenshot | Mia's dot and name; none with `flags=together+apart` |
| sleep in a bed and by the fire (`nighttest`) | the night passes, no toast |

---

## Stage 4. The story is Eric's; nobody can become Mia (ONE commit)

The heart of the change. Data and code must go in together.

### 4a. Quests.txt
| Where | Edit |
|---|---|
| 89 | drop `?!pro_mia` |
| 293-304 | replace all by one line `start JM1`. Keep 291-292. **Without this the story ends after the prologue.** |
| 306-368 | P_MIA out |
| 380 | `partnerat -91800 -72600 20` stays |
| JM1, before the plant (~401-406) | `hint Stance` and one notice on the filter bar (P_MIA taught both) |
| MIA1 573-643, MIA2, MIA3 784 | texts to Eric: WORDS §2b-2c. After `conv SC_C04_S` (595): `dream SC_MIA_P1` (Sean's death; voiced) |
| ERIC2, right after 662 `talk raad` | `partnerat -248800 -72580 <yaw> hold`; after `conv SC_C06_M` (672): `partnerfree` |
| C07 680-681 | `fade -1 3 keep` before `setflag apart`. Chapter 8's card follows at once and lifts the black (ChapterCard.cpp:285-292); it must also come when a loaded game stands there |
| C08_ERIC | out: 693, 694, 700, 701. After 699: `radio SC_C08_B` (voiced) |
| C08_MIA 703-722 | out |
| C08_R | `after C08_ERIC`; out: 726, **730**, 733-736. 731 stays |
| C09, directly before 751 | `clearflag apart` (moved from 730) |
| 749 | WORDS §2d |
| C11_S, after `fade 17 3` | `partnerat <east hill> <yaw> hold`; `partnerfree` after `talk saqr` |
| C12_ERIC | out: 1022, 1023, 1038, 1039 |
| C12_MIA 1041-1060 | out |
| C12_M | `after C12_ERIC`; 1064 out; before 1065: `setflag shot_tguard1`, `setflag shot_tguard2`, `setprop celldoor off`, `clearflag gone_abunoah`; after 1065: `partnerat -164450 -265300 90`; out: 1091-1094 |
| after 1251 (ending B film) | `?ending_b setflag apart`; and SQ_LET, where she reads aloud: `?ending_b clearflag apart` with a line, or text only (MIA §3.3) |
| comments 33, 60-69, 371, 686-689, 732 | WORDS §2e |

Then `Tools/Story/script/*.txt` where scene notes or barks change, both exporters, and move MIA_5_070 ("the gate is heavy") into SC_C08_R between C08_R_110 and _120. Leave the unused lines in the script until stage 7.

### 4b. Code
- `Story/SurvivalStoryData.h/.cpp`: `PlayAs` becomes `PartnerFree` in the same place (A2); word `partnerfree`, word `playas` out; `partnerat` takes a 4th word `hold` into `Step.Target`; `survivor` and `prologue 1` handling out, `prologue 0` stays (IsPrologueTime needs it).
- `Story/SurvivalStory.cpp`: 1319-1325 PlayAs out; 1411-1420 passes hold; PartnerFree calls the game mode.
- `Core/SurvivalGameMode.*`: SwapWithCompanion, PlayAs out; TryResumePlayer always 0; UpdateCompanion: her index is 1, not "the one he is not" (624).
- **Deferred waiting spot** (A4), in the game mode: `{ bool bSet; FVector2D At; float Yaw; bool bHold; }`.
  - Eric farther than 100 m, or the ground there not loaded (the streaming query of SurvivalStory.cpp:882-900, radius 40 m): if she stands beside him she leaves unseen (4c); she is not in the world, and the 1 s timer does **not** spawn her beside him.
  - Eric within 100 m and loaded: spawn or move her there; floor trace from +5000 to -5000 about the marker's ground, taking the hit nearest the quest's own height, never from her own height.
  - Eric within 10 m: she walks with him and the spot is cleared, unless hold: then only `partnerfree`, a new `partnerat` or `apart` clears it.
  - The cinematic's wait for the partner (SurvivalStory.cpp:874-879, 3 s) then finds her there.
- `PlayerController.*`: SwapPartner, its bind (6018-6029), dev word `swapat=` (partner part at 2305-2312 only; the gun swap at 5653-5659 stays); `freeplay` skips P_ERIC only. `UI/SurvivalKeys.cpp:35` and string Key_Swap.
- `UI/SurvivalChapterCard.cpp:24` (P_MIA), the C08_MIA row, and the key rule at 88-89 out. `Core/SurvivalAchievements.cpp:18`: MIA_TUNNEL on `done_MIA1` (the memory is told there).
- `Story/SurvivalStoryProp.cpp`: second player's crawl 564-573, 703-707 out; Mia's own branch stays.
- `Tools/Story/check_story.py:101, 132-133, 271`: `partnerfree` in, `playas`/`survivor` out. `sweep_stricthands.sh`: ids JM1, JM2, ERIC1, HUNT1, MIA1, MIA2, ERIC2, C07, C08_ERIC, C08_R, C09, MIA3, C10...; no Mia halves.

### 4c. Leaving and coming unseen
Set the flag as now, but the companion is destroyed only when she is off Eric's screen or the screen is black (else walk away up to 20 s, then go). Spawning beside him: behind the camera.

### 4d. Saves
- `Core/SurvivalSaveGame.h`: CurrentVersion = 5; new fields for the waiting spot (4b), restored before the first UpdateCompanion.
- `Core/SurvivalSaveSubsystem`: `IsSaveTooOld()`, beside IsSaveTooNew (203-211). A save **loads** when Version is 5, or when Version is 4 and `PlayerSurvivors["Host"]` is 0 and none of P_MIA, C08_MIA, C12_MIA stands unfinished in Quests. Finished ones are dropped from the list. Everything else (versions 1-3, saved as Mia, inside a Mia part) is refused.
- Refused: same handling as SaveTooNew: StartSession 296-326 does not load it, 1192 never writes over it, menu dialog (Screens.cpp:146-156, 2040) with new strings "A save from an older version / This game was saved before Second Breath became Eric's story alone. It cannot be carried on; New Game keeps it as an older save." Same test for each row of the Load screen and for the mission-start save.
- `FindPlayerSurvivor` out.

### Tests
| Words | Proves |
|---|---|
| `check_story.py` | no new `!!`; every quest reachable |
| saves from stage 0: SurvivalWorld (v4) | loads as Eric at the same P_ERIC step (log has no "which changed in Quests.txt"), house and fire there |
| Older1 (v2), and a save made in stage 3 inside P_MIA | dialog, file unchanged (hash), New Game works |
| `pick storykeys quest=P_ERIC:<last cinematic>` | `JM1` starts at once; no black screen, no time card |
| from there, walk to the square | Mia is at the pit, not beside him; feet on the ground; dressed |
| save (`savetest`-like) before the meeting, `continue` | she is still at the pit |
| `quest=C08_ERIC storykeys flags=together+apart` through to C09 | no Mia at the farm; SC_C08_R plays with only Eric in the world (camera and both voices!); she stands at the hospital gate, on the ground |
| `quest=ERIC2 storykeys flags=together` | in the ring she is not there; she is in the tent; walks with him after SC_C06_M |
| `quest=C11_S`, `quest=C12_ERIC` through C12_M, `storykeys flags=together` | hill; Walter present in the square and in C13+; the cell door open |
| `quest=C09`, `quest=C13`, d4gate in JM1 | she still does the vent, the panel, the bolt |
| Q key and LB | nothing |
| the new sweep, `storykeys stricthands slay`, every chapter | all DONE, no STALL. **The long one: run it before the commit** |

---

## Stage 5. Mia cannot be lost

**Edits**
- `Player/SurvivalStatsComponent.cpp`: one floor for a pawn with ASurvivalCompanionController, health never below 1, in **all three** ways to die: ApplyDamageFrom (151-169), the tick's hunger/thirst/air/drowning (125-139; the briefs name only the first) and SetStats (205-218). At 1: kneels 8 s, grey ones drop her as a target, up at 30.
- `Core/SurvivalGameMode.cpp` UpdateCompanion: a dead or fallen-out partner is replaced. `Story/SurvivalStoryProp.cpp:618-621`: asks for her before giving up.
- `Story/SurvivalStory.cpp` Have 687-707, Tokens/Give 1247-1276, Bottle 1279, Take 1286-1306, Stats 1646: only the played one; `wear` and `filter` both; `give` of guns, ammunition and medicine to both, as today.
- `Player/SurvivalCompanion.cpp`: KeepAlive also keeps one spare magazine for the gun she holds; FindThreat (108) ignores story NPCs with `bSparring`.
- Things already in her bag in a v4 save: on load, story items (what a `have`/`use` step names) go over to Eric's.

**Tests:** `partnergun` + `slay` off and grey ones on her; shoot at her; put her in the river; drop her from a roof (new dev word `hurtmia=N`): each time `kneels` then `is up`, never `dies of`. `quest=C11_J flags=together` with bandages only in her bag: the step still asks Eric. JM1 `tokens` paid once. `save1.sh s5`.

---

## Stage 6. Mia as a person (new value; may ship later than the rest)

1. **E: talk.** ASurvivalCharacter's focus gains her; prompt "Talk". A waiting story line first, else one line by situation: 21 BK_EM lines and the free BK_MIA ones are voiced already (MIA §4.5 lists them and the chapter gates).
2. **At home in Haven** (MIA §4.3): from JM2's infirmary; day at work, evening by the fire, night in a bed that is not Eric's; up again when he leaves, when grey ones come, or when a step needs her. Any use/goto step running in Haven puts her back with Eric.
3. "Wait here / come" only if wanted after playing.
Each pose is judged on her body in screenshots: seat height, feet, fingers.

**Tests:** `flags=together quest=JM2:<after infirmary>` with the clock words `noon`, `dusk`, `night` + screenshots; leave Haven at each hour, she catches up from out of view; E on her ten times in ch 2, 7 (away), 10; save and load at night.

---

## Stage 7. Clean up, words, store, exe

1. **Assets, through the editor with the reference check:** SW_Stinger_StartGame, SW_UI_SurvivorPick; LS_P_MIA_Boiler, LS_P_MIA_Sun and clips only they use; voice and face clips of NAR_MIA_P, SC_MIA_P2-P5, SC_MIA5_A, unused half of SC_MIA5_B, BK_ERIC_033/034, BK_MIA_033/034. **Keep** SC_MIA_P1, SC_MIA5's MIA_5_070, the D2 control room (SQ_RG_D2 uses it).
2. Tools: make_p_mia_boiler.py, section 2 of make_openings.py, make_boiler_anims.py, make_sun_anims.py. Script lines in 2_mia.txt, msa, lines_en.txt; export; check_story.
3. World: `GateKey` pickup (Tools/WorldGen/places_ch8.txt:44) out at the next bake of that cell; until then it is a harmless extra. The ch 12 hatch and cells stay as a place to search.
4. Optional voice, 2 lines x 2 languages: "731 days" on the roof (JM2), Walter "she left before dawn" (C08). The game works without them; the second can be a notice.
5. `Tools/QA/make_regression_59.py`: drop SOLO-02, SOLO-09, SOLO-10, SPLIT-*, NET-*; reword SOLO-03; regenerate the xlsx.
6. Docs in this order: `Docs/Steam_Page.md`, Press_Kit, Privacy_EULA, Trailer_Script (**nothing public may promise co-op**: tags and "Online Co-op / Split Screen" boxes too) WORDS §4; GDD, TDD, Master_Plan, Checklist and the rest §5; story bible and 18_Eric_and_Mia; `Docs/Online_Test_M02.md` out; `.claude/skills` §6 (ue-multiplayer-coop retired; others lose the co-op lines). Outside the repository §7: list for the owner, who publishes.
7. Final check:
   `grep -rnE "Sessions|SelectStage|CharacterSelect|ViewportClient|bHosted|SplitSide|JoinSecond|SwapPartner|SwapWithCompanion|listen\?|playas|\{Swap\}|P_MIA|C08_MIA|C12_MIA" Source Config Content/Story Tools/Story Tools/QA`
   finds only comments of history and the three ids in the old-save test.
8. **Packaged build**: New Game to the forest, Continue, pad, chapter 1 meeting. The cook must show no missing class from the removed ini lines.

---

## C. Owner's questions (the plan runs without an answer: defaults named)

1. Chapter 12, freeing Walter: default = Mia does it, heard on the radio. Alternative: Eric goes in and meets her at the cell; one new scene and voice, about the size of a small quest.
2. Day 731 (Mia's playable opening) is cut; only Sean's death stays, as a memory in chapter 4. Her finished boiler-room and sunrise scenes would go unused.
Chapter 8's hospital walk is heard, not seen, by the same rule as 1.

## D. Biggest risks

- 4a without 4b, or `start JM1` / `after C08_ERIC` / `after C12_ERIC` forgotten: the story stops silently. The sweep catches it.
- SC_C08_R and SC_C06_M play with one of the two not in the world or not speaking: seen only in play.
- The deferred spot is the one new mechanism: test it at the pit, the gate, the tent, the hill, the square, and after a load at each.
- The enum number (A2): test with the real v4 save, not a new one.
