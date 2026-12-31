# The broken bridge (first short): brief, script, storyboard

| | |
|---|---|
| Date | 2026-12-07 |
| Goal (one) | awareness (the first post: show the game moves and is real) |
| Metric | completion % + rewatches (loop) |
| Platform(s) | TikTok · YouTube Shorts · Instagram Reels (same file) |
| Ratio / size | 9:16 1080×1920, 30 fps, H.264/AAC |
| Length | ~25 s |
| Pillar | ③ Survival action (traversal) |
| Music | own track `G6_Three_Minutes_Of_Air` (made for the game with Eleven Music: say so in the caption) + `RuinsWind` under it |
| Status | made 2026-12-07: Saved/Video/Short_01_Bridge.mp4 (24.6 s, -14 LUFS), not posted yet |

## Hook options
1. Frame 1: she stands at the broken edge, the river 11 m down, the other half 12 m away. "الجسر انقطع." / "The bridge is gone." (problem → the viewer waits for the answer)
2. Frame 1: mid-crossing, hanging over the river, then a cut back. "لا تنظر للأسفل." / "Don't look down."
3. Frame 1: the hook in the air. "رمية واحدة." / "One throw."

**Chosen: 1.** A clear problem in frame one, answered in the next 2 s, and the last frame (on the far side looking back) loops to it.

## Capture
Real gameplay only, in the editor (PIE), the survivor driven by dev words (the same keys a player presses), recorded frame by
frame with the dev word `rec=30 recfrom= recto=` (2026-12-07, SurvivalPlayerController: game time slowed each frame so every
frame is 1/30 s; frames in Saved/Video/<shot>/). Survivor: Mia.
No HUD. Third-person camera (what the player sees).

## Script + storyboard
| # | Time | Shot | What we see | Camera | On-screen text (AR / EN) | Sound | Capture |
|---|---|---|---|---|---|---|---|
| 1 | 0–2 s | MS from behind | her at the broken edge, the gap, the far half | still | الجسر انقطع. / The bridge is gone. | wind + river, music starts low | shotA frames from 2 s |
| 2 | 2–4.5 s | MS | the throw: the hook behind her head, it flies, the rope goes tight | still | عندي خطّاف. / I have a hook. | swoosh, metal clank | shotA, E at 4 s |
| 3 | 4.5–13 s | MS following | hand over hand along the rope over the river (×2 speed) | follows | يدًا بعد يد… / Hand over hand… | music builds | shotA, W held |
| 4 | 13–16 s | MS | the far edge: she grabs it and pulls up onto the deck | follows | وصلت. / Made it. | beat | shotA end |
| 5 | 16–22 s | LS | a water tower: up the 23 m ladder (×2), over the rim onto the roof | follows | — | music lifts | shotB, Hank's tower (flags=haven_gate) |
| 6 | 22–25 s | end card over the last frame | Second Breath / النَّفَس الثاني · "تابع الرحلة / Follow the journey" | hold | title AR + EN | music out | — |

Words on screen: ~15 (budget 25 s ≈ 50).
CTA: follow (no Steam page yet: Steam account Feb 2027).

## Captions
- **TikTok:** الجسر انقطع… وعندي خطّاف. لعبة نجاة عربية الحوار بعالم أمريكي مدمّر. شنو كنت تسوي؟ #SecondBreath #النفس_الثاني #indiegame
- **Shorts:** The bridge is gone. I have a hook. | Second Breath / النَّفَس الثاني #Shorts #SecondBreath
- **Reels:** The bridge is gone — one throw, hand over hand. → Survival in a ruined America, full Arabic dialogue. → Follow the journey. #SecondBreath #النفس_الثاني #gamedev
- Every caption: "Gameplay captured in the game's editor; music made for the game with AI (Eleven Music)."

## Cover
The frame of her hanging mid-river; words: «الجسر انقطع» / "THE BRIDGE IS GONE".

## How it was made (repeatable)
1. Frames: dev word `rec=30 recfrom=S recto=S` in `Saved/SurvivalDevStart.txt` (time dilation per frame, one PNG per frame into `Saved/DevShots/Rec`, ~38.8 frames per game second, ~1.3 s real per frame). Shot A = bridge (`goto=880,2457.5,12.6`, E at 4 s, W from 6.5 s), shot B = Hank's tower (`flags=haven_gate goto=3323.81,3351.6`, `keyseq=W:12:1.8,SpaceBar:14:0.1,W:16:19`). Move each folder to `Saved/Video/shotA_bridge`, `shotB_tower`.
2. Text: `Saved/Video/subs.ass` (Arial Bold, AR above EN, MarginV 560; each Arabic line ends with U+200F so the full stop sits on the left).
3. `bash Tools/Video/make_short_bridge.sh` → crops, speeds (bridge rope x2, tower x4), end card, music + wind, loudnorm.

## v2 (2026-12-16 re-shoot)
- New cut: `Saved/Video/Short_01_Bridge_v2.mp4` (21 s, 1080x1920, 30 fps, H.264 + AAC 48 kHz, -14 LUFS, bt709). Mia is the MetaHuman now, with the real hook throw and the Blender rope and ladder clips.
- Capture: `py -3 Tools/Video/capture_short_bridge.py A|B|both` (A: `purifier=on give=GrapplingHook`, E throws the hook; B: 1.5 m in front of Hank's tower ladder, faceyaw -120, W held 36 s). Frames go to Saved/Video/shotA_bridge2 / shotB_tower2.
- Edit: `py -3 Tools/Video/make_short_bridge_v2.py`. Each segment's crop is shifted onto Mia. The throw plays at 0.35x with a punch-in. The ladder runs at x3 with tmix blur. The captions sit in the sky at the top (\an8 pos 540,330), with 6 lines: + "لا تنظر للأسفل. / Don't look down." and "والآن… للأعلى. / Now… up.". The end card is 2.5 s with a slow push-in.
- A 4-lens review (animation / retention / text / tech, plus a refute pass) found 22 real points. The cheap ones are fixed in the script. Fixed in the game on 2026-12-16, then re-shot:
  - **Ladder hands.** On grabbing, her hands reached past the rails: the left went 28 cm out against a 24 cm inner rail, so it gripped air. Now the game measures the ladder's real rungs when she grabs it, puts her on its middle, and an arm IK keeps each palm 5 cm inside the rail. While climbing, the hands sit at about 17.6 cm, on the rungs.
  - **Pull-up.** The pull-up now takes 2.3 s instead of 1.6 s, so the rise out of the hang lasts about 1 s and no longer pops.
  - **Rope legs.** On the rope (AS_RopeHang/AS_RopeMove, Blender) the knees bend, the feet hang behind and the toes point down, so she no longer looks like she is wading.

Still open: the end card does not loop back to the first shot; for sharpness, record at 3840x2160.
