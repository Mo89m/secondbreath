# Swimming and diving: brief for the C++ (2026-12-23)

Paths are under `Source/Game/`. "MC" = Player/SurvivalMovementComponent.cpp, "Char" = Player/SurvivalCharacter.cpp.
Status words: [read] = seen in the code; [measured] = computed from the heightmap; [guess] = not checked, look in game.
Nothing here was built or run. Char is being edited by others: find by function name when a line has moved.
**[R2] = changed or added in the second reading (2026-12-23), against the code and the engine source
(C:/Users/moham/Epic Games/UE_5.9). First version: swim_brief_r1.md beside this file.**

### [R2] What the second reading changed
1. **The game is single player now** (owner, 2026-12-23: no online, no co-op, no split screen; Eric is played, Mia is an NPC). The co-op
   rules and the net run are dropped (section 11). So short timers in the movement component are allowed, and they are needed.
2. **The new clips exist** (AS_SwimCrawl, SwimBreast, SwimTread, SwimIn, SwimOut, DiveDown, SwimUnder, UnderIdle, SurfaceUp, DiveIn; fbx in
   Assets_Source/Anim, not imported yet) with their rules in **Tools/Anim/swimming_points.json: read it first**. They fix the
   heights, depths and speeds; sections 4 and 6 are rewritten to fit them.
3. Errors in the first version that would have shown in the game:
   - Pressing only C or Space would have **turned him to face world +X** (yaw of a vertical acceleration is 0). Section 3.
   - "Rises slowly by itself" **would never have happened**: the engine's braking stops anything under 10 cm/s each tick. 4.4.
   - The dive line of 70 cm **cannot be used in the river** with the real clip (the legs would go into the bed). Now 52. 4.4.
   - The capsule jumps up to 47 cm when he stands: **one-frame pop** of the body (tick order) and a pop in first person. 4.3, 6.
   - Standing room test against a slope or a rock always failed (capsule 2 cm over the point under its middle). 4.3.
   - Two-handed loads were dropped at the river (wood lost, quests changed) and small things had no rule. Now he wades with a load and
     swims with the small thing hidden at his belt. 4.1 and section 6.
   - Mia would have been teleported down to him after 12 s when he dives deeper than 14 m. Section 9.

## 0. Why he walks (the cause)

MC:271 `const float SwimDepth = SwimFloat + Half + 20.f;` = 40 + 88 + 20 = **148 cm**, and the river is **121 cm** deep
almost everywhere (max 123). So he can never swim in the river: he wades it with the water at his chest.
It swims only in the sea. The way out is MC:422 `< SwimFloat + Half + 5.f` = 133. The 88 is the standing capsule, which
is what must shrink. Diving is switched off on purpose at MC:403-404: `// Along the surface only (no diving)` /
`Acceleration.Z = 0.f;`.

## 1. Measured depths [measured: World_Heightmap_4081.r16 against World/SurvivalWaterData.inl, 1 m per pixel]

River (238,475 m2 wet, surface 908 cm upstream to 92 cm downstream):

| depth cm | 0-30 | 30-60 | 60-85 | 85-90 | 90-100 | 100-110 | 110-120 | 120-130 | over 130 |
|---|---|---|---|---|---|---|---|---|---|
| share % | 5.1 | 6.1 | 6.0 | 1.3 | 3.2 | 4.1 | 8.7 | 65.6 | 0 |

- **90-130 cm: 81.6 %. 100 cm or more: 78.4 %. Max 123.** Every one of the 278 tiles reaches 120.8-121.6 (flat bed).
- Wet width median 85 m (71-101); the part 100 cm deep or more: median 67 m. From the bank to 100 cm deep: 8 / 9 / 11 m
  (p10/50/90). Slope in the 70-130 band: median 0.4, p90 6.7 cm per metre.
- Mouth (heightmap x 3155-3620): the surface drops from ~92-98 to 0 in one step at x ~3155; there it is only 25-35 cm
  deep, 100 at x 3400, 154 at 3560, 421 at 3620, 1095 at 3680. A swimmer coming down must stand and wade there.
- Sea: median 17.7 m, max 19.8. From the shoreline to 85 / 100 / 148 / 300 / 600 cm deep: median 5 / 6 / 9 / 18 / 35 m.
- Sea grid (25 m cells) is ragged at the shore: 14,520 m2 of wet ground has no water data (4,052 m2 of it 100 cm or
  more deep): there he walks "dry" under the water sheet, then suddenly swims. Growing the sea mask by one cell covers
  all of it (0 m2 left).
- The real landscape can differ where later bakes changed it (roads, pads); GetDepthAt returns 0 on buried river.

Test spots, heightmap metres for `goto=X,Y` (yaw 90 = +Y, 0 = +X):

| place | wet | 85 or more | 100 or more |
|---|---|---|---|
| river x 1935 | y 2192-2276 | 2199-2269 | 2200-2268 |
| river x 1000 | y 2458-2537 | | 2468-2529 |
| river x 1500 | y 2378-2462 | | 2387-2452 |
| river x 2900 | y 2182-2273 | | 2190-2265 |

Sea at y 3000, going +X: shore 3652, 100 cm 3657, 165 cm 3661, 600 cm 3684 (data from 3650). At y 2600: 3633 / 3640 /
3644 / 3670. At y 3330: 3641 / 3649 / 3653 / 3680.

**So: the river gives swimming and a skim under the surface. Real diving down is only in the sea.** A deep pool in the
river would need the landscape changed (a map bake): the owner's choice, not part of this work.

## 2. What exists [read]

### Movement (MC, .h)
- `CustomSwim = 1`, `CustomClimb = 2`; SwimSpeed 210, SwimSprintSpeed 330, SwimFloat 40, WadeSlowdown 0.45.
- MC:62-70 IsSprinting is ground only. 72-114 GetMaxSpeed: swim at 78-81, wading at ~101.
- MC:154 `bSwimJumpDown` keeps the Space press for the climb out; 181-185 clears crouch/prone wishes while swimming.
- MC:221 HalfHeight() = current scaled capsule. 232 BeginSwim. 247 OnMovementUpdated (enter tests). 290
  OnMovementModeChanged. 317 TryClimbOut. 354-432 PhysCustom (swim). 1267-1330 FSavedMove_Survival.
- Flags: Custom_0 sprint, Custom_1 prone, Custom_2 cover fast. Custom_3 (0x80) is free; not needed by this design.

### Water (World/SurvivalWater.cpp)
- GetSurfaceAt 92 (rain pool, river tiles, sea z 0; only map "...Map_World"), GetWaterAround 126, GetDepthAt 154 (several
  line traces per call). 141-149: a point more than 300 cm under the surface with **anything** above it (pier, wreck,
  rock) returns false = "not in water".

### Body and animation
- Char:1816-1907 UpdateSwimPose: sound, hides HeldMesh, lift. 1876 `TargetLift = Clamp(SwimLift + (Surface - 15.f - Pelvis),
  0, 160)`; 1883 climb-out bottom from the capsule half; 1905 sets the mesh's relative location.
- Player/SurvivalAnimInstance.cpp:1313-1384 picks clips: climb-out scrub, over 40 cm/s Swim_Swimming_Skinned (native 210),
  else Swim_Treading_Water_Skinned, AS_SwimTired under 20 stamina. `Speed` is 2D (805): straight up/down reads as idle.
  2665-2698 ApplySwimPelvis pins the pelvis and turns it -90 about X. 1044 drowned death pose.
- [R2] No longer needed (the new Blender clips replace them). Clips on disk, unused: Content/Animations/Traversal/Platformer/
  Dive_Forward_A_Anim, Dive_Downward_A/B/C_Anim, Dive_Upward_A/B/C_Anim; Survival/.../Swim_Swimming_To_Edge_Skinned.

### Camera, look, sound
- Third person boom (Char:754-786) hangs on the capsule centre, collision on, no idea of water. First person follows the
  head bone (1909-1937). No underwater post, fog or sound anywhere.
- Water sheet: SM_RiverWater, no collision, Brushify ocean material, translucent; probably invisible from below [guess].

### Every other IsSwimming use
- Blocked in water: Char 1487 stance, 1534 use item, 3350/3525 primary, 4971 kick, 5167 dodge key, 5401/5434 throw, 7194 bow;
  SurvivalCharacterBottle.cpp 60/179/232/385; World/SurvivalHandCraft.cpp:1135; PlayerController 6484 (talk).
- **Bug: Char:5146 Input_DodgeTap and 5206 ServerDodge_Implementation have no swim test**: double-tapping W/A/S/D in the
  water plays a dodge roll.
- Char:1994 drops only a Carcass when swimming; panel, log, stones stay in his arms, unseen.
- Stats (Player/SurvivalStatsComponent.cpp): 79-91 stamina, 122 `bDrowning = IsSwimming() && bExhausted`, 136 cause.
- HUD (UI/SurvivalHUD.cpp): rows 190-195, AirRow 675-684 (shown only when needed: the pattern to copy), warning 520-539,
  death text 598 "DiedDrown" (UI/SurvivalStrings.inl:258, "too tired to swim").

### Others
- Player/SurvivalCompanion.cpp: walks the navmesh on the bed; no water logic. 84-106 PlaceBeside, 519 teleport (over
  4500, or over 1400 for 12 s) then HoldUntilFloor (Char:6608), which waits for a floor within 150 cm: **beside a swimmer
  in deep sea she hangs in MOVE_None for ever**.
- Enemies/SurvivalZombie.cpp (and animals): no water logic, walk the river bed and the sea bottom.
- Vehicles: SurvivalRide.cpp 511-558 FloatOnWater; SurvivalVehicle.cpp 268-283 Enter works from the water; 378-422
  FindExitSpot puts him at Surface - 30 over deep water.
- UI/SurvivalLoadingScreen.cpp:496 `bGround = ... IsMovingOnGround()`: **a load while swimming keeps the loading screen up
  until its 180 s limit.**
- Core/SurvivalSaveSubsystem.cpp:1115 saves GetActorTransform; Core/SurvivalGameMode.cpp:139-149 spawns there + 10 cm.
- Char:520-603 BeginPlay ground wait: more than Half+300 over the ground = 30 s wait, then **set on the sea bottom, walking**.
- Char:4121 HandleDied: DisableMovement; a drowned body hangs where it was.

## 3. The capsule: shrink about its centre

Swimming capsule: half = radius = 34 (a ball), **same centre, not moved by the resize**.
- The boom, first person camera and BaseTranslationOffset (-88) keep their meaning.
- In 121 cm: standing centre = Surface - 33; floating centre = Surface - 40. Ball bottom at Surface - 74: 47 cm clear of the bed at
  121, 26 at 100, 11 at 85.

```cpp
float StandHalf() const;   // class default capsule half * component scale (~88); never the current one
void  SetSwimCapsule(bool bSwim);  // idempotent, in place, tolerance 1 cm
bool  EndSwim(float Surface);      // section 4.3
void  LeaveWater();        // [R2] swimming -> MOVE_Falling (so the capsule is the standing one again); no-op otherwise
virtual bool ShouldRemainVertical() const override { return Super::ShouldRemainVertical() || IsSwimmingInWater(); }
virtual FRotator ComputeOrientToMovementRotation(const FRotator& Cur, float Dt, FRotator& Delta) const override; // [R2]
virtual float GetMaxAcceleration() const override;   // [R2] swimming 450, else Super
```

- **ShouldRemainVertical must be overridden** (engine 6643-6647: true only on ground / falling), else the actor pitches in a dive.
- **[R2] And ComputeOrientToMovementRotation too** (engine 6625-6641): it returns `Acceleration.GetSafeNormal().Rotation()`; for a push
  straight up or down the yaw of that is 0, so he would spin to face +X on C or Space alone. While swimming: if
  `Acceleration.SizeSquared2D() < 1` return Cur (AI: same test on RequestedVelocity), else Super.
- Turning: RotationRate 540 deg/s is for walking. In the water limit it in GetDeltaRotation (as prone does): 150 deg/s [R2].
- Call SetSwimCapsule at the **top** of OnMovementModeChanged (MC:290), before `Super::`: Super runs FindFloor and AdjustFloorHeight for
  MOVE_Walking and needs the standing size. This one place covers walking, falling, MOVE_None (death, vehicle), Flying.
- [R2] Growing in place in shallow water puts the capsule a little into the bed (121 cm: 7 cm; mouth step: ~6). Walking / falling push it
  out by themselves; for MOVE_None (death, HoldUntilFloor) nothing does: harmless for a body, handled for teleports below.
- Crouch: BeginSwim calls UnCrouch(false) **before** SetMovementMode (as now: while still on the ground it keeps the feet where they
  are). Still `IsCrouching()` after it (low roof): do not begin to swim. While swimming the engine cannot crouch (3256).

### What else reads the capsule [R2: the list was only complete for SurvivalCharacter.cpp]
**A. Movement, must change:** MC:263, 320, 371 HalfHeight() -> StandHalf(); 340-352 ClimbOutStand / ClimbOutHalf and its overlap ->
StandHalf(); Char:1883 climb-out Bottom -> `ActorZ + GetBaseTranslationOffset().Z`. MC:472, 661-1151 (climbing) run in their own mode: fine.

**B. Code that takes him out of the water and stands him somewhere** (reads the half height *before* the mode changes: he would be put 54
cm into the ground). Call `LeaveWater()` first at the top of each: SurvivalCompanion.cpp 75 (WaitAt), 102 (PlaceBeside), Char 6602
(travel) and 7432, HoldUntilFloor (Char:6608), World/SurvivalBed.cpp 82, SurvivalHookRope.cpp 420, SurvivalZipline.cpp 238,
Story/SurvivalStory.cpp 1595, SurvivalStoryProp.cpp 324, 625, 679, 1172, and the dev `goto=`. Char 531 / 550 run at spawn: the standing size.

**C. "Feet = ActorZ - half" that can run while swimming:** use one helper `GetFeetZ()` (standing or crouched half; swimming: standing).
Char 2178, 2200, 5650, 6623, 8545, 8657; Enemies/SurvivalZombie.cpp:1039 GroundUnder (the fence test before a bite);
SurvivalSaveSubsystem.cpp:826; UI/SurvivalHUD.cpp:2398.
**D. No change** (hand work on land, refused in water or never reached): Char 2354, 3437, 3891, 3968, 4225, 5779, 7677, 7921, 8470; all of
SurvivalCharacterBottle / House, Furniture, CropBed, RainPool, DryGrass, Vine, RubberPlant, AxeStump, HandCraft*. Put
`if (IsSwimming()) return` where a prompt still shows up in the water (run swimdrop and look).
**E. Hits:** bullets query ECC_Pawn objects, so the 68 cm ball is what they meet: legs hanging below it are not hit. Good enough.

## 4. When he swims and when he stands [R2: rewritten]

Constants (UPROPERTY, tune in game). The clips decide most of them:

| name | value | why |
|---|---|---|
| SwimStartDepth | 100 | SwimIn is made for 105 |
| SwimStandDepth | 85 | the crawl needs 85, breaststroke 75; SwimOut is made for 90 |
| TreadDepth | 135 | treading legs reach 135 down; under it his feet find the bottom, so he stands. (Was 165: nose under water when standing) |
| StandStillDepth | 130 | SwimOut works up to 130; the 5 cm between 130 and 135 is the hysteresis |
| SwimStartSpeed / SwimIdleSpeed | 60 / 25 | |
| SwimFloat | 40 | as now |
| UnderLine | 52 | centre this far under the surface = under water |
| BedClear | 62 | hips to bed when under (legs of SwimUnder go 53 below the hips) |

Two short clocks in the movement component: `SwimInLeft` (1.03 s, set by BeginSwim from standing) and `StandUpLeft` (0.9 s, set by EndSwim;
SwimOut is 1.5 s but may be cut from frame 27). While either runs no rule changes the mode again, so **the quickest possible
in-out-in is ~2 s, whatever the depth does**.

### 4.1 In, walking (replaces MC:271-281)
Feet depth >= 100 **and** a push (Acceleration.SizeSquared2D() > 1; for the AI GetLastUpdateRequestedVelocity(), which the engine sets
just before OnMovementUpdated: checked, 3121-3124) **and** 2D speed > 60 **and** StandUpLeft <= 0 **and** hands free (below) **and** not
exhausted **and** not aiming. Wading at 100 cm goes 112 cm/s at a walk, so he passes; aiming goes ~60: he keeps the gun over the water.
Depth >= 135: swims always, push or not, hands full or not.
- Capsule speed for the first 0.43 s of SwimIn: 110 (his feet still push on the bed at exactly that speed), then the swim speed.
- **Hands**: carrying a two-handed thing (`IsCarryingTwoHanded()`: log, stone, panel, tank, deer) he does **not** swim: he wades with
  it, water to the chest, as a man would; the river is nowhere over 123, so he can still carry wood across. Over 135 it goes from
  his hands (DropCarriedNow), with a HUD word from 115 on ("Too deep to carry this"). The deer is dropped as today only on swimming.
- Standing on a rock is right already (feet depth is used).
- Crouching or lying in water (today free of breath cost at 121 cm): in UpdateCharacterStateBeforeMovement on the ground, WadeDepth > 70
  clears bWantsToCrouch, > 25 clears prone; Input_CycleStance the same. (Prone sets bWantsToCrouch at MC:187: clear prone first.)

### 4.2 In, falling or jumping (replaces MC:282-287)
Depth >= 100 and `Middle.Z < Surface - SwimFloat + 30 + Max(0, -Velocity.Z * DeltaSeconds)`. [R2] The look-ahead is needed: in 121 cm
only 23 cm lie between that height and his feet on the bed; at 12 m/s one frame jumps over it and he lands as if on ground.
- BeginSwim: drop `Max(Velocity.Z * 0.25, -150)`. New: `Velocity.Z = Max(Velocity.Z * 0.6, -900)`; 4.4 slows it (stops after about
  Velocity / 2 cm: 3 m jump = 2.3 m down) and the bed clamp keeps him off the bottom in the river. From falling: no SwimIn clip.
- Damage: falls into water are free today at any height. Proposed: entry over 1800 cm/s (~16 m) into deep water, or over 1050 into
  less than 200 deep, hurts by the Landed formula x 0.45 (Char Landed).
- Less than 100 deep: Landed as today (x 0.45 over 60 cm of water).

### 4.3 Out, standing up (replaces MC:420-426)
Not while SwimInLeft > 0. Stand when any of:
- depth < 76: always (the ball touches the bed). [R2: missing before: a ridge he meets head-on held him afloat on it.]
- depth < 85 and depth 40 cm ahead (velocity direction) < 95. One rock does not stand him up.
- depth < 130, no push, 2D speed < 25, not under water: he let go; he puts his feet down.
- depth < 130 and exhausted: he stands up to breathe.

EndSwim:
- Ground by a trace under the centre. **Not walkable (over ~44 deg): keep swimming** (else he slides back in: in-out-in on a steep bank);
  Space climbs out there. The river banks are gentle (0.03 % over 20 deg in the 50-110 cm band): this is for rocks and walls.
- `Stand = (X, Y, GroundZ + StandHalf() + Lift)`, overlap with the standing capsule for **Lift = 2, 12, 25** as RoomOnTop does (MC:671).
  [R2: with 2 only, any slope over ~20 deg or a stone beside him counted as "no room".] No room at all (pier, boat): keep swimming.
- SetWorldLocation (no sweep), Velocity.Z = 0, SetMovementMode(MOVE_Walking) (resizes by itself), StandUpLeft = 0.9.
- While StandUpLeft runs: GetMaxSpeed goes to 0 over the first 0.5 s (SwimOut: feet stay put from frame 15) and stays 0 to its end, then
  wading speed. **Pushing on toward the bank, he stops half a second to get up.** If that feels slow in the hand, cut the clip
  at frame 20, do not slide the feet. In less than 70 cm (rock, 4.3 first rule): no clip, plain blend.
- **The jump of the capsule** (45 cm up at 85, 9 at 121) [R2]:
  - body: its height no longer hangs on the capsule (section 6), but the mesh offset must be set **in the same frame**. The engine makes the
    mesh tick after the movement (Character.cpp:156), but nothing orders the *character's* Tick, where UpdateSwimPose runs, against
    the movement. So call the height part from an override of USurvivalMovementComponent::TickComponent, after Super.
  - first person: SmoothedHeadLocal (UpdateFirstPersonCamera) is in actor space: subtract the same jump from its Z, else the view hops.
  - third person: subtract it from TPBoom->TargetOffset.Z and ease that back to 0 in 0.5 s.

**Would he flicker?** No: by depth, in at 100 and out at 85 is about 2 m of bank; on the flat bed (121) only pushing or letting go changes it;
the two clocks add ~2 s; at 130 / 135 the river never gets there and in the sea it is a ring 30 cm wide. Test swimband.

### 4.4 Swimming itself (replaces MC:403-418)
```cpp
const float Bed = Surface - LocalDepth;                       // GetDepthAt under the centre
const bool bUnder = Start.Z < Surface - UnderLine || Velocity.Z < -200.f;
const float Lift = Acceleration.Z / FMath::Max(1.f, GetMaxAcceleration());   // -1..1
const bool bDown = Lift < -0.35f && LocalDepth >= 116.f;      // UnderLine + BedClear + 2
if (!bUnder && !bDown)
{   // surface
    Acceleration.Z = 0; SavedZ = Velocity.Z; Velocity.Z = 0; CalcVelocity(DeltaTime, 1.f, false, 60.f);
    Velocity.Z = Clamp(FInterpTo(SavedZ, (Surface - SwimFloat - Start.Z) * 3, DeltaTime, 6), -260, 260);
}
else
{   // under water
    const float OldZ = Velocity.Z;
    CalcVelocity(DeltaTime, 1.f, true, 40.f);
    if (FMath::Abs(Lift) < 0.1f) Velocity.Z = FInterpTo(OldZ, bPushing ? 0.f : 35.f, DeltaTime, 2.f);   // drag, then he drifts up
    Velocity.Z = FMath::Max(Velocity.Z, -FMath::Max(0.f, Start.Z - (Bed + BedClear)) * 6.f);              // soft stop over the bed
    if (Start.Z < Bed + BedClear - 2.f) Velocity.Z = FMath::Max(Velocity.Z, 60.f);
    // never past the floating height: clamp to (Surface - SwimFloat - Start.Z) / DeltaTime when it would pass
}
```
- [R2] **The rise is written by hand** because `Velocity.Z += 60 * dt` after CalcVelocity does nothing: with no push the engine brakes
  with twice the friction (BrakingFrictionFactor 2) and sets any speed under 10 cm/s to zero, every tick.
- [R2] The numbers 1 / 60 / 40 (were 2 / 500 / 150) and GetMaxAcceleration 450 (walking has 1600): water carries him ~1 s after he stops
  pushing, and he needs ~0.4 s to gather speed. With the walking values he starts and stops like on ice skates with brakes.
- **River**: at 121 the lowest centre is Surface - 59: hips 59 under, legs just off the bed, head and back covered. 71 % of the river is
  116 or deeper: there he can duck under. Real depth only in the sea.
- Speeds [R2] (native speeds of the clips: breaststroke 80, crawl 135, under water 110; 210 / 330 was faster than an Olympic
  swimmer and would play the stroke 2.6 times too fast): SwimSpeed 120 (breaststroke), SwimSprintSpeed 180 (crawl), under 130, fast 170.
  Crossing the river: 67 m = 56 s, sprinting 37 s. If the owner finds it slow, raise it; over rate 1.5 the strokes look hurried.
- IsSwimSprinting and MC:427-431: use 3D speed and the real Z move when under. The deep test of IsSwimSprinting is SwimSpeed * 0.5.
- **Take the bob out of the capsule** (`Sin(SwimClock * 2.2f) * 3.f`, MC:408): the clips carry their own.
- The bed clamp needs LocalDepth from the same GetDepthAt as rule 4.3: one call per move, a second (look-ahead) only under 95.
- GetWaterAround false in mid-swim (MC:373): with 4.6 only a real edge. At the river mouth step (92 to 0 cm) he falls 0.9 m into
  ~30 cm of water: acceptable, look at it.

### 4.5 The dives (clips and movement together) [R2]
- **DiveDown** (from treading, C held, depth >= 200): 1.47 s, clip root on the surface. The capsule goes from -40 to -70 meanwhile (its hips end
  exactly 70 under), then speed 130 along 45 deg down, SwimUnder turned 45. Let go before frame 7 (head not under yet): back to treading.
- Less than 200 deep, or while swimming along: no clip; crossfade 0.3 s to SwimUnder, body pitch from the velocity.
- **SurfaceUp**: rising (Velocity.Z > 0) and 120 under: 0.93 s, ends treading; push the rise to 130 cm/s for it, else the
  body leaves the capsule behind. Swimming forward on the way up: crossfade to breaststroke instead.
- **DiveIn** (head first from a bank or pier): Space, running, on the first falling tick speed > 250 and depth 250 cm ahead >= 220. Else a plain
  jump, feet first. The movement is 4.2 in every case.

### 4.6 Water data
- FSurvivalWater::GetWaterAround / GetDepthAt: add `bool bAlreadyIn = false`; true skips the roof trace (141-149). Pass
  IsSwimmingInWater(). Without this, diving more than 3 m down under a pier, a wreck or a rock = "out of the water" = he falls.
  GetDepthAt calls GetWaterAround itself: pass it through.
- Tools/WorldGen/make_water_data.py: grow the sea mask by one cell, regenerate the .inl. Safe: ground over the surface gives
  depth 0. Changes FloatOnWater and bottle filling at the shore for the better.

## 5. Controls

| | keyboard | pad | today |
|---|---|---|---|
| down | hold C (StanceAction) | hold B | Input_CycleStance returns when swimming (Char:1487) |
| up | hold Space (JumpAction) | hold A | Space = climb out only |
| by looking | W while looking down / up | stick + look | movement uses yaw only (Char:1120) |

- **Everything goes through AddMovementInput with a Z**, so Acceleration.Z carries it. In a custom mode the engine does not flatten
  it (ConstrainInputAcceleration flattens only ground / falling), it is sent to the server and kept in the saved moves. No new
  flag or RPC. (bPressedJump cannot be used for "held": it is cleared after one move because JumpMaxHoldTime is 0.)
- Input_Move (Char ~1112-1131): `if (IsSwimming())` forward = full control rotation when under, or when pitch < -35 degrees at the surface;
  else yaw. The third person camera normally looks ~10-15 degrees down, so without that limit he would sink by himself.
- Held keys: bind StanceAction `Completed` as well (Char:1067 has only Started); two bools, bSwimDownHeld / bSwimUpHeld; in the
  local Tick while swimming `AddMovementInput(FVector::UpVector, bUp - bDown)`. Clear both on death and menu. At the surface with nothing
  but Space held Lift is up: the surface branch ignores it. [R2] For rule 4.3 "no push" is 2D input only **at the surface**.
- C pressed as he stands up must not crouch him: ignore CycleStance while StandUpLeft runs and for WadeDepth > 70 (4.1). [R2]
- [R2] Holding C on the bank and walking in: bSwimDownHeld must be set by the key's Started event even out of the water, or he ignores it;
  read the key state on BeginSwim (IsInputKeyDown) instead of trusting the event.
- Space near a bank: TryClimbOut stays first (bSwimJumpDown is the press only). Refuse it when the centre is more than 90 cm
  under. Jump out of the water: not proposed.
- Add a swim word to the key hints and to UI/SurvivalKeys.cpp ("C dive, Space up"), first time only.
- Input_DodgeTap and ServerDodge: add `IsSwimming()` to the return test.

## 6. The body [R2: rewritten for the new clips]

**Height.** The clips do not hang on the capsule's bottom. Mesh origin, relative to the capsule's middle:

| clip | rule | relative Z |
|---|---|---|
| walking and everything else | feet | GetBaseTranslationOffset().Z (-88) |
| SwimCrawl, SwimBreast, SwimTread, SwimIn, SwimOut, DiveDown, SurfaceUp | root = water surface | Surface - ActorZ (+40 when floating) |
| SwimUnder, UnderIdle, DiveIn | hips in the capsule's middle | +70 |
| AS_SwimTired, AS_SwimClimbOut (old, own rules) | as today | -88 ; GetClimbOutRootZ() - ActorZ |

- Offset = the sum over the pose layers of (its rule x its weight), **weights of the same frame**. So the pelvis feedback at Char:1868-1878
  (GetBoneLocation, SwimLift, FInterpTo 4) goes away entirely; no `SwimLift -=` trick is needed when he stands.
- The layers live in the anim proxy, which updates after the offset is set: one frame late with the weights. On 0.3 s blends the ranges
  differ by up to 160 cm, so that is up to ~9 cm for a frame. Better: add the offset **in the proxy** to the pelvis bone (as ApplySwimPelvis
  does) and leave the mesh component at -88. Then weights are exact and nothing else that writes the mesh location (crouch, ClimbMeshShift,
  UpdateSeatFit) can clash; the proxy needs only Surface - ActorZ (gathered in PreUpdate, after the movement: the mesh ticks after it).
  Then ActorZ jumps cancel by themselves and the "same frame" point of 4.3 is solved for the body. **Take this way.** Hands and head
  sockets follow the bones, so carried and worn things are right. Check the clothes' leader pose and the physics bounds
  (body 130 cm from the component's origin: raise the mesh's bounds scale if it is culled at the screen edge).
- [R2] The offset is in world cm: turn it into the mesh's space with ToComponent (survivors' meshes are not all scale 1; the eye code divides by
  1.8). Foot IK and the ik_ bones do not hang on the pelvis: no foot IK while a swim layer has weight.
- SwimIn / SwimOut in another depth: add the json's "other_depths" offset (SwimIn 105 - depth fading out, SwimOut 90 - depth fading in).
- **New EClipIds.** ApplySwimPelvis turns every layer with id SwimMove or SwimIdle by 90 deg (made for the Mixamo clips): the new clips
  must not use those ids. When they are in, the Mixamo clips and ApplySwimPelvis can go. AS_SwimTired has its own id: untouched.

**Which clip.** SwimIn (from walking) -> SwimBreast; sprint SwimCrawl; under 25-40 cm/s and depth >= 135 SwimTread (stamina < 20: SwimTired).
Under: SwimUnder over 40 cm/s **3D**, else UnderIdle, only when the bed is 105+ under the hips (else SwimUnder slowly). Crossfades 0.3 s.
- `Speed` at AnimInstance ~805 is 2D: use 3D while under. Set the rate with SetActiveRate from the native speeds (80 / 135 / 110).
- Pitch under water: from the velocity, clamp +-80, FInterpTo 5, 0 at the surface; turn about the hips (the pelvis bone in component
  space, axis CarryRightCS). In the json + = head down. Check the sign on Eric; Mia uses the same skeleton rules.
- Climb out at a pier: as today, with StandHalf(). At its end the mesh goes from the climb's root rule to -88 in one frame **with** the clip
  cut to standing in the same frame (its last pose has the feet on the deck, 145 over the root): blend 0 there, not 0.2.
- Death in the water: HandleDied calls DisableMovement first, so the `|| IsSwimming()` in the death choice (AnimInstance ~1044) is never
  true: someone shot while swimming dies as on land. Remember `bDiedInWater` before it. [R2, an old bug]
- Import: the ten fbx like the other Story clips, then look at every one in the game (feet on the bed in SwimIn / SwimOut).

**What he holds** [R2]: two-handed things: 4.1. One-handed things (bottle, fish, basket, coil, stick, torch): he swims; the thing is hidden while he is
in the water (SetActorHiddenInGame on Carried: "tied at his belt") and is back in his hand when he stands. **Not dropped**: the bottle is
in his hand from the start of the game, so dropping it, or not swimming with it, would spoil every swim. Today IsHandsOnWorld
hides only HeldMesh, not Carried, so without this the bottle floats beside a crawling hand. FetchLoot, prompts and the save read
IsHidden(): the save treats a borne thing by its bearer (SaveSubsystem:92), so it is safe there; run savetest with a bottle in the water.
A lit torch goes out. Guns and tools: put away as now, drawn again on the bank.

**Wading**: Footsteps_Water-001..011 in UpdateFootsteps (Char:2193) when WadeDepth > 10: today there is none.

## 7. Breath

- Stats, authority: `Breath` 0..MaxBreath 40 s, no replication [R2]. **Not "Air"**: that is the gas
  mask system.
- [R2] Head under: `IsSwimming()` and (centre more than 52 under while moving faster than 40 in 3D, or more than 75 under in any case: the idle
  pose is upright, its mouth 64 over the hips). DiveDown counts from frame 7. Or simply the head bone against the surface: allowed
  now (single player), but it flickers with the stroke: hold 0.3 s.
- Under: -1 per s, -1.6 swimming fast. Head out: full in 3.5 s. At 0: 12 health per s (dead in ~8 s from full).
- Death: cause Drown stays (pose 1044) with a second text, "DiedNoBreath" ("You drowned: out of breath"), so also remember which.
  Cause order at 136: breath before hunger.
- Rule 122 (`bExhausted` = 3 per s) stays only where depth >= 135 [R2]: in the river he can now swim, and must not drown of being tired in
  chest-deep water. When exhausted in less than 130 he stands (4.3) **and does not start again** until recovered
  (4.1 has the test; at 30 stamina, ExhaustedRecover). Mia is exempt from stamina and breath in the water [R2] (KeepAlive only heals her to 30).
- [R2] Stamina, with the slower speeds of 4.4: 67 m at 120 = 56 s x 1.5 = 84 of 100: too much. SwimStaminaPerSecond 0.7 (= 39), swim sprint
  4 per s (25 s = 45 m) in place of SprintStaminaPerSecond 10 (Stats:71: the character's IsSprinting covers swimming, so test IsSwimming first).
  The < 40 cm/s test there is 2D: 3D when under.
- HUD: BreathRow like AirRow, seen while under or not yet full; warning "WarnBreath" under 25 %; strings in both languages.
- Sound (SurfaceUp gasps at frames 12-18): gasp on surfacing if Breath < 60 % (Human_Male_Breathing_Long-001..003); small breath otherwise. Mia does not dive, so she needs none [R2].
- Breath is not saved: a load starts with a full breath at the surface (section 10).

## 8. Under water: camera, look, sound (by the CAMERA, not the body)

`bCamUnder = GetSurfaceAt(cam XY) && CamZ < Surface - 2 (out at +2)` in the character's Tick, only for local control; the body
under and the camera over (third person at the surface) must stay clear, and the other way round.
- Look: set it on the player's own FPCamera / TPCamera PostProcessSettings + PostProcessBlendWeight (pattern PlayerController
  6829-6847), blend 0.15 s. [R2: one player, one view: an unbound volume would do as well.] Blue-green tint, saturation 0.7, contrast 0.9, vignette 0.6, darker with depth (full at ~10 m), and near blur
  (DOF focus ~3 m) for short sight. [R2] Checked in the C++: nobody writes the
  post of FPCamera / TPCamera today (PhotoCamera and SceneCamera have their own), so it is free.
- If the tint is not enough: a post material with scene depth (new asset) [R2: or the height fog itself, now that there is one view].
- The surface from below: look first. If it is not drawn, add a second sheet with a two-sided underside material [guess].
- Third person: at the surface keep the camera >= 20 cm over the water (raise it, don't pull it in); when bUnder let it follow
  below. Never let it rest in the +-10 cm band. 
- [R2] **First person** follows the head bone (smoothed 14): in the crawl the mouth goes 18 cm under and the head rolls, so the view would dip
  through the surface on every stroke. While swimming use a fixed eye instead: 25 cm ahead of the actor's middle, at the surface
  Surface + 16 with a 2 cm bob (breaststroke mouth is 2-13 over the water), under water ActorZ + 5; blend in and out over 0.4 s. The
  look-down push (FirstPersonLookDownPush) off. The arms of the breaststroke then come into view by themselves.
- Sound: UnderwaterMix made like DreamMix (PlayerController.cpp:6350-6374, SC_Effects, low-pass 900, volume 0.35), push/pop with
  bCamUnder; music by SurvivalMusicSubsystem 429-437; add an Underwater loop to World/SurvivalAmbienceSubsystem.cpp Loops[] with
  Underwater_Loop-001..003 and multiply the other loops by 0.15. Stop SwimSound (Char:1845) while under.
- Splash in/out: Bucket_Water_Splash-001..010 small, Explosion_Water-001..003 at low volume for a big one [listen first].
- Bubbles: from the mouth every 2-4 s, a burst on entry, many at Breath 0; NS_Magic_Bubbles (Content/Mixed_Magic_VFX_Pack/VFX) or MI_Bubbles (RPGEnvironmentVFX, a material only)
  [guess: may look magical]. They must die at the surface.

## 9. The others

- **Mia (AI)**: goal in the water or she is in it: no MoveTo; each tick `AddMovementInput(dir to a point 200 cm beside him)`; she enters
  by 4.1 and leaves by 4.3 like anyone. She stays on the surface and waits over him while he dives; no breath drain.
  [R2] Her Tick order: do this **before** TendLeader, the fight, ShowTheWay and FetchLoot, which all call MoveNear (paths on the bed); the path
  code measures from her feet = the ball's bottom while swimming. StopMovement() once on entering. **LeadDistance is 3D** (Run / FarTime 12 s,
  Jump): while he swims use 2D, or she is teleported down to him in a deep dive. bWantsToSprint = Lead->IsSprinting() still works.
  Close to him she stops pushing: in the river she then stands, in the sea she treads: right. She faces where she pushes. At a bank higher
  than she can walk: her own TryClimbOut (public wrapper), else the teleport.
  PlaceBeside: LeaveWater() first (section 3 B). Over water of 100 or more: put her at Surface - SwimFloat, MOVE_Falling, **no HoldUntilFloor**. CheckFloorHold: water of
  that depth counts as a floor.
  If she carries a long thing with him: both wade with it (4.1).
- **Zombies**: do not swim. River (121): let them wade, speed x 0.5 over 60 cm (today full speed). Sea: refuse goals where depth > 150
  and stop at the edge. The attack test |dZ| < 160 (1269) is fine at the river: a swimmer there can be bitten; under water at the bed: also.
  Same for animals; deer at 150 stop.
- **Guards / NPC**: walk navmesh on the bed; unchanged.
- **Boats**: E from the water works. FindExitSpot (Vehicle:412): `Surface > Feet.Z + 120.f` is a hair's breadth in the river
  (120-123 deep in 66 % of it, less elsewhere) [R2: first version said "misses most"]: use depth >= 100 and centre at
  Surface - 40, then MOVE_Falling. Its overlap uses capsule 40/90 = 180 high in 121: keep it over the bed or use the ball.
- [R2] ApplyVehicle sets MOVE_Walking on the way out, then SetVehicle puts him at the spot: Walking over deep water becomes falling and 4.2
  takes him: fine, but the capsule must not start in the bed. Entering from the water: DisableMovement gives the standing capsule; the
  proxy's swim offset must go to 0 at once when Vehicle is set. TryClimbOut also works at a boat's side if its hull blocks ECC_Pawn: it would
  stand him on the boat, not at the oars; let E win there.
- **Dead**: drowned or shot in the water: body sinks 25 cm/s to the bed (server moves the actor), loot bag there. In the sea at 18 m the
  bag is out of reach on 40 s of breath (160 cm/s x 40 = 64 m both ways: just possible): suggest the bag floats.
- Rain pool (36 cm): stays wading, never swims. Bottle filling: only standing; at 100 or more he can now start to swim when pushing,
  but he fills standing still, so it works. Story: only MovementMode != None is asked (SurvivalStory.cpp:486).

## 10. Save and load

- Save (1115), when swimming: Z = Surface - SwimFloat always (never under); if depth < 130 the standing height [R2]. SpawnActor then spawns the standing
  capsule at a floating height (AdjustIfPossible moves it if it touches): over 135 it begins the swim on the next falling tick.
- SurvivalGameMode 139-149: no change (+10 cm).
- Char BeginPlay ground wait: if `GetDepthAt >= 100` at the spot and the ground has streamed in, release at once with MOVE_Falling
  (the next tick begins the swim); without this he waits 30 s and wakes on the sea bottom.
  [R2] Only where the ground under the sea is more than 388 cm below him (that is when the wait starts); in between Possess starts him
  walking or falling and 4.2 does it. The trace there is ECC_Visibility from 200 over him: standing under a pier it can hit the pier; harmless.
- LoadingScreen 496: `IsMovingOnGround() || IsSwimmingInWater()`.
- Dead in the water / return place: respawn as today.

## 11. Co-op [R2: not needed any more]

The owner decided on 2026-12-23: single player only, only Eric is played, Mia is an NPC. No client, no split screen, no net test. What this
frees: clocks in the movement component (4.1-4.3), reading bones for the breath, one global sound mix, one global fog.
Keep the existing HasAuthority pattern; do not add replication for new values. If co-op ever comes back, these would jitter on a client and
must go into FSavedMove_Survival: SwimInLeft, StandUpLeft, ClimbOutLeft / ClimbOutStand, WadeDepth in GetMaxSpeed, exhaustion (it lags);
the held C / Space already travel in Acceleration.Z.

## 12. Dev words (each proves one thing)

New file Player/SurvivalDevSwim.cpp, `void TickDevSwimTest()`; declare at SurvivalPlayerController.h:~357 beside TickDevFrictionTest, call
at SurvivalPlayerController.cpp:~3274. Pattern: SurvivalDevMap.cpp. Every 0.25 s log one line: mode, depth, surface - centre, capsule half,
surface - pelvis bone, surface - head bone, speed, breath, health. Ends with `SurvivalDev: swimtest done ok=N bad=N`.
Run: `Tools/QA/DevRun/run2.sh <log> <max s> "<words>" "swimtest done"`.

| word | does | pass |
|---|---|---|
| swimin | goto=1935,2190, push +Y to the far bank | exactly 1 in at 100-108 cm, 1 out under 85; breaststroke hips 19-21 under the surface; half 34 in, 88 out; **largest pelvis step between two frames < 8 cm** [R2] |
| swimstand | in 121 cm: let go; push again; 5 times | stands within 2 s, swims again within 1.5 s; standing 5 s = no change |
| swimband | walk along the bank in the 80-105 band for 60 s | mode changes <= 4; none within 0.9 s of another |
| swimsea | goto=3650,3000 yaw 0, 20 s out and back | 1 in, 1 out; treads at rest past 135, stands at rest under 130 |
| swimdive | sea at 3690,3000: C 6 s, still 5 s, Space | goes under 300; **yaw does not change while only C or Space is held**; rises by itself at ~35 cm/s; ends at Surface - 40; mode never leaves swim |
| swimskim | river at x 1935 y 2235, C + W 5 s | centre 55-60 under; foot bones never under the bed; comes up [R2] |
| swimbreath | stay under | 40 s +-1 to 0, dead ~8 s later, text "out of breath"; second run: up at 30 s, full in 3.5 s |
| swimfall | drop from 3 / 10 / 20 m into sea and river | depth reached; health; no bounce |
| swimclimb | pierbox, Space at it, then under it | up on the box; under a low box: does not stand, does not flicker |
| swimdrop | log / panel / bottle in hand, walk in; then the sea | river: wades across still holding log and panel; bottle: swims, hidden, back in hand on the bank; sea over 135: log dropped; dodge double-tap plays nothing [R2] |
| swimmia | cross the river and 40 m of sea with Mia; dive to 15 m for 20 s | she is never MOVE_None; within 600 (2D) after 10 s; not teleported during the dive [R2] |
| swimsave / swimread | save in the sea, under water, load | on the surface, swimming, loading screen gone < 20 s after streaming |
| swimcam | shots 1st/3rd person at -10, 0, +10, 300 under; first person: log the eye's Z while swimming in, along and out | tint only when the eye is under; no eye step > 6 cm per frame [R2] |

Run again after it: climbing test words, crouch / prone, cover, bottletest, fishing test, boat, and the save tests.

## 13. Order of work [R2]

1. Import the ten clips. Capsule, the three overrides, 4.1-4.3, surface part of 4.4, body offset in the proxy, SwimIn / Breast / Crawl / Tread /
   SwimOut, hands, dodge bug, crouch in water, first person eye. Tests swimin / stand / band / drop / climb. **This answers "he
   walks in place of swimming" and "going in and out like in reality".**
2. LeaveWater at the teleports, loading screen, save, ground wait, boats, Mia.
3. Diving: input, 4.4 under water, 4.5, breath, HUD.
4. Camera, look, sound, splash, bubbles.
5. Sea data, zombies, death in the water.
Start after the fishing work is in: it edits Character, Companion, AnimInstance, HUD, HandCraft and Save.

## 14. Risks [R2]

1. **Depth of the river** (max 123): he swims and can duck just under the surface; real diving only in the sea. The owner may expect more: say it
   early. A deep pool in the river = a landscape change and a bake.
2. **Clips**: not imported and not seen in the game; they were made today and may still change. Heights in the json are measured on Eric:
   Mia is not measured (her hips may sit a few cm off). Read swimming_points.json again on the day.
3. **Body offset in the pelvis bone**: clothes, hair, held things and bounds must follow; not proven. Fallback: the mesh component's
   offset set from the movement's tick, with a one-frame error of up to ~9 cm in the blends.
4. Standing up costs ~0.9 s at the bank; it may feel heavy in the hand.
5. Slower swimming (120 / 180, was 210 / 330) is real but the river takes ~1 minute: the owner should try it.
6. A missed "stand him up" place (section 3 B) puts him or Mia 54 cm into the ground, only when it is called while swimming.
7. Third person camera at the waterline and the unseen underside of the water sheet: not known until seen in the game.
8. Under water the crossing cost, enemies and quests: he cannot shoot while swimming; bridges matter more. Carried wood still
   crosses, because he wades with it.
9. Depths are from the heightmap of 24 November; the standing capsule 34/88 is the engine default (not found overridden by name in the
   survivor blueprints): log both in the first run.
