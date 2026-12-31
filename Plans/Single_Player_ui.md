# Single player: menus, sessions, split screen, second player, character select

> **Old (note of 26 December 2026):** a work plan of 23 December, kept for its history; stages 0-3 are done, and Mia's own quests (P_MIA, C08_MIA, C12_MIA) are out of `Quests.txt`. What replaced its story is `Docs/Story/01_Canon.md`: Lily was never sold (she took Hawke's flash drive and fled); Eric and Mia first meet in the forest at the end of stage one, not at the fire pit in chapter 1; the first gun is Walter's pistol (JM1); the film is `OPEN_2`, not `OPEN_1`.

Owner's request (2026-12-23): single player only (no online, no co-op, no split screen), no character select, only Eric is played, Mia is an NPC.
Paths are under `Source/Game/` unless they start with `Config/`, `Content/`, `Tools/`, `Docs/`. Line numbers = the working tree of 2026-12-23 (uncommitted work included): search for the quoted text, not the number, once editing starts.
Nothing here was built or run. Everything below comes from reading the code.

Rule: Replicated properties, Server/Client/Multicast functions, HasAuthority stay. CRLF files: use Edit or Python, never `sed -i`.

## 0. Traps first

1. **`PlayAs` and the `playas` quest lines go in ONE commit, with the story brief.** Content/Story/Quests.txt `playas` lines: 296, 302, 359, 366, 701, 722, 1039, 1060. If section 2 always spawns Eric while those lines are still live, a save made in a Mia part reloads as Eric in the wrong place.
2. **`{Swap}` is used in Quests.txt 733 and 1091** ("Press {Swap} to go back to your own survivor"). Remove them in the same commit as the Swap key.
3. **`bDevSwapped` (PlayerController.h:409, cpp:5657-5659) is the GUN swap test, not the partner swap. Keep it.** The word `swapat=` has two readers: 2305-2312 (partner swap, delete) and 5653-5656 (time of the gun swap, keep).
4. `splittest` = splitting firewood. Keep. Only `split=` is split screen.
5. `GameViewportClientClassName` (Config/DefaultEngine.ini:89) and `UI/SurvivalViewportClient.*` go together, or the game does not start.
6. Plugins `OnlineSubsystem` and `OnlineSubsystemUtils` are **EnabledByDefault in UE 5.9** (checked in the engine's .uplugin files): deleting their .uproject entries leaves them on but idle. That is the wanted, safe result (base engine ini names their IpNetDriver). Do not set them to `Enabled: false`. `OnlineSubsystemSteam` and `SteamSockets` are off by default: deleting the entries turns them off.
7. SurvivalAchievements does NOT use the online subsystem: only comments (.h:11-12, .cpp:96 "Steam (later)"). Nothing blocks the removal. When Steam achievements are done, only OnlineSubsystemSteam comes back (or the plain Steamworks API); no sessions, no net driver.
8. Mia as companion must stay: `UpdateCompanion`, `SetCompanionSpot`, `GetCompanion`, EnterAsPassenger/GetPassenger, roster index 1, BP_Survivor_Mia.

## 1. Main menu: UI/SurvivalScreens.h / .cpp

| Where | Do |
|---|---|
| h:9 `class UEditableTextBox;` | remove |
| h:19-20 enum `Play`, `Join` | remove (check nothing stores the enum as a number: it is private to the widget) |
| h:30 comment "New Game / Join / Settings" | drop "Join" |
| h:44-45 BuildPlayScreen, BuildJoinScreen | remove |
| h:53-60 StartSolo, StartHost, RequestNewGame(bool), StartNewGame(bool), bPendingHost, JoinTyped | replace by `/** Asks first when that would replace a saved game. */ void RequestNewGame(); void StartNewGame();` (ContinueGame, QuitGame stay) |
| h:64 LastAddress, h:69-70 AddressBox | remove |
| cpp:2 `Core/SurvivalSessions.h`, cpp:8 EditableTextBox include, cpp:42 `UI/SurvivalSelectStage.h` | remove |
| cpp:94 `AddressBox = nullptr;` | remove |
| cpp:312-329 BuildPlayScreen, 331-376 BuildJoinScreen, 443-477 StartSolo/StartHost/JoinTyped | delete |

cpp:121-124 switch becomes:
```cpp
	switch (Screen)
	{
	case ESurvivalMenuScreen::Credits: BuildCreditsScreen(Column); break;
	case ESurvivalMenuScreen::Load:    BuildLoadScreen(Column); break;
	default:                           BuildMainButtons(Column); break; // (the question about a new game lies over it)
	}
```
cpp:158-163:
```cpp
		AddFull(Root, MakeDialog(T("NewGameReplaceTitle"), T("NewGameReplaceBody"), T("StartNew"),
			FSimpleDelegate::CreateUObject(this, &USurvivalMainMenuWidget::StartNewGame),
			FSimpleDelegate::CreateUObject(this, &USurvivalMainMenuWidget::ShowScreen, ESurvivalMenuScreen::Main)));
```
cpp:235-236 (Continue, LoadGame, Settings, Credits, Quit stay):
```cpp
		{ "NewGame",  FSimpleDelegate::CreateUObject(this, &USurvivalMainMenuWidget::RequestNewGame), true, NAME_None },
		// the "JoinGame" row: deleted
```
cpp:2003-2029:
```cpp
void USurvivalMainMenuWidget::RequestNewGame()
{
	const USurvivalSaveSubsystem* Save = USurvivalSaveSubsystem::Get(this);
	if (Save && Save->HasSave())
	{
		ShowScreen(ESurvivalMenuScreen::NewGameConfirm);
		return;
	}
	StartNewGame();
}

void USurvivalMainMenuWidget::StartNewGame()
{
	if (USurvivalSaveSubsystem* Save = USurvivalSaveSubsystem::Get(this))
	{
		Save->ArchiveForNewGame();
	}
	if (USurvivalLoadingScreen* Loading = USurvivalLoadingScreen::Get(this))
	{
		Loading->PrepareForGameMap();
	}
	UGameplayStatics::OpenLevel(this, FName(USurvivalUISubsystem::GameMapPath));
}
```
cpp:2049 (ContinueGame) and cpp:1497 (RestartMission): `bHosted ? TEXT("listen?Continue") : TEXT("Continue")` -> `TEXT("Continue")`. An old hosted save then opens solo.

### bHosted, all of it
Remove the out-parameter and field: SaveSubsystem.h:36, 44, 51; .cpp:191-201 (199), 213-224 (221), 286, 347; SaveGame.h:304; GameMode.h:104; GameMode.cpp:413, 437. Callers in Screens.cpp: 210-220 (also `bSavedHosted`), 253-255, 282-284, 1333-1336, 1377-1380, 1480-1482, 2034-2036. New signatures: `PeekSave(FDateTime&)`, `PeekSlot(const TCHAR*, FDateTime&, FString&)`, `StartSession(UWorld*, bool bContinue)`. Old saves still load: a tagged property the class no longer has is skipped. No save version bump needed for this.

## 2. New game goes straight to the film as Eric

Order today: controller BeginPlay (no pawn, session not active) shows the select screen -> `GameMode::StartPlay` -> `Super::StartPlay`, story spawned, `StartSession`, `BeginStory`, `TryResumePlayer` per player. Continue already spawns there. New Game must take the same path.

Core/SurvivalGameMode.cpp:552-564, whole function:
```cpp
void ASurvivalGameMode::TryResumePlayer(APlayerController* PC)
{
	// One player, always Eric: a new game starts as him, a saved one carries on as him.
	if (PC && !PC->GetPawn() && TrySpawnSurvivor(PC, 0))
	{
		UE_LOG(LogTemp, Log, TEXT("SurvivalSave: %s plays Eric"), *PlayerKey(PC));
	}
}
```
(`SurvivalSave:` prefix kept; the old text "carries on as survivor" is changed: grep the QA scripts for it.) Optional rename `StartAsEric` (h:99-100). Comments: h:7-10, cpp:33, cpp:444.

What follows by itself: TrySpawnSurvivor (40-79, unchanged) -> Possess -> `OnSurvivorJoined(0, fresh)` -> clock set to StartHour day 1 -> `StartQuest(P_ERIC)` -> `film OPEN_1` -> LS_OPEN_Forest live. The film waits for the loading screen itself (UI/SurvivalFilm.cpp:242-249) and `RunFilm` needs only a pawn (SurvivalStory.cpp:2342-2349, 230 s allowed).
Comment to correct: SurvivalStory.cpp ~2168 "all through the survivor screen" -> "while the world loaded".

Player/SurvivalPlayerController.cpp:156-166:
```cpp
	if (IsLocalController())
	{
		// The title screen left the input on UI only (it lives on the viewport, so it outlasts the level change).
		SetMenuInput(false, nullptr);
	}
```
cpp:5828-5839 AcknowledgePossession:
```cpp
	Super::AcknowledgePossession(P);
	// Placed somewhere not streamed in yet: covered until the ground is there.
	if (P && IsLocalController())
	{
		if (USurvivalLoadingScreen* Loading = USurvivalLoadingScreen::Get(this))
		{
			Loading->BeginArrival(P);
		}
	}
```
PostLogin 518-527: leave (no-op before the session is active).

Old saves:
- Saved as Mia (RememberPlayer = 1): loads as Eric. If he has no saved record in it he is "fresh": he gets the starter kit, and if Mia's prologue was still running P_ERIC starts beside it (OnSurvivorJoined). It does not crash, but such a save is not worth supporting; the story brief decides whether to refuse or migrate.

Must be tested once built: menu New Game (with and without a save) -> loading -> film -> Eric in the grass with working input and no cursor; day 1 at StartHour; chapter card; mission-start save 4 s after StartQuest now falls inside loading (its position must be Eric's start); Continue, Load, Restart Mission, death and respawn.

## 3. Character select: delete

- UI/SurvivalSelectStage.h/.cpp: delete both files. The 3D stage is spawned in code at z = 90000 (Screens.cpp:1667): there is no map for it.
- UI/SurvivalScreens.h:214-246 `USurvivalPictureButton` and 248-304 `USurvivalCharacterSelectWidget`; Screens.cpp:1514-2001: delete (PictureButton has no other user). Then remove includes that only this section used (render target, camera...): let the compiler tell.
- `UI/SurvivalMenuSurvivor.*` STAYS: Eric and Mia by the fire in Map_MainMenu. Its `bStageLight` / RosterIndex support for the stage may stay; fix comments naming the select stage.
- Core/SurvivalRoster.* STAYS (0 = Eric, 1 = Mia are save keys). Fix the comment about the select screen's order.
- PlayerController.h: 10 (forward), 19 and 29 (`ServerSelectCharacter`), 211-212 Show/HideCharacterSelect, 216 CharacterSelect, 387 DevBrowsed: remove; comments 140, 346.
- PlayerController.cpp: delete 237-240, 325-334, 5811-5826, 5841-5867. Drop the `CharacterSelect` test from the conditions at 310 (function goes anyway), 368, 398, 404, 5876, 5951, 6174, 7333.
- World/SurvivalMusicSubsystem.h: 16 `Select`, 66 SetCharacterSelect, 125 bSelectOpen; .cpp: 235, 254, 268, 301-304: remove. Track M2 has no user afterwards; suggestion: `case ESurvivalMood::Loading: Add({ TEXT("M3"), TEXT("M2") })`. Do not delete M2.

Assets only this used:
- `/Game/Survival/Audio/SW_Stinger_StartGame` (only PlayerController.cpp:5858): delete with the code. The film has its own sound. Mentioned in Docs/Audio_Design.md or Docs/Story/Opening_Cinematic.md: update there.
- `/Game/Survival/Audio/SW_UI_SurvivorPick`: no source file names it, already unused: delete.
- Assets the stage loaded are shared pack assets (MC_Core_Motion idles, FishermansCabin foliage, NS_Campfire_Med, SM_Campfire, SM_Log_laying, NS_Fireflies): leave.
- Delete assets through the editor (references checked there), not on disk.

## 4. Swap, player 2, played-as: Core/SurvivalGameMode

- cpp:674-698 + h:64-65 `SwapWithCompanion`: delete (Q / LB became Mia).
- cpp:700-715 + h:66-67 `HandCompanionTo`: delete (only the viewport client called it). Keep h:68 GetCompanion.
- cpp:717-792 + h:71-76 `PlayAs`, Story/SurvivalStory.cpp:1319-1325, the `playas` parse and `ESurvivalStepType::PlayAs`: delete together with the 8 quest lines (trap 1).
- PlayerController.h:340-343, cpp:308-323 SwapPartner / ServerSwapPartner: delete. cpp:6029 `Bind("Swap", ...)`: delete; just above it `bExecuteWhenPaused = Id != FName("Swap")` -> `= true`, comment "not the partner swap" out.
- UI/SurvivalKeys.cpp:35 row "Swap": delete (its settings row disappears by itself; an old saved binding is ignored). Q and LB become free.
- Leave: UpdateCompanion (its "one player" tests are always true), SetSurvivorTaken / TakenMask, PlayerKey ("Host" is the key in saves), Logout, RememberPlayer. `FindPlayerSurvivor` (SaveSubsystem.h:61, .cpp:1247) loses its only caller: remove.

## 5. Online

- Core/SurvivalSessions.h/.cpp: delete. Uses: Core/SurvivalGameState.cpp:2 and 20-24; PlayerController.cpp:127 and 7212-7217; Screens.cpp:2 and 1352-1362 (pause entry "InviteFriend").
- Game.Build.cs: remove lines `// Steam lobbies and invites (review M-01).`, `"OnlineSubsystem",`, `"OnlineSubsystemUtils",`, and `"EngineSettings",` (its only user is SurvivalViewportClient.cpp). Keep `CoreOnline`.
- Game.uproject: remove the four entries OnlineSubsystem, OnlineSubsystemUtils, OnlineSubsystemSteam, SteamSockets (trap 6).
- Config/DefaultEngine.ini: remove the comment "Playing together over Steam..." and `[OnlineSubsystem]`, `[Voice]`, `[OnlineSubsystemSteam]`, `[/Script/Engine.GameEngine]` (net drivers: the engine's own return), `[/Script/SteamSockets.SteamSocketsNetDriver]`; in `[ConsoleVariables]` remove the "A hosted game" comment and lines 150-151 `wp.Runtime.EnableServerStreaming=1`, `wp.Runtime.EnableServerStreamingOut=1`. KEEP `wp.Editor.IsStreamingGenerationLogAllowed=0` and its comment.
- Config/DefaultGame.ini:105-106 `[/Script/Engine.GameSession] MaxPlayers=2` -> remove both lines.
- `steam_appid.txt` (480) lies only beside packaged builds: not needed while there is no Steam.
- Nothing in the game opens a listen server after this; `?listen` typed at the console of a development build is not something a player reaches.

## 6. Split screen

- Delete UI/SurvivalViewportClient.h/.cpp; Config/DefaultEngine.ini:89 `GameViewportClientClassName=...`: delete the line (engine default returns). PlayerController.cpp:113 include. Under `[/Script/EngineSettings.GameMapsSettings]` add `bUseSplitscreen=False`.
  What goes with it: X on a pad joins player 2, 16:9 boxes, split quality, dev word `nosplitq`. Its InputKey / InputAxis only noted which device was used last and passed everything on, so player 1's pad keeps working.
- UI/SurvivalWidgets.cpp:209-218:
```cpp
	// Laid out at the window's full size.
	const double Aspect = Window.X / FMath::Max(Window.Y, 1.0);
	const FVector2D Size(Window.Y * Aspect, Window.Y);
```
- Settings: Screens.cpp:1081-1087 row "SplitScreen" delete; `bSplitSideBySide`: Screens.h:149, Screens.cpp:527, 636, UI/SurvivalUISubsystem.h:103-105, .cpp:264, 279 delete.
- "The second player has the pad" (`ControllerId > 0`, now always false):
  - UI/SurvivalFilm.cpp:82-84: `const FString Key = TEXT("Space / A");`
  - UI/SurvivalHUD.cpp:758-760: drop bPad, use `SurvivalKeys::Get(FName("Reload")).GetDisplayName(false)`.
  - Story/SurvivalStoryData.cpp:587-597: `return FText::FromString(SurvivalKeys::FillKeys(Text, false));` and drop the Player lookup.
  - Comments: UI/SurvivalKeys.h:47, UI/SurvivalPadCursor.h:10, 25. The pad cursor stays.

## 7. Pause and settings

- Pause (Screens.cpp 1278-1512): "InviteFriend" goes (section 5). Resume, Save, Restart Mission, Photo Mode, Settings, Main Menu, Quit stay. The NM_Standalone / GetAuthGameMode tests are always true: leave the code, fix the comments ("only the host...", 1319-1320, "solo only", 1341).
- PlayerController.cpp pause tests on NM_Standalone (5897, 5920, 5943, 5988, 6174, 7320, 7344): leave.
- Settings: only the split row and the Swap key row go. Comment UISubsystem.h:94 "host's setting".

## 8. Strings: UI/SurvivalStrings.inl

Delete: 10 JoinGame; 27-32 PlayTitle, PlaySubtitle, Solo, SoloDesc, Host, HostDesc; 34-38 Join block; 84-86 Split*; 146 HelpSplitScreen; 155-162 the whole "Character select" block; 167 EricDesc, 170 MiaDesc, 171-172 EricBio, MiaBio (used only by the select screen); 221 SleepWaiting (with section 10); 335 Key_Swap; 684 InviteFriend; 685 JoinSteam; 761 MapSurvivor (no code uses it); 837 PromptRideAlong; 861-862 DialogueVote, DialogueVoteWaiting.
Keep: EricName, EricTrait, MiaName, MiaTrait (InventoryUI.cpp:475-476, SurvivalCharacter.cpp:630, PlayerController.cpp:6158). Check that no key is asked for by a name put together at run time: the only such ones are `<Id>Name/Trait/Desc/Bio`.
Change:
- 123 HelpTabControls: EN "The mouse, and every key on the keyboard and the joystick."; AR "الماوس وكل زر على لوحة المفاتيح ويد التحكم."
- 149 HelpDifficulty: drop the EN sentence "In a shared game the host's counts." and the Arabic "في اللعب الجماعي تُعتمد صعوبة المضيف."

## 9. Dev words: Player/SurvivalPlayerController.cpp

Step 0 (3630-3633 and 3663-3688). `arabic` / `english` stay; remove `selectnext`, `selectshot`, and replace the pick block:
```cpp
		// "pick" and "survivor=N" are still accepted from older test lines: Eric is always the one played.
		if (GetPawn() && DevStartTimer > 1.f)
		{
			if (DevStartCommands.Contains(TEXT("survivor=1")))
			{
				UE_LOG(LogTemp, Warning, TEXT("SurvivalDev: survivor=1 is gone, Eric is played"));
			}
			DevStartStep = 1;
			DevStartTimer = 0.f;
		}
		break;
```
The 1 s keeps the later words' timing as with "pick". So `pick survivor=0 storykeys quest=P_ERIC:68 ...` runs unchanged. Comment 843: "pick" no longer chooses.
- `storykeys` 5411-5442: stays; remove only the Choice2 loop 5419-5429 (`storychoice2`). The film skip loop stays.
- `freeplay` 4758-4763: `Skips.Add(TEXT("P_ERIC"));`
- `menunew` / `menucontinue` 7249-7265: already solo, stay; correct the comment.
- Remove: `joinat=` 823-838 and its call 1963; `p2ride` 1137-1160 (`Before` may then be unused); `split=` 2163-2182; `swapat=` partner part 2185 and 2305-2312; second player in "storyhands" 5036-5049.
- Stay (Mia the companion): `together`, `partnergun`, `packat`, `hurtme`, `droploot`. 170 "first player on this PC" harmless.
- Tools/QA/DevRun/save1.sh:5-6 use `survivor=${SURV:-0}`: works; the SURV=1 case is retired. Tools/QA/make_regression_59.py: drop SOLO-02 (New game Mia), SPLIT-*, NET-*; reword SOLO-03; regenerate Docs/QA/Regression_5.9.xlsx.

## 10. Loading and waiting for others

- UI/SurvivalLoadingScreen.*: stays. Fix comments (h:31 "joining", mentions of the select screen). Editor dev runs skip the overlay unless the word `loading` is given, so there the film starts at once.
- Film skip, UI/SurvivalFilm.cpp:85-87 -> only the "Hold ... to skip" text; Skip() 392-409 -> after the log line just `Over();`; then remove `bSkipped` if unused. IsFilmHeardElsewhere / RefreshFilmMixes (PlayerController.cpp:7700-7727, SurvivalFilm.cpp:353-356, DialogueUI.cpp:176-177): harmless, leave.
- Sleep: World/SurvivalBed.cpp:172-199 and World/SurvivalHandCraftSeat.cpp:386-456 count only survivors with a player: alone always "everyone is down". Leave the logic; the `SleepWaiting` toasts (Bed 197, Seat 454) cannot show: remove toast and string. PassNight also heals Mia: good.
- Ending vote: alone, `PlayConversation` already sets `bVote = false` and Eric chooses, but UI/SurvivalDialogueUI.cpp:52-53 works out its own bVote from an empty chooser name, so a nameless player could read "Everyone votes" and wait for ever. Remove: DialogueUI.h:90-91; .cpp:52-54, 536 (`bVote ? T("DialogueVote") :`), 628 (`|| bVoted`), 635-641; SurvivalStory.cpp:389-399, 2272-2282 (keep the chooser search as `if (!Chooser)`), 2308, the vote text in 2313, 2527-2541, 2545-2590; h:250-251, 257. KEEP the "ended with no choice: it plays again" rule at 2617-2635, without DecideVote:
```cpp
	if (IsVoteConversation(WaitingConversation)) // rename: IsEndingChoice
	{
		... const bool bChosen = ...;
		if (!bChosen) { /* the existing "it plays again" branch */ }
	}
```
- Map, UI/SurvivalMapUI.cpp:992-1034: dots for other players (never shown now; Mia has no PlayerState). Turn them into Mia's dot, which the player gains from:
```cpp
	// Mia, when she walks along.
	const ASurvivalGameMode* Mode = World ? World->GetAuthGameMode<ASurvivalGameMode>() : nullptr;
	const APawn* Mia = Mode ? Mode->GetCompanion() : nullptr;
```
  one dot + one name `T("MiaName")` instead of the arrays OtherDots / OtherNames (h:140-141, cpp:106-107); needs `#include "Core/SurvivalGameMode.h"`. The smaller choice is to delete the block.
- Car, Vehicles/SurvivalVehicle.cpp:209-215: `if (Driver) { return SurvivalText(this, FName("PromptCarTaken")); }`.
- Story/SurvivalStoryProp.cpp: heavy gate's second-player crawl 564-573 and 703-707: remove or leave (cannot happen). 575-603 is Mia's part: stays. 606-628 props only Mia can use: they now need the companion there: for the story brief.
- SurvivalStory.cpp:225 SharesNight, ScopeFor 2666-2675: leave.
- Friendly fire: survivors' shots already ignore survivors (FirearmComponent.cpp:607, SurvivalArrow.cpp:99): leave, it protects Mia. Comments "the host's" difficulty: SurvivalCharacter.cpp:4054, 4075.
- Revive / downed player: does not exist (only Mia tending Eric, SurvivalCompanion.cpp:364-405): leave. Voice and text chat: none. Names over heads: none; only the map names above.

## 11. Order of work

1. Config + uproject + Build.cs + delete Sessions, ViewportClient, SelectStage + their uses (sections 1-3, 5, 6). Build.
2. Dev words, strings, vote, film, map, car (8-10). Build.
3. With the story brief: PlayAs, Swap, `playas`, `{Swap}` (4). Build.
4. Tests of section 2, plus `save1.sh` once, plus a pad.
5. Final check: `grep -rnE "Sessions|SelectStage|CharacterSelect|ViewportClient|bHosted|SplitSide|JoinSecond|SwapPartner|listen\?" Source Config` finds nothing of ours.

Build note: Game.uproject and Build.cs changed, so regenerate project files; delete no saves.

## 12. Docs naming co-op, split or online (docs brief)

Steam_Page, GDD, TDD, Master_Plan, Checklist, Marketing, Press_Kit, QA_Playtest_Plan, Launch_Checklist, Privacy_EULA, Demo_Design, Trailer_Script, UI_UX_Design, Online_Test_M02 (whole file obsolete), Audio_Design (stinger, M2), Story/Opening_Cinematic, Story/Prologue_Build_Plans, Story/Prologue_Survival_Chain; comments in Quests.txt 33, 60-68, 687-689; skill .claude/skills/ue-multiplayer-coop.
