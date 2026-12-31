# Combat animation systems map (2026-12-16, read-only audit)

> **Old (note of 2026-12-26):** an audit of the 5.8 code of 16 December. Content folders moved on 19-20 December and much of the queue was built since, so paths and "missing" lists may be out of date. The game is now single player as Eric (Mia is an AI companion), and there is no gun before Walter's pistol in JM1: see `Story/01_Canon.md`.

Input for the Blender combat queue (gun carry, reload, casings, bow/quiver, cover, takedowns).

## gun-carry
GUN-CARRY: how guns are held today (read-only audit)

Short answer: there is no anim graph and no Anim Blueprint. Everything runs in a native C++ proxy, `FSurvivalAnimInstanceProxy`, in Source/Game/Player/SurvivalAnimInstance.h/.cpp. Gun locomotion is Lyra's MM_/MF_ Rifle and Pistol clips, played straight onto the MetaHuman skeleton through compatible skeletons (no runtime retarget). The gun mesh is placed in code: its grip point goes into the right palm and the barrel points along the actor's yaw plus the aim pitch. The left hand is put on the fore-end by a two-bone IK that the game code does itself, and only for long guns. There is no sprint pose with a gun. The AS_Carry* poses are for melee weapons and tools only.

1. Skeleton and retarget setup
- Bodies: BP_Survivor_Eric / BP_Survivor_Mia (Content/Survival/Characters/), using metahuman_base_skel (Content/MetaHumans/Common/Female/Medium/NormalWeight/Body/metahuman_base_skel).
- Lyra clips play directly. Lyra's SK_Mannequin was added to the CompatibleSkeletons of metahuman_base_skel ("bake compatskel", per the memory notes survival-metahuman.md and survival-firearms.md). Bones are matched by name, with no IK Retargeter at runtime. RTG_Mannequin / IK_Mannequin exist in Content/Characters/Shared/Mannequin/Rig/ but the code never uses them.
- Lyra clips are loaded with `LoadLyraAnim()` (SurvivalAnimInstance.cpp:36), path root `/Game/Characters/Shared/Mannequin/Animations/` plus `Locomotion/{Rifle,Pistol,Shotgun}/` or `Actions/`.
- Blender clips are in `/Game/Survival/Animations/Story/` (AS_Carry*, AS_Draw*/AS_Stow*, AS_Prone*, AS_CoverLow*, AS_HandFist, AS_BowDraw). They are made by Tools/Anim/make_story_anims.py: carry_pose clips at ~1889-1913, weapons on the body at ~1112-1213, prone gun clips at 2057-2206.
- Finger references: Tools/Anim/export_grip_refs.py exports MM_Rifle_Idle_Hipfire and MM_Pistol_Idle_Hipfire to Assets_Source/Anim/Ref/*.fbx. Gun reload points come from Tools/Anim/set_gun_points.py (MagazinePoint / ActionPoint / LoadPoint for 31 guns).

2. Which clips play per gun and stance
`GunAnimsFor(Gun, bFemale)` at cpp:56 builds and caches one set per class:
- Rifle set: Rifle, SMG, Sniper, MachineGun.
- Pistol set: Pistol and Revolver, plus the bow's legs.
- Shotgun: only its idles (MM_Shotgun_Idle_Hipfire / MM_Shotgun_Idle_ADS), fire and reload are its own; it walks on the rifle footwork.
- Mia (bFemale) gets MF_ versions for idle, walk and jog where they exist. Crouch is always MM_. MF_Shotgun_Idle_Hipfire exists but is never used.

`UpdateGunLocomotion()` at cpp:140 picks the clip:

| Stance | Long guns | Pistols |
|---|---|---|
| Idle, hip | MM/MF_Rifle_Idle_Hipfire | MM/MF_Pistol_Idle_Hipfire |
| Idle, aiming or <1.2 s after a shot | *_Idle_ADS | *_Idle_ADS |
| Walk | *_Walk_{Fwd,Bwd,Left,Right}, rate = speed/170 | same |
| Above 260 cm/s | *_Jog_{dir}, rate = speed/380 | same |
| Crouch idle | MM_*_Crouch_Idle | MM_*_Crouch_Idle |
| Crouch walk | MM_*_Crouch_Walk_{dir}, rate = speed/120 | same |
| Prone still | AS_ProneRifle | AS_PronePistol |
| Prone crawl (70 cm/s) | AS_ProneRifleCrawl | AS_PronePistolCrawl |

The bow drops out of prone (cpp:149-173) and uses the old unarmed prone clips.

- Direction (F/B/L/R) is worked out at cpp:194-199. When not aiming, the body turns toward the way it moves (`UpdateGunFacing`, SurvivalCharacter.cpp:1558), so in practice it is always Fwd. Strafe clips only show while aiming or just after a shot.
- Speeds (SurvivalMovementComponent.cpp:21-22, .h:22; aim at cpp:86): walk 180, crouch 130, sprint 520, aiming 0.55 x 180 = 99 cm/s. So the jog clip only plays while sprinting, and then at about 1.37x speed.
- Aiming while moving or crouched: `AimUpperPose` (h:116, set at cpp:861-871) lays the standing *_Idle_ADS from the chest up over the walk/crouch legs. This happens in `ApplyUpper` (cpp:2068), using `UpperMask`: spine_02 and up at 1, spine_01 at 0.35, legs at 0.
- Lyra clips in Content but unused:
  - Start / Stop / Pivot clips
  - TurnLeft/Right 90/180 (turn in place)
  - Jog lean clips and BS_MM_Rifle_Jog_Leans
  - BS_MM_Rifle_Crouch_Walk
  - Crouch Entry/Exit
  - *_OverridePose
  - Jump Start/Apex/Fall/Land
  - IdleBreak clips
- AS_CoverLowRifle and AS_CoverLowPistol exist in Content but no code references them. Cover uses AS_CoverLow / AS_CoverMoveR/L for every case (cpp:1643-1645).
- Falling: gun locomotion is skipped (cpp:1660), so the unarmed jump/fall clips play with the gun in hand.
- Stance changes: the unarmed transition clips play whether or not a gun is held (cpp:1532-1585): MC_Core am_Stand_Idle_Trans_Crouch_01, AS_CrouchToProne, AS_ProneToCrouch, and AnimSet StandToProne / ProneToStand / CrouchToStand. There are no gun-specific transitions.

3. Layers in Evaluate order (cpp:1718-1785)
Base clips cross-faded (up to 4 layers), then:
1. `ApplyPelvisPin`, `ApplySwimPelvis`
2. `ApplyCarry` (melee/tools only)
3. `ApplyUpper`: ADS upper pose, bow pose, then the Upper one-shot. Fire is Lyra's additive MM_*_Fire, accumulated. Draw is AS_DrawBack / AS_DrawHolster (AS_ProneDraw* when prone). Reload is Lyra MM_*_Reload only for guns without reload points.
4. `ApplyAimPitch` (cpp:476): spine_03/04/05 turned evenly by aim pitch about the actor-right axis. Limits -70..70, prone -15..20.
5. `ApplyLeftHand` (cpp:241)
6. `ApplyGrip`
7. `ApplyFists`: AS_HandFist on both hands for strikes; the left hand also closes to 0.8 x LeftCloseWeight on a reload path.
8. `ApplyStabReach`

4. How the gun and the hands are placed
- Right hand: there is no IK. The clip's right arm stays as it is. `ASurvivalCharacter::UpdateHeldGrip()` (SurvivalCharacter.cpp:2619) sets HeldMesh's world transform so that `Item->GripPoint` sits at the `middle_metacarpal_r` socket. Its rotation is `MakeFromYZ(FRotator(aimPitch - GunLowerPitch, actorYaw, 0))`, built at cpp:2687-2700. The barrel is +Y.
  - So the gun ignores how the hand is turned and does not sway with the clip; only its position follows the palm.
  - Without a GripPoint it falls back to HeldOffset times palm (cpp:2702-2705).
  - Reloads with Lyra's clip freeze the gun relative to the hand (`GunGripRelative`).
  - Draw and stow blend between the body slot (`GetGearSlot`) and the hand (cpp:2636-2670).
- Left hand (long guns only): `ApplyLeftHand` uses `AnimationCore::SolveTwoBoneIK` on upperarm_l / lowerarm_l / hand_l. The target is the right palm plus `ForeEndOffset`, measured as the left palm to middle_metacarpal_l. The elbow pole is the clip's own elbow (cpp:284).
  - `ForeEndOffset` is recomputed every frame in PreUpdate (cpp:876-891) from `Item->ForeEndPoint - Item->GripPoint`, rotated by the same gun rotation. The fallback is 0.35 x MuzzleOffset.Y clamped 14..24 cm ahead, 3 cm down.
  - Weight (cpp:922-927) goes to 1 when all of these hold: aim pose is valid, the gun is a long gun, the hand is free (no reload, no upper clip other than Fire), and no action is playing. It eases in or out at 6/s.
  - Only the wrist position is solved. The hand's rotation and fingers stay as the Lyra clip has them; there is no fore-end grip pose for the left fingers.
  - The same IK drives the left-hand paths (`ELeftPath` Bolt / Revolver / Reload) built by `StartReloadPath` (cpp:381) and `LeftPathTarget` (cpp:294).
- Pistols: there is no left-hand IK (bLongGun is false). The two-hand pistol grip comes only from the Lyra clip, so on MetaHuman proportions the hands may not meet.
- GripPoint and ForeEndPoint values are per data asset in /Game/Survival/Items/Guns/DA_Item_Gun_*. They were tuned by hand in October (memory: ForeEndPoint x +6, y +3, z +2). Fields: SurvivalItemData.h:178-185.
- Firearms have no HoldAnim (it was cleared), so `ApplyGrip`'s right-finger closure does nothing for guns. The right fingers are Lyra's.

5. Sprinting with a gun
- Sprint is allowed unless aiming. Aiming caps speed at cpp:86.
- The body plays the Lyra Jog clip at about 1.37x.
- `GunLowerPitch` (SurvivalCharacter.cpp:2677-2681, header :148/:1016) tips the gun mesh 32 degrees down when sprinting, not aiming, and more than 1.2 s since a shot. The left-hand target follows, since `ForeEndOffset` uses `AimPitch - GetGunLowerPitch()` at cpp:883.
- The arms and torso pose do not change: the gun only turns about the right palm. There is no low-ready or high-port body pose and no one-handed run.

6. Crouch and prone
- Crouch: Lyra MM crouch idle and crouch walk by direction, with the ADS upper pose while aiming. Left-hand IK stays on.
- Prone: Blender clips AS_ProneRifle / AS_PronePistol and the two crawls. Prone draw and stow have their own clips. The aim pitch is limited. `bAimPose` stays on for prone guns, so left-hand IK is active there too.
- `ApplyCarry` is turned off when prone (cpp:745), but that only matters for melee.

7. Function list
SurvivalAnimInstance (all on `FSurvivalAnimInstanceProxy`):
- `PreUpdate` (cpp:652): the gun block is cpp:757-928.
- `UpdateGunLocomotion` (cpp:140)
- `GunAnimsFor` (cpp:56)
- `PlayUpper` (cpp:123)
- `PlayClip` (cpp:520), `SetActiveRate` (cpp:570), `ScrubClip` (cpp:578), `AdvanceLayers` (cpp:593)
- `Evaluate` (cpp:1718)
- `ApplyUpper` (cpp:2068), `ApplyAimPitch` (cpp:476), `ApplyLeftHand` (cpp:241)
- `LeftPathTarget` (cpp:294), `StartReloadPath` (cpp:381)
- `ApplyCarry` (cpp:1986), `CarryPoseFor` (cpp:1948, returns null for firearms)
- `ApplyGrip` (cpp:2026), `ApplyFists` (cpp:1879)
- Header: clip ids h:28-48, FGunAnims h:151, ForeEndOffset h:187, ELeftPath h:193.

SurvivalCharacter:
- `UpdateHeldGrip` (cpp:2619)
- `GetGunLowerPitch` (h:148)
- `IsSprinting` (cpp:399)
- `IsHandsOnWorld` (cpp:2513)
- `UpdateGunFacing` (cpp:1558)
- `RefreshHeldMesh` (cpp:2519)
- `UpdateHolster`, `UpdateBackGear`, `UpdateGunStraps` (cpp:6243), `GetGearSlot`, `GetGearTiming`
- HolsterMesh is on thigh_r (cpp:211-212).

Movement: `USurvivalMovementComponent::GetMaxSpeed` (cpp:64-98), `IsSprinting` (cpp:58).

8. What is missing for an AAA-style two-handed carry in walk, run and crouch
1. No sprint or run pose with a gun. It needs a real two-handed low-ready or high-port sprint loop (rifle and pistol) as its own clip or upper layer, instead of the jog played faster plus a 32-degree mesh tilt with an unchanged arm pose.
2. The gun is not driven by the hand. Its direction comes from aim and yaw, its position from the palm. AAA setups attach the gun to a weapon/hand socket (or IK the right hand to a gun-space target) so the clip's sway and recoil move the gun, then IK the support hand to the gun. Today the right hand can twist or move off the grip while the gun stays rigid.
3. Left-hand IK fixes position only. Nothing matches the hand's rotation to the fore-end, there is no pole or elbow control, and no fore-end finger pose (only AS_HandFist during reloads). The fingers are Lyra's from whatever clip is playing.
4. No support-hand IK on pistols. MetaHuman proportions differ from Manny's, and nothing corrects for it.
5. The right hand has no correction for MetaHuman versus Manny arm length and shoulder width, so the hip pose can sit too close or float.
6. No per-gun hold offsets in the anims: every SMG, MG and sniper uses the same rifle clip. There is no bullpup or pistol-grip-height adjustment beyond GripPoint, and MF_Shotgun_Idle_Hipfire is unused.
7. Locomotion polish clips are present but unused: start, stop, pivot, turn in place, jog leans, crouch entry and exit, gun jump and fall. Falling with a gun uses the unarmed clips, and stance transitions use unarmed clips.
8. Two clips are made but not wired: AS_CoverLowRifle and AS_CoverLowPistol (gun cover).
9. No lean, additive sway or "weapon inertia" layer, and no aim offset blend space (only the even spine bend).
10. No first-person arms setup specific to guns was found in the anim code (not inspected further).
11. Mia's crouch uses men's clips (MM only).

## reload-casings
## Reload and casings: how they work today (read only, nothing edited or run)

**Short answer:**
- A reload is a timer. No magazine ever leaves or enters the gun.
- The left hand reaches toward each gun's real magazine spot by IK (code-driven hand path), then to a belt pouch, then back. The gun mesh does not change.
- Casings are a Niagara burst spawned at a guessed point (there is no eject socket), plus a casing clink sound played at the feet.
- All 29 held guns are static meshes. Each has a skeletal twin in the pack with joints, a `muzzle` socket and its own reload clip, but the game does not use the twins.

### 1. Reload flow (`Source/Game/Player/SurvivalFirearmComponent.cpp`, header `.h`)
- **Input:** the R key, bound as the "Reload" key to `BuildRotateAction` (`SurvivalCharacter.cpp:798`), calls `Firearm->Reload()` (`SurvivalCharacter.cpp:3469`).
- **Auto-reload:** `ServerFire` reloads by itself when the gun is empty and rounds are in the bag (cpp:387, :451-454, :620).
- **`Reload()` (cpp:532):**
  - Does nothing if the magazine is full or a reload is already running.
  - With no rounds in the bag, it shows the "NoAmmo" notice.
  - Otherwise it calls `ServerReload()`.
- **`ServerReload_Implementation` (cpp:750):**
  1. Checks the gun, the bag, `AmmoItem`, that `Bag->GetLoaded(Gun) < MagazineSize` and that the bag holds that ammo.
  2. Sets `bReloading` (replicated, cpp:266) and `ReloadingGun`.
  3. Starts a timer for `Gun->ReloadTime`, then calls `FinishReload`.
  4. Calls `MulticastReload(Gun, ReloadTime)`.
- **`FinishReload` (cpp:766):** moves `min(MagazineSize - loaded, rounds in bag)` rounds from the bag into `Bag->SetLoaded(Gun, ...)`.
  - It always tops up the magazine. Rounds left in the old magazine are kept, and there is no magazine object.
- **`CancelReload` (cpp:784):** called from `OnEquippedChanged` (cpp:550-555) when the item in hand changes.
- **`MulticastReload_Implementation` (cpp:1051):**
  - Bumps `ReloadSerial` and records `ReloadStartTime` and `ReloadDuration`.
  - Plays three kit sounds at the muzzle, each only while still reloading: `MagOut` at 15% of the duration, `MagIn` at 62%, `Ready` at 88%.
- **UI:** `GetReloadProgress()` (cpp:301) gives 0..1. The HUD shows a reload bar, "Reloading" text and a faded crosshair (`SurvivalHUD.cpp:1351-1362`, `:1395-1405`).

### 2. Timings and data (`Source/Game/Items/SurvivalItemData.h`)
**Fields:**
- `MagazineSize` (h:140, default 12).
- `ReloadTime` (h:154, default 2.0 s).
- `MuzzleOffset` (h:174).
- `GripPoint` / `ForeEndPoint`.
- Added 2026-12-14: `MagazinePoint`, `ActionPoint`, `LoadPoint` (h:179-185).
- `FirearmClass` enum (h:34): Pistol, Revolver, SMG, Rifle, Shotgun, Sniper, MachineGun, Bow.

**Item assets:** `/Game/Survival/Items/Guns/DA_Item_Gun_{MG01-03, Pistol01-04, Revolver01-02, Rifle01-06, SMG01-06, Shotgun01-04, Sniper01-04}` (29 in all).

**Per-gun values.** I found no source table for these (memory says the `gundata.tsv` / `mkguns.pl` files were in an old scratchpad and are gone). I read them from the .uasset bytes with a rough parser, so treat them as approximate:

| Gun | Magazine | ReloadTime (s) |
|---|---|---|
| Pistol01 | 12 (default) | 1.6 |
| Pistol02 | 10 | 1.6 |
| Pistol03 | 14 | 1.4 |
| Pistol04 | 8 | 1.8 |
| Revolver01 | 6 | 2.6 |
| Revolver02 | 6 | 2.3 |
| Rifle01 | 30 | 2.3 |
| Rifle02 | 20 | 2.5 |
| Rifle03 | 30 | 2.3 |
| Rifle04 | 30 | 2.4 |
| Rifle05 | 30 | 2.4 |
| Rifle06 | 25 | 2.6 |
| SMG01 | 25 | 1.9 |
| SMG02 | 30 | 2.0 (default) |
| SMG03 | 30 | 2.0 (default) |
| SMG04 | 40 | 2.3 |
| SMG05 | 20 | 1.7 |
| SMG06 | 32 | 2.0 (default) |
| Shotgun01 | 6 | about 3.0 |
| Shotgun02 | 7 | about 3.0 |
| Shotgun03 | 5 | 2.8 |
| Shotgun04 | 12 (default) | 3.4 |
| Sniper01 | 5 | about 3.0 |
| Sniper02 | 5 | about 3.0 |
| Sniper03 | 10 | 2.6 |
| Sniper04 | 4 | 3.6 |
| MG01 | 75 | 4.0 |
| MG02 | 100 | 4.8 |
| MG03 | 100 | 4.5 |

- Bow: `ReloadTime` 0.9, magazine 1 (`Tools/Imports/make_bow_items.txt:5`).
- Guards do not use these values: `SurvivalGuardBrain.cpp:1107` waits a fixed 2.2 s.

### 3. Which animation plays
**Lyra clip set** (`SurvivalAnimInstance.cpp:62-120`): `Set.Reload = LoadLyraAnim("Actions/MM_{Pistol|Rifle|Shotgun}_Reload")` (cpp:95), from `/Game/Characters/Shared/Mannequin/Animations/Actions/`.
- Assets there: `MM_Pistol_Reload`, `MM_Rifle_Reload`, `MM_Shotgun_Reload`, plus `_Additive` and `_Emote_MW` versions of each.
- Bow: `/Game/Survival/Animations/Story/AS_NockArrow` (cpp:118).

**Choice on a new `ReloadSerial`** (`SurvivalAnimInstance.cpp:809-831`):
- (a) A revolver with `LoadPoint` zero takes the old fixed `ELeftPath::Revolver` path (cpp:298-312).
- (b) Any non-bow gun with `MagazinePoint` or `LoadPoint` set: `StartReloadPath` (cpp:381-476) builds `ReloadKeys` and the left hand follows them by IK (`LeftPath = Reload`, about cpp:314-349). The fist comes from `AS_HandFist` via `LeftCloseWeight` (cpp:909-918). The stance clip keeps playing and the right hand keeps the gun still (`SurvivalCharacter.cpp:2672-2676`, `bOwnReload`).
- (c) Otherwise it plays the Lyra `MM_*_Reload` clip with `PlayUpper`, stretched to `ReloadTime` (cpp:830).

**Result:** `set_gun_points.py` gives every one of the 29 guns a magazine or load point, including both revolvers, so all 29 take path (b). The Lyra player reload clips are now only a fallback. Lyra `MM_Rifle_Reload` is still used by guards (`SurvivalGuardBrain.cpp:69`).

**Path shapes in `StartReloadPath`:**
- **Revolver** (`LoadPoint` = Cylinder joint): swing the cylinder out, 3 trips to the pouch, flick it shut (cpp:391-412).
- **Tube or break-action shotgun** (`MagazinePoint` zero and `LoadPoint` set): 3 shells from the pouch, then the pump if `ActionPoint` is set (cpp:414-439).
- **Magazine gun:** hand to the magazine (in the grip, a side drum, or under the well), down/out, to the pouch, back, seat it, then rack the charging handle or slide at `ActionPoint` (cpp:441-475). The hand only mimes holding a magazine.

### 4. Magazine as a mesh, bone or socket
- **In game:** the gun in hand is a `UStaticMeshComponent HeldMesh` (`SurvivalCharacter.h:372`, `:925`). Nothing hides, detaches, drops or inserts a magazine. No code refers to `_Mag`, `_Magazine` or `NoMag` assets (grep of Source/Tools).
- **Pack:** `/Game/MarketplaceBlockout/Modern/Weapons/Assets/<Type>/<NN>/` already has separate magazine static meshes:
  - `SM_Modern_Weapons_{Pistol_01,Pistol_02,LMG_01..03,Minigun_01}_Mag`
  - `SM_Modern_Weapons_{Pistol_03,Pistol_04,Rifle_01..06,SMG_01..06,Shotgun_04,Sniper_01..04}_Magazine`
  - HQ versions `Rifles/0N_HQ/SM_..._HQ_Magazine`
  - HQ skeletal meshes with the magazine removed: `SKM_..._HQ_NoMag` (Pistols, Rifles, SMGs, Shotgun_04, LMGs, Snipers).
  - None for Revolvers or Shotguns 01-03.
- **Joints:** the non-HQ skeletal twin (`SKM_Modern_Weapons_X`, skeleton `SK_Modern_Weapons_X`) has a `Magazine_joint` (plus `Root_joint`, `Trigger_joint`, `Slide_joint` or `Mantle_joint`/`Hammer_joint`, `Pump_joint`, `Projectile_joint`, `Open_joint`, revolver `Cylinder`/`Bullets`/`RotatorArm`).
- **Pack clips:** each folder also has the gun's own `ANI_Modern_Weapons_X_Fire` and `ANI_Modern_Weapons_X_Reload` (gun-only clips), plus a `PA_` physics asset. All unused.
- **Joint positions:** the dev word `gunpoints` (`SurvivalPlayerController.cpp:4097-4136`) maps SM to SKM by swapping the name and logs joints in mesh space to `Saved/gunjoints.txt`. `Tools/Anim/set_gun_points.py` copies them into `MagazinePoint` / `ActionPoint` / `LoadPoint`.

### 5. Casings and ejection today
**Effect kits:** `FGunKit` per class (cpp:44-62, filled at cpp:86-156) holds `Muzzle`, `Shell` (Niagara), the `Fire` sound layers (Lyra `/Game/Audio/Sounds/Weapons/...`), and `Cycle`, `Dry`, `MagOut`, `MagIn`, `Ready`, `bCasings`.
- **Reload sounds:** `/Game/MarketplaceBlockout/Modern/Weapons/Assets/Audio/Weapons/{Pistol,Rifle,Shotgun}/SW_Weapons_*_{ClipOut,ClipIn,Slide,Mech,Bolt,DryFire}_01`.
- **Shell effects:** `/Game/VFX_Bundle/GunFX/NiagaraSystem/Ejections/SingleBurst/NS_Ejection_{HandGun,SMG,AR,MG,SR,SG}_SingleBurst`, one per class.
- **No shells:** Revolver has `Shell = nullptr` and `bCasings = false` (cpp:98-101). Bow also has `bCasings = false` (cpp:156).

**Spawning, in `PlayShotEffects` (cpp:825-905), on every machine through `MulticastShot`:**
- **Muzzle flash** is attached to `HeldMesh` at `GetMuzzle()` (cpp:350-362: `MuzzleOffset` in mesh space, barrel along +Y).
- **Shell burst** spawns with `SpawnSystemAtLocation` (not attached) at a guessed port, `Held` transform applied to `(0, MuzzleOffset.Y*0.25, MuzzleOffset.Z)`, using the held mesh's rotation (cpp:845-850). There is no eject socket, and no timing for pump or bolt guns despite the comment.
- **Cycle sound** (pump or bolt) plays after `CycleDelay`: Sniper 0.45 s, Shotgun 0.35 s (cpp:866-875).
- **Casing sound:** one random clip from `/Game/Survival/Assets/Audio/BulletCasings/SW_Casing_01..04` at the survivor's feet (location minus 80 z), volume 0.35, 0.45 s plus `CycleDelay` after the shot (cpp:877-904). Not placed where the casing lands.
- **Guard and NPC shots:** `PlayRifleShotAt` (cpp:1010-1035) plays flash and sound only, with no shell.
- **Warm-up:** `Muzzle` and `Shell` effects are pre-spawned far below the map (cpp:933-955).

**Unused assets for casings:**
- Casing meshes: `/Game/VFX_Bundle/GunFX/Meshes/Gun_Shells/SM_GunShells_{AR,HandGun,MG,SG,SMG,Sniper}` (probably what the Niagara bursts use).
- Materials: `/Game/VFX_Bundle/GunFX/Materials/Bullet_Shells/MI_{Basic,MG,SG}_Shell`.
- Looping bursts: `Ejections/Loop/NS_Ejection_*_Loop`.
- Bullet meshes: `/Game/MarketplaceBlockout/Modern/Weapons/Assets/Projectiles/SM_Modern_Weapons_Projectile_{SmallCaliber,LargeCaliber}[_HQ]`.
- No physics casing actor exists.

### 6. Gun mesh types and sockets (all 29)
- **Held mesh** (read from each item asset): static `/Game/MarketplaceBlockout/Modern/Weapons/Assets/{LMGs,Pistols,Revolvers,Rifles,SMGs,Shotguns,Snipers}/0N/SM_Modern_Weapons_<Type>_0N`.
  - MG01-03 map to `LMG_01-03`; every other gun maps by the same name.
- **Static meshes have no sockets.** A byte search for socket, muzzle, eject or magazine names found nothing.
- **The skeletal twin's skeleton** (`SK_Modern_Weapons_X`) has a single socket, `muzzle`. There is no eject or shell socket.
- **Joints per gun** (from `Saved/gunjoints.txt`, mesh space in cm):

| Gun | Joints |
|---|---|
| Pistol01-04 | Trigger, Hammer (not on 03), Mantle (slide), Magazine (0,-1.4,-2.4) |
| Revolver01-02 | Trigger, Hammer, RotatorArm, Cylinder (0,9.2,8.2), Bullets |
| Rifle01-06, SMG01-06, Sniper01-04, MG01-03 | Trigger, Magazine, Slide |
| Shotgun01 | Trigger, Pump, Projectile |
| Shotgun02 | Trigger, Pump, Projectile |
| Shotgun03 | Trigger, Open, Projectile (break action) |
| Shotgun04 | Root1, Trigger, Magazine (box magazine) |

  - Odd magazine positions: MG03 has a side drum at X -11.1. Rifle05, Rifle06 and SMG04 have the magazine behind the grip (Y about -12 to -13).
- **The `muzzle` socket position per gun** is also in that file, for example Pistol01 (0,16.5,7.1) and Sniper04 (0,110.7,9.6).

### Key files
- `C:/Users/moham/Documents/Unreal Projects/Game/Source/Game/Player/SurvivalFirearmComponent.cpp` / `.h`
- `C:/Users/moham/Documents/Unreal Projects/Game/Source/Game/Player/SurvivalAnimInstance.cpp` (`GunAnimsFor` about :62, the left-hand path code :298-349, `StartReloadPath` :381, reload trigger :809)
- `C:/Users/moham/Documents/Unreal Projects/Game/Source/Game/Items/SurvivalItemData.h` (:135-185)
- `C:/Users/moham/Documents/Unreal Projects/Game/Source/Game/Player/SurvivalCharacter.cpp` (:2672 `bOwnReload`, :3469)
- `C:/Users/moham/Documents/Unreal Projects/Game/Tools/Anim/set_gun_points.py`
- `C:/Users/moham/Documents/Unreal Projects/Game/Saved/gunjoints.txt`
- `C:/Users/moham/Documents/Unreal Projects/Game/Tools/Anim/audit_live.py` (reload film tests `rl<gun>`, :49-69)

## bow
BOW AREA REPORT (read-only; nothing edited, built or run)

1. ITEM DATA
- /Game/Survival/Items/DA_Item_Bow. It was first made by Tools/Imports/make_bow_items.txt as a bake `newasset` copy of DA_Item_Gun_Pistol01, with these values: FirearmClass=Bow, AmmoItem=DA_Item_Arrow, MagazineSize 1, BulletDamage 55, FireRate 50, ReloadTime 0.9, HipSpread 3, AimSpread 0.25, Range 6000, NoiseRadius 350, AimFOV 70, Price 450, Sell 150.
- The mesh is no longer SM_Bow_Compound. The bytes of the .uasset now reference only /Game/Survival/Tripo/PrimitiveBow/SM_PrimitiveBow and the icon T_Icon_Bow.
- Tools/Imports/tripo_set10_items.py:53-65 (2026-12-05) set these fields:
  - HeldMesh = WorldMesh = SM_PrimitiveBow
  - GripPoint = (0,0,0)
  - MuzzleOffset = grip + blade*8 + axis*2 ≈ (-2.95, 5.23, 19.40)
  - HeldOffset = inverse(Transform(grip, MakeRotFromYZ(blade, axis))). The log Saved/TripoSet10Items.txt has t(-16.9,14.3,-7.3) r(p-50.2 y-89.1 r41.7).
- /Game/Survival/Items/DA_Item_Arrow: an ammo item, WorldMesh = /Game/Survival/Tripo/ArrowBundle/SM_ArrowBundle (also from set10), MaxStack 40, BuyCount 12.
- Recipes:
  - Bow = Wood 3 + Rope 2 + PitchGlue 1; Arrow = Wood 1 + Flint 1 + Fiber 1 (make_crafting_set.py:189-190). These override the older txt values.
  - Learn rules are in Items/SurvivalRecipeData.cpp:102-103.
- Enum: Items/SurvivalItemData.h:43-44 ESurvivalFirearmClass::Bow. Fields: MuzzleOffset :174, GripPoint :178, ForeEndPoint :179, HeldMesh :200, HeldOffset :203, WorldMeshScale :193, AmmoItem :138.

2. MESHES AND SIZES
- SM_PrimitiveBow (Content/Survival/Tripo/PrimitiveBow, MI_PrimitiveBow, 2048 textures).
  - Bounding box 82.7 x 48.3 x 57.0 cm. Pivot at bottom centre, Y mirrored (tripo_finish).
  - The bow lies on a slant on all 3 axes. Saved/TripoToolFrames.json gives:
    - limb axis (-0.769, -0.425, 0.478)
    - "blade" (arrow-flight side) (-0.639, 0.524, -0.563)
    - grip (3.7, 1.89, 22.95), butt (37.5, 20.6, 1.9), tip (-43.2, -24.1, 52.1)
    - measured length 105 cm. Docs/Tripo/10_Crafting_Set.md #12 planned 140 cm.
  - The frames are measured in Blender by Tools/Imports/tripo_tool_frames.py (PCA, grip 44 cm from the butt; the string is found as the thin outlier).
  - The nettle-fibre string is baked into the mesh (static).
- SM_FlintArrow (Tripo set 10 #13).
  - Bounding box 55.5 x 10.9 x 51.1 cm, on a slant; true length about 75 cm.
  - Frame: axis (-0.737, 0, -0.676), tip (-27.64, 0.5, -0.12), nock (27.62, 0.5, 50.53).
- SM_ArrowBundle: 60 x 34.9 x 33 cm.
- Old Adventure Pack meshes still exist but are unused by the item: /Game/Adventure_Pack/Characters/Shared/Props/Bow/SM_Bow_Compound and SM_Bow_Compound_Arrow. The memory note saying the arrow is SM_Bow_Compound_Arrow is out of date.
- Tripo quiver: /Game/Survival/Tripo/Quiver/SM_Quiver (+ MI_Quiver), 60 cm, set 10 #15 (birch-bark tube, 5 arrows modelled in). It is imported but not referenced anywhere in Source; Docs/Tripo/README.md:116 lists it under "Not used yet".

3. HOLDING THE BOW (Player/SurvivalCharacter.cpp UpdateHeldGrip, :2619)
- The bow is in the LEFT palm: socket `middle_metacarpal_l` (:2631-2633, :2655, :2688). For guns the socket is middle_metacarpal_r.
- Axes: MakeFromYZ(Forward with aim pitch clamped ±70, ActorUp) (:2690-2697).
- GripPoint is zero, so the else branch runs (:2704-2707): HeldMesh = HeldOffset * Transform(Axes, Palm + Up*2).
- No sprint low-ready, no hands-busy freeze for the bow (:2676-2679).
- During the draw/stow blend (:2653-2667), the grip falls back to a point guessed from the bounding box (GripPoint is zero), and HeldOffset is NOT used. The bow may jump when that blend ends. Inferred from the code, not checked in game.
- No left-hand IK for the bow: bLongGun excludes Bow (SurvivalAnimInstance.cpp:923). The left hand comes from the AS_BowDraw pose only.
- Muzzle: USurvivalFirearmComponent::GetMuzzle (SurvivalFirearmComponent.cpp:350-363) = HeldMesh transform * MuzzleOffset, with the "barrel" along mesh +Y.

4. ANIMATION (SurvivalAnimInstance)
- GunAnimsFor (:55-120): the bow uses the Lyra PISTOL locomotion set (key 3/13).
  - Set.Fire = null; Set.Reload = AS_NockArrow.
  - Equip = AS_DrawBow; ProneEquip = null (no prone bow).
  - All clips are in /Game/Survival/Animations/Story/.
- Bow layer (.h:143-148: BowPose, BowTime, BowWeight, LastBowShot; update at .cpp:833-856):
  - It loads /Game/Survival/Animations/Story/AS_BowDraw. The clip is scrubbed, not played.
  - Weight eases to 1 at 5/s when the bow is in hand and the character is not dead, not prone and not swimming.
  - Aiming and not reloading: BowTime goes to full length in 0.55 s.
  - On a shot (ShotSerial changes): BowTime drops to at most 5/30 (frame 6, "loosed").
  - While reloading: target is 5/30, then 9/30 (frame 10, nocked) once reload progress passes 0.6.
  - Otherwise BowTime goes to 0, at a 0.35 s rate.
  - Blended per bone with UpperMask * BowWeight, under the other upper-body layers (:2070, :2122-2137).
- AS_BowDraw source: Tools/Anim/make_story_anims.py:1070-1107, bow_draw(). Keys:
  - 1: bow low in the left fist, right hand half on the string
  - 6: after the shot, right hand back by the quiver
  - 10: raised and nocked
  - 20: full draw, right fingers at the corner of the jaw, chest twisted 38°
  - Hand shapes: grip = blend(wrap, fist, 0.55); string = blend(relaxed, wrap, 0.7).
- Other bow clips:
  - draw_bow :1271 (AS_DrawBow: grab f8, ready f22; game uses 7/30 and 21/30)
  - stow_bow :1284 (AS_StowBow: let-go f11)
  - nock_arrow :1295 (AS_NockArrow, 24 frames: pinch at the quiver f8, onto the string by f20)
  - Registered at :2229-2231. Proxy props for the bow clips are drawn at :2358-2404.
  - Slot constants (:1130-1132): BOW_SLOT = spine_05 + left 4, back 22, down 2; QUIVER_NOCK = quiver mouth + 20 along a 20° tilt.
  - Timings in game: GetGearTiming (SurvivalCharacter.cpp:6000-6020). Stow clip path: GetStowClip :6023-6041.
- FBX sources: Assets_Source/Anim/AS_BowDraw.fbx, AS_DrawBow.fbx, AS_NockArrow.fbx, AS_StowBow.fbx.
- Audit batches: Tools/Anim/audit_batches.py:20-23 (AS_DrawBow in 'carry', AS_StowBow in 'stow', AS_NockArrow and AS_BowDraw in 'use').

5. STATIC STRING LIMITATION
- Nothing in the code moves or bends the string. It is part of SM_PrimitiveBow.
- At full draw the right hand reaches the jaw but the string stays at brace height. The StringArrow is drawn from the right pinch to the left hand, so the arrow is at the hand, not on the mesh string.
- This is a known limit: Docs/Purchase_List.md:29 and memory decision-gun-anims-blender ("string is static").
- Fixing it needs either a skeletal bow (limb and string bones driven by BowTime / the hand position) or a separate string mesh, for example two segments from the limb tips to the pinch point.

6. ARROW PROJECTILE: ASurvivalArrow (Items/SurvivalArrow.h/.cpp)
- Fired from USurvivalFirearmComponent::ServerFire's bow branch (SurvivalFirearmComponent.cpp:609-624):
  - Traces from the crosshair to find the aim point.
  - Loose(World, Survivor, Gun, Barrel + Out*10, Out*ArrowSpeed), with ArrowSpeed 6000 cm/s (:35).
  - Then auto-nock: ServerReload_Implementation() is called right away (:619-620). ReloadTime is 0.9 s.
  - Noise via ReportNoise.
  - No flash, casings or bang. Sound kit: Lyra_MeleeWhoosh_01/02 at pitch 1.35 (:150-157).
  - No drawing the bow while prone: CanShoot :370 and :516.
- Projectile (.cpp):
  - Root "Tip" scene component. Shaft = SM_FlintArrow (:19, :32-43) at relative rotation FRotator(-42.51, 180, 0) and location (-20.46, 0.5, -18.59), so the shaft points along actor +X with the flint tip at the root. These numbers come from tripo_set10_items.py:72-77.
  - No collision, no shadow. Life span 45 s.
  - Server-only flight with gravity x0.55, max 90 m (:20-21, :66-93).
  - Traces against the bullet object types; survivors are ignored.
  - Zombie: damage x2.5 on a head hit, plus a hit marker. Also hits story NPCs (OnShot), Shootable actors and breakables (:95-124).
  - On a hit it sinks 20 cm and attaches to the hit component and bone (:127-133).
  - In the ground or a wall: 70% chance (:23) to turn into an ASurvivalPickup of 1 ammo (:135-144). Otherwise it stays 30 s.
  - MulticastStruck plays the impact effects.
- The same arrow frame is copied as ArrowLocal() in SurvivalCharacter.cpp:5992-5996, for the quiver and string arrows.

7. BACK BOW, QUIVER, STRING ARROW AND SLING (SurvivalCharacter)
- Components are created at SurvivalCharacter.cpp:217-233 with the MakeGear lambda (absolute transform, no collision): BackGunMesh, BackBowMesh, QuiverMesh, QuiverArrows (an ISM), StringArrow, HolsterPouch.
- Declarations: SurvivalCharacter.h:934-988 (BackBow weak pointer, QuiverShown, ArrowLength = 70, GearBackDepth = 15).
- UpdateBackGear (:6083-6241), called from :1778:
  - Picks the bow: the one in hand, else the first in the bag (:6091-6119). BackBowMesh uses the item's HeldMesh/WorldMesh (GearShape :5978).
  - GetGearSlot bow branch (:6062-6071): the limbs point Up*0.8 + Right*0.6 (top limb over the right shoulder), ahead = Right*0.8 - Up*0.6. The grip goes at Chest(spine_05) - Right*4 + Back*(GearBackDepth+3) - Up*2.
  - The slot uses Gun->GripPoint directly (zero). It does not use HeldOffset or the measured frame. Since the Tripo mesh is slanted with a bottom pivot, the bow on the back is likely mis-placed or mis-turned. Inferred from the code, not checked in game.
  - Quiver (:6120-6146, :6191-6207):
    - Placeholder: /Engine/BasicShapes/Cylinder, scaled 0.1/0.1/0.55 (10 cm across, 55 cm tall), dark leather MID (0.09, 0.05, 0.025).
    - Mouth = Chest + Right*4 + Back*(GearBackDepth+5.5) + Up*12, tilted 20° to the right.
    - Shows up to 5 SM_FlintArrow instances (count from the bag), pointing down into it with about 20 cm sticking out.
    - Shown whenever a bow is carried.
  - StringArrow (:6209-6240):
    - Runs from the right pinch (index_03_r and thumb_03_r) toward middle_metacarpal_l.
    - While reloading: shown after 7/24 of the reload, turning from the quiver axis onto the string between 11/24 and 18/24.
    - Otherwise shown when a round is loaded and 21/30 s have passed since the draw.
- UpdateGunStraps (:6243+):
  - SK_Sling_Eric / SK_Sling_Mia from /Game/Survival/Gear; leader pose = body mesh.
  - Shown when BackGun or BackBow is valid (:6284).
  - GearBackDepth: Eric (Dwight) 18.5, Mia (Eva) 9.5, others 15.
  - Gear pipeline: Tools/Anim/export_hero_bodies.py → Assets_Source/Gear/Body_Eric.fbx and Body_Mia.fbx (plus Bomber_Eric, Top_Mia) → Tools/Anim/make_gear.py -- Eric|Mia (Blender, strap = body cut + convex hull, scene in metres) → Tools/Anim/import_gear.py (commandlet) → /Game/Survival/Gear (SK_*, SM_HolsterPouch, M_GearStrap).

8. WHERE A NEW BLENDER BOW, ARROWS AND BACK QUIVER WOULD PLUG IN
- Bow mesh:
  - Easiest route: export it in the firearm frame (+Y = arrow flight, +Z = up the limbs, origin at the handle/grip) so GripPoint and HeldOffset can be simple.
  - Import it under /Game/Survival/... and set DA_Item_Bow HeldMesh and WorldMesh (bake newasset/set, or a script like tripo_set10_items.py).
  - Set GripPoint (or HeldOffset) and MuzzleOffset (the arrow rest).
  - If GripPoint is non-zero, UpdateHeldGrip :2700-2703, the draw blend :2659-2666 and GetGearSlot :6069 all use it the same way. That fixes the HeldOffset vs GripPoint mismatch noted above.
- Bendable string:
  - A skeletal bow, or a separate string part driven from BowTime (SurvivalAnimInstance.cpp:842-854) or the pinch position (SurvivalCharacter.cpp:6218).
  - This needs new code. HeldMesh is a UStaticMeshComponent today.
- Arrow:
  - Replace the path constants: SurvivalArrow.cpp:19 (ArrowMesh) and SurvivalCharacter.cpp:6124 (the Shaft path for quiver and string).
  - Update the shaft transform in SurvivalArrow.cpp:36-37 and ArrowLocal() SurvivalCharacter.cpp:5994-5996.
  - Simplest: model the arrow along +X with the tip at the origin, then both transforms become identity. ArrowLength is recomputed from the bounding box (:6127).
  - Optionally point DA_Item_Arrow WorldMesh at a new bundle mesh.
- Back quiver:
  - Swap the Cylinder at SurvivalCharacter.cpp:6123-6133 for the new mesh (or the unused /Game/Survival/Tripo/Quiver/SM_Quiver).
  - Replace the scale-0.1/0.1/0.55, centred-origin math at :6201-6202 with the new mesh's own pivot (best: mouth at the origin, +Z along the tube).
  - Or make it a skinned SK_Quiver_<Hero> through the make_gear.py → import_gear.py route, with leader pose like SlingStrap in UpdateGunStraps.
  - Keep the mouth position in step with QUIVER_NOCK (make_story_anims.py:1131-1132) and the game Mouth (:6200). Both are set for the right shoulder, back about 20 cm, up 12 cm, tilted 20°.
- Animations: re-run make_story_anims.py for BowDraw / DrawBow / StowBow / NockArrow if the grip or quiver positions change. BOW_SLOT :1130 must match GetGearSlot :6067-6069.

## cover
COVER: what exists and what is missing (read only, nothing changed)

1. Player cover system: EXISTS, basic version, added 2026-12-08
All paths below are under C:/Users/moham/Documents/Unreal Projects/Game/Source/Game/Player/.
- Declared in SurvivalCharacter.h:250-255. The header comment says: crouched, walk into a wall and you take cover facing it; A/D slide along it; pulling back leaves it; third person only. Public functions are `IsInCover()`, `GetCoverNormal()` and the dev helper `DevTakeCover(Normal)`.
- State, in SurvivalCharacter.h:962-976:
  - `UPROPERTY(Replicated) bool bInCover` and `FVector_NetQuantizeNormal CoverNormal`.
  - Server RPC `ServerSetCover`.
  - Functions `SetCover`, `HandleCoverInput`, `TraceCoverWall`, `CanTakeCover`, `UpdateCover`.
  - Timers `CoverPushTime` / `CoverPullTime` and the flag `bCoverApplied`.
- Replication: SurvivalCharacter.cpp:418-419 replicate both values with COND_SkipOwner. The owner's client decides and sends `ServerSetCover` (SurvivalCharacter.cpp:1160-1175).
- Input hook: the move input handler calls `HandleCoverInput` before `AddMovementInput` and swallows the input when cover uses it (SurvivalCharacter.cpp:1055-1061).
- `CanTakeCover` (SurvivalCharacter.cpp:1066-1071) needs all of these:
  - the survivor is crouched and third person;
  - on the ground, alive;
  - not swimming, on a zipline, on the hook rope or in a vehicle;
  - not aiming a firearm.
- Wall detection, `TraceCoverWall` (SurvivalCharacter.cpp:1073-1091):
  - one ECC_Visibility line trace at capsule centre +15 cm (chest height when crouched);
  - it rejects pawns, physics-simulating parts and surfaces whose |normal.Z| > 0.35;
  - there is no height test, so nothing tells a low wall from a tall one.
- Entering cover (SurvivalCharacter.cpp:1100-1120): push into the wall for more than 0.15 s with the wish direction pointing into it (dot > 0.6).
- Leaving cover (SurvivalCharacter.cpp:1125-1136): pull away (dot with the normal > 0.6) for more than 0.2 s.
- Sliding along the wall (SurvivalCharacter.cpp:1138-1157):
  - input sideways along the wall (|side| > 0.25);
  - a trace 30 cm further along checks that the wall goes on, so you stop at its end;
  - each slide is logged as "SurvivalCover: ... slides".
- Tick, `UpdateCover` (SurvivalCharacter.cpp:1177-1216), called from SurvivalCharacter.cpp:1830:
  - the owner drops cover when `CanTakeCover` fails or the wall is gone;
  - it follows gently curved walls (normal agreement between 0.8 and 0.985) and ignores sharp jags;
  - it turns off `bOrientRotationToMovement` / `bUseControllerDesiredRotation`;
  - it turns the actor to face the wall (`RInterpTo`, speed 10).
- Speed: SurvivalMovementComponent.cpp:81-85 caps max speed at 100 cm/s in cover.
- Animation, SurvivalAnimInstance.cpp:1626-1659 (clip ids `CoverIdle`, `CoverMoveR`, `CoverMoveL` at SurvivalAnimInstance.h:45-46):
  - the cover branch sits above `UpdateGunLocomotion`, so in cover it replaces the Lyra gun stance completely;
  - it loads /Game/Survival/Animations/Story/AS_CoverLow (idle), AS_CoverMoveR and AS_CoverMoveL (native speed 75 cm/s);
  - the clip is picked from the sign of local sideways velocity.
- Dev test:
  - SurvivalPlayerController.cpp:1336-1375: the dev word `coverat=N` finds the nearest wall within 6 m, crouches 45 cm from it and calls `DevTakeCover`.
  - Tools/Anim/audit_live.py:82-83: the 'cover' shoot uses `goto=3256.5,3322 coverat=5 keyseq=D:8:2.5,A:12:2.5`.

2. Cover clips (Blender)
- Assets, all in Content/Survival/Animations/Story/: AS_CoverLow.uasset, AS_CoverMoveL.uasset, AS_CoverMoveR.uasset, AS_CoverLowRifle.uasset, AS_CoverLowPistol.uasset. Lengths in Tools/Anim/audit_cliplen.json:32-34 are CoverLow 1.97 s and MoveL/R 0.8 s.
- Tools/Anim/make_story_anims.py:1917-1965, registered at :2238-2239:
  - `cover_upper()`: the left palm sits flat on a wall 40 cm ahead (`COVER_WALL_Y = -40`) with `shape_l='press'`. This is the "cover palm flat press" from the audit notes.
  - The right hand stays low and free (comment: "a held weapon's carry pose / a gun takes it in game").
  - `cover_low()`: a breathing idle, 60 frames.
  - `cover_move()`: a side shuffle, 24-frame loop, 60 cm per loop, feet never cross.
- Tools/Anim/clips/boss_cover.py:188-271 (2026-12-14):
  - AS_CoverLowRifle and AS_CoverLowPistol: back against a low wall behind, deep crouch, rifle held vertical or pistol in a two-hand grip, a small left/right look.
  - These are not used anywhere in Source. A grep for CoverLowRifle/CoverLowPistol finds no C++ use, so the assets exist but nothing plays them.
- Tools/Anim/audit_batches.py:23-24 puts AS_CoverLow in the 'use' audit batch and AS_CoverMoveL/R in 'fight'.

3. Guards and AI and cover
- Guards do not seek, move to or use cover. There is no cover-finding, flanking or hiding-spot code (no hits in Source/Game/Story or Source/Game/Enemies).
- Cover only acts as passive line of sight against the player:
  - `ASurvivalStoryNPC::CanSee` (Source/Game/Story/SurvivalGuardBrain.cpp:513-562) traces from the guard's eyes to the player's head, chest and hips (+60, +20, -35 cm). Exposure = number seen / 3, and smoke clouds block sight.
  - `FireAt` (SurvivalGuardBrain.cpp:883-894) multiplies hit chance by Lerp(0.5, 1, Exposure), plus crouch x0.75, prone x0.55, moving x0.6-0.8, and night x0.75 beyond 15 m. It is called with that exposure at :1076-1099.
  - So a wall that hides part of the player already lowers guard accuracy, whether or not cover mode is on. Cover mode itself (`bInCover`) is never read by AI.
- Zombies: no cover logic.
- Source/Game/Story/SurvivalStoryProp.cpp:564 and SurvivalStoryProp.h:101 mention "the other one covers" while a panel is worked. That is story flavour only, not a mechanic.

4. Gaps for a full player cover mechanic
- Aiming or firing from cover:
  - `CanTakeCover` fails while `Firearm->IsAiming()`, so RMB aim drops you out of cover (SurvivalCharacter.cpp:1070, :1188).
  - Hip-firing in cover is not handled. `FireOnce` (SurvivalFirearmComponent.cpp:430-511) snaps the actor to the camera yaw (:474-477), then `UpdateCover` turns it back toward the wall every tick. The shot traces from the camera view point (`GetPlayerViewPoint`, :470), with no muzzle or wall check.
  - There is no cover-specific fire clip, and cover overrides the gun locomotion.
- No peek over or around a corner, no pop-up aim, no blind fire, no lean.
- No corner detection or corner swap. The wall-end trace only stops movement.
- No low/high cover split (a wall-height trace), no standing cover against tall walls, and nothing that picks AS_CoverLowRifle/Pistol (back-to-wall) over AS_CoverLow (facing the wall, palm press).
- No cover camera (shoulder offset or side swap), no cover-to-cover move, no vault over cover, and no enter/exit transition clips (plain blend only).
- No HUD prompt or cover-point marker, and no key binding beyond crouch plus pushing into the wall.
- No first-person support.
- Being in cover gives no damage reduction. Only the sight-trace exposure above applies.
- Facing note: the cover clips face the wall, but the newer gun cover clips put the back to the wall. These are two different stance designs, and only the facing-the-wall one is wired up.
- Guard AI would need a cover-point search (e.g. EQS or trace sampling), move-to-cover, peek/fire cycles and suppression. None of this exists, and the guard brain has no cover state.

## stealth
STEALTH / TAKEDOWNS: what the code does now (read only; nothing edited, built or run)

1. Two takedowns exist (three clips)

A) Knife kill on a zombie: ASurvivalCharacter::TryStealthKill (Source/Game/Player/SurvivalCharacter.cpp:3918-4007)
- Key: left mouse button (Primary, SurvivalCharacter.cpp:794). The player must be crouched and holding an item whose name contains "Knife" or "Machete".
  - Client side, Input_Primary (SurvivalCharacter.cpp:2836-2843): with a knife or machete and crouched, it calls ServerSwing (0.5 s cooldown).
  - Server side, ServerSwing_Implementation (2895): `if (TryStealthKill() || bIsCrouched) return;`. So a crouched knife swing never becomes a normal swing.
- How the victim is picked (3925-3961): it loops over ASurvivalZombie::GetAll() and takes the nearest zombie that passes every check:
  - flat distance under 120 cm, height difference under 80 cm
  - not dead, not an animal, not an AshGiant, not IsChasing()
  - not a Brute, and mesh scale Z no more than 1.08
  - in front of the player (dot(Look, Dir) >= 0.5)
  - the player is behind it (dot(zombieFwd, Dir) >= 0.35)
- Alignment (3967-3989):
  - The player is turned to face the zombie (SetActorRotation + ClientFaceYaw).
  - UnCrouch() for the clip, then Crouch() again at Length - 0.1 s. The clip has its own crouch; on the crouched capsule the mesh sat about 40 cm too low.
  - MulticastAction(AS_TakedownStab).
  - The zombie is stopped and moved to exactly 44 cm in front of the player, facing the same way: `Me + Dir*44`, same yaw. 44 = PAIR_Y 32 + STAB_BACK 12.
- The kill (3991-4005): a timer at 16/30 s (frame 16) calls ApplyPointDamage(100000) at zombie location + 70 cm. The zombie dies by ragdoll.
- Hand fix in the anim instance (SurvivalAnimInstance.h:97-103, SurvivalAnimInstance.cpp:675-726 and ApplyStabReach 1787-1865):
  - The clip AS_TakedownStab is hard-coded.
  - On every machine it finds the victim again: the nearest zombie within 110 cm in front.
  - It reads the zombie's "head" socket and works out where the knife hand is at frame 16 of the clip.
  - The aim point is that hand + 18 cm forward + 8 cm up. That matches the Blender skull point (head - 12 fwd - 8 up, hand 6 cm further back).
  - Both arms are moved by two-bone IK by the gap, clamped to 40 cm. The IK weight fades in over frames 6-12 and out over frames 26-36.
- Dev test: the word `stealthkill=N` (SurvivalPlayerController.cpp:1308-1335) crouches the survivor, spawns a walker 70 cm ahead with its back turned, then calls TryStealthKill 0.8 s later. The filming recipe is in Tools/Anim/audit_live.py:74 ('knife').

B) Chokehold on a gang guard: a pair of clips
- Key: E (Interact; SurvivalCharacter.cpp:796, SurvivalKeys "Interact", gamepad face-left). The prompt is "PromptTakedown" ("Take down quietly", SurvivalStrings.inl:569), shown by ASurvivalStoryNPC::GetPrompt (SurvivalStoryNPC.cpp:671-673).
- ASurvivalStoryNPC::CanBeTakenDown (SurvivalStoryNPC.cpp:146-161) passes when:
  - the NPC is an armed guard, not down and not hidden
  - AlertLevel < 100 (not looking, warning or fighting)
  - the player is within 110 cm flat and 120 cm in height
  - the player is behind the guard: dot(guardFwd, toPlayer) < -0.35 (about 110 degrees or more off his facing)
  - It does NOT check crouch and does NOT check a weapon.
- Interact (SurvivalStoryNPC.cpp:180-199):
  - bGangGuard: StartChokehold(By).
  - Other (story mission) guards: By->StrikeForTakedown(), which is ServerPunch_Implementation, then TakeDownQuietly() after 0.35 s (Fall or OnShot).
  - Note: ServerPunch returns early when a tool is held (SurvivalCharacter.cpp:4023), so with a knife in hand no punch plays, but the guard still drops.
- StartChokehold (Source/Game/Story/SurvivalGuardBrain.cpp:235-269):
  - PairGap = 32 cm (PAIR_Y). The guard's target spot is player + Dir*32, facing the same yaw.
  - By->PlayTakedown(Yaw) (SurvivalCharacter.cpp:3786-3809): AS_TakedownChoke, uncrouching and re-crouching the same way as the knife kill.
  - Then bChoked = true and Fall(By).
  - The guard slides into place over 0.4 s (the clip's first 12 frames) on a 0.02 s timer (ChokeGlide).
- The victim clip: ApplyGuardDown (SurvivalGuardBrain.cpp:292-295) calls SetFallOverride(AS_TakedownVictim) when bChoked. bChoked is replicated (SurvivalStoryNPC.h:208-213; DOREPLIFETIME at SurvivalGuardBrain.cpp:321).
- Dev test: the word `takedown=N` (SurvivalPlayerController.cpp:1271-1307) calms nearby guards, puts the player 70 cm behind the nearest guard and calls Interact. Filming recipe: audit_live.py:73 ('choke').

2. How sneaking is detected

Guards (SurvivalGuardBrain.cpp):
- StanceScale (77-85): Crouch 0.55, Prone 0.35, sprinting 1.2, otherwise 1.0.
- LookForSurvivor (565-591):
  - Reach = max(1200, SightRadius 4000 * StanceScale * NightScale). NightScale is 0.5, or 0.9 with a light on.
  - So crouching can never bring a guard's sight below 12 m.
- CanSee (513-563):
  - Beyond 500 cm, a player more than about 70 degrees off the guard's facing is not seen (dot < 0.34).
  - Smoke clouds block sight.
  - Three line traces (head, chest, hips) give an Exposure of 0 to 1.
- Awareness in Calm/Warned (974-999): every 0.2 s, Awareness += 0.2*(1.2 + 5*(1 - Dist/Reach)). It falls by 0.05 per tick when nothing is seen. At 1.0 the guard warns (gang) or fights.
- AlertLevel (UpdateAlertLevel, ~750-772): Awareness*100 in steps of 10, up to 99; looking/search states are 100-150. Takedown needs < 100.
- Hearing:
  - HearNoise (698-727): gunshots, at radius NoiseRadius*2.5 (SurvivalFirearmComponent.cpp:701), plus explosions and bells (SurvivalCombat.cpp:180, 625).
  - HearDistraction (729+): thrown stones (SurvivalThrownStone.cpp:155, 224, 249).
  - There is no footstep or stance-based hearing.
- Stance also lowers the guards' hit chance: FireAt at 889-890, Prone x0.55, Crouch x0.75.

Zombies: FindTarget (Source/Game/Enemies/SurvivalZombie.cpp:962-993)
- They notice a player by hearing (Distance < HearRange * weather scale, any direction, no line of sight needed) or by sight (forward half-plane within SightRange, with CanSee).
- Stance is never checked. HearRange defaults to 550 cm (SurvivalZombie.h:61); one setup at SurvivalZombie.cpp:1341 makes it 1500.
- RISK: TryStealthKill needs the player within 120 cm, which is inside the 550 cm hearing range. FindTarget runs every 0.25 s (Think, 1026-1065) and sets Target, which makes bChasing true (1103). TryStealthKill then rejects the zombie as IsChasing().
- So in normal play a sneak-up probably always fails. The only exceptions would be rain/storm weather that lowers hearing, or an unknown idle/wake state that skips Think.
- The dev test puts the zombie 70 cm away and kills 0.8 s later, which may hide this. Not verified at runtime; it needs a hands-on check.
- A fix would be a stance-scaled hearing range, e.g. a crouched player heard only within about 100 cm, or not at all from behind.

3. NPC classes and skeletons
- Guards: ASurvivalStoryNPC (Source/Game/Story/SurvivalStoryNPC.h:16), a subclass of ASurvivalShopkeeper.
  - bGangGuard marks gang guards (h:56). bShootable marks mission guards.
  - The brain is in SurvivalGuardBrain.cpp. Guard settings: WarnRadius 2500, ShootRadius 3000, SightRadius 4000, LeashRadius 3500 (h:57-67).
- Bodies (ASurvivalShopkeeper, Source/Game/World/SurvivalShopkeeper.cpp:442-460):
  - Male: /Game/Survival_Bundle/Mesh/Male/Preset/Characters/SKM_Character_NN plus SKM_Character_Body_NN (1-60).
  - Female: /Game/Survival_Bundle/Mesh/Female/Presets/SKM_F_Character_NN plus _Body_NN (1-40).
  - The outfit follows the body through SetLeaderPoseComponent.
  - Anim instance: USurvivalNpcAnimInstance (SurvivalShopkeeper.cpp:56). The PackLooks table (331+) supplies whole-mesh NPCs.
- Skeletons: Content/Survival_Bundle/Mesh/Male/SK_Male_Quantum_Skeleton and Female/SK_Female_Quantum_Skeleton. Per the comment at SurvivalGuardBrain.cpp:51, these list Lyra's SK_Mannequin as compatible, so they play the MM_/MF_Rifle_* Lyra clips and the AS_Takedown* clips directly.
- Guard rifle: /Game/Survival_Bundle/Mesh/Weapon/Rifle_AK/SM_AK_Black (GuardBrain.cpp:48).
- Zombies: ASurvivalZombie on the YI_ModularZombies UE4 skeleton (Content/YI_ModularZombies/Skeleton/UE4_Mannequin_Skeleton). That is why the knife kill is one-sided: there is no victim clip, and the zombie ragdolls.

4. The clips and where they are made
- Generator: Tools/Anim/make_story_anims.py, run headless in Blender 5.2 on Assets_Source/Anim/SKM_Manny.fbx (lines 1-5). It writes Assets_Source/Anim/AS_<clip>.fbx.
- Tools/Anim/import_story_anims.py imports them onto /Game/Characters/Shared/Mannequin/Meshes/SK_Mannequin as /Game/Survival/Animations/Story/AS_<clip>. Saved/ImportStoryAnims_only.txt can limit which clips are imported.
- Settings:
  - Section header at 1582-1591: PAIR_Y = 32.0; `STAB_BACK, STAB_UP = 12.0, 8.0`.
  - VICTIM_AT holds the victim's neck/head/spine_05/clavicles per frame. body(record=True) fills it, already moved by -PAIR_Y (1641-1644).
- AS_TakedownVictim: takedown_victim() at 1652-1696.
  - 100 frames, 3.3 s.
  - Grabbed at 13, struggles to 54, limp at 64, knees at 74, let go at 82, face down from 94.
  - Both hands claw at the attacker's forearm; positions are worked out per frame.
- AS_TakedownChoke: takedown_choke() at 1699-1743.
  - 100 frames.
  - lock() puts the right wrist on the far side of the neck, the elbow round the throat and the left hand behind the head, using the recorded VICTIM_AT points.
  - Starts and ends crouched.
- AS_TakedownStab: takedown_stab() at 1746-1787.
  - 54 frames, 1.77 s.
  - Uses VICTIM_AT[1] (the standing victim) with the head moved fwd*STAB_BACK + up*STAB_UP.
  - The left hand covers the mouth (h + fwd*10 - up*6). The knife goes to the skull (h - fwd*12 - up*8) at frame 16, turns at 22, lets go at 30, and is back in the crouch at 42-54.
  - The knife carry direction is KN.
- Registration:
  - CLIPS dict at 2234.
  - PAIRS at 1875: both clips are paired with AS_TakedownVictim at (0,-PAIR_Y,0).
  - The photo preview at 2441-2447 draws the partner at PAIR_Y only, so the STAB_BACK/UP shift is not shown. A small preview gap.
  - Weapon rod length for TakedownStab = 22 (2405-2406).
- Audit:
  - Tools/Anim/audit_batches.py:24 ('fight' batch has AS_TakedownChoke and AS_TakedownStab).
  - Tools/Anim/audit_cliplen.json:58-60 (Choke 3.3, Stab 1.77, Victim 3.3).
  - Tools/Anim/audit_live.py:2-5 and 73-74.
- Content assets: Content/Survival/Animations/Story/AS_TakedownChoke, AS_TakedownStab, AS_TakedownVictim. No other takedown, stealth or execution assets were found in Content.

5. How to add a random pick among several variants
Everything is hard-coded to one clip today. These are the places that would need to change:
- C++ table: add a static table, e.g. in SurvivalCharacter.cpp or a new SurvivalTakedowns.h, with one row per variant:
  - attacker clip path
  - victim clip path (choke only)
  - victim gap (cm; 32 for the choke, 44 for the knife)
  - kill frame (16 for the stab)
  - IK in/out frames
  - optional height/brute limit
- TryStealthKill (3962, 3989, 4005):
  - Pick `FMath::RandRange(0, N-1)` on the server, maybe filtered by fit (zombie height, room ahead, weapon: knife vs machete).
  - Use the row's gap instead of 44 and its kill frame instead of 16/30.
  - MulticastAction already sends the UAnimSequence*, so clients play the same clip.
- SurvivalAnimInstance.cpp:675-726 and 1787-1843:
  - StabAnim is a single static pointer, and ApplyStabReach matches `Layer.Anim == StabAnim`, uses frame 16 and the 6-12/26-36 windows.
  - Change it to look up the row for the playing action clip (by clip, or a name prefix like "AS_TakedownStab") and use that row's frames. StabHand16 / bStabHand16 must become per-clip.
- Choke:
  - PlayTakedown(float Yaw) at SurvivalCharacter.cpp:3786 needs a variant index argument.
  - StartChokehold (GuardBrain.cpp:241-252) picks the index and its gap.
  - Replace `bool bChoked` with a replicated `uint8 TakedownVariant` (0 = none) on ASurvivalStoryNPC (h:209, DOREPLIFETIME at GuardBrain.cpp:321).
  - ApplyGuardDown (292-295) then chooses that row's victim clip, so late-joining clients get the right fall.
- Blender:
  - Add functions such as takedown_victim_b / takedown_choke_b / takedown_stab_b in make_story_anims.py.
  - Each victim must fill its own VICTIM_AT (the dict is shared now; key it per variant).
  - Register them in CLIPS (2234) and PAIRS (1875).
  - Add them to audit_batches.py 'fight', audit_cliplen.json and audit_live.py shoots.
  - Import with import_story_anims.py.
  - Per the user's rules: pose every finger, contacts by IK, and a Blender pass on the real Eric/Mia bodies.
- Dev words: extend `takedown=` / `stealthkill=` with an optional variant (e.g. `stealthkill=6,v2`) so each one can be filmed on purpose.

Files: C:/Users/moham/Documents/Unreal Projects/Game/Source/Game/Player/SurvivalCharacter.cpp, C:/Users/moham/Documents/Unreal Projects/Game/Source/Game/Player/SurvivalCharacter.h (640-645), C:/Users/moham/Documents/Unreal Projects/Game/Source/Game/Player/SurvivalAnimInstance.cpp, C:/Users/moham/Documents/Unreal Projects/Game/Source/Game/Player/SurvivalAnimInstance.h, C:/Users/moham/Documents/Unreal Projects/Game/Source/Game/Story/SurvivalStoryNPC.cpp, C:/Users/moham/Documents/Unreal Projects/Game/Source/Game/Story/SurvivalStoryNPC.h, C:/Users/moham/Documents/Unreal Projects/Game/Source/Game/Story/SurvivalGuardBrain.cpp, C:/Users/moham/Documents/Unreal Projects/Game/Source/Game/Enemies/SurvivalZombie.cpp, C:/Users/moham/Documents/Unreal Projects/Game/Source/Game/World/SurvivalShopkeeper.cpp, C:/Users/moham/Documents/Unreal Projects/Game/Source/Game/Player/SurvivalPlayerController.cpp, C:/Users/moham/Documents/Unreal Projects/Game/Tools/Anim/make_story_anims.py, C:/Users/moham/Documents/Unreal Projects/Game/Tools/Anim/import_story_anims.py, C:/Users/moham/Documents/Unreal Projects/Game/Tools/Anim/audit_batches.py, C:/Users/moham/Documents/Unreal Projects/Game/Tools/Anim/audit_live.py, C:/Users/moham/Documents/Unreal Projects/Game/Tools/Anim/audit_cliplen.json

## blender-pipeline
BLENDER PIPELINE: what I found (read only; nothing was edited, built or run)

1. Blender install and the headless command
- Blender 5.2 (5.1 is also installed): `C:/Program Files/Blender Foundation/Blender 5.2/blender.exe`.
- Standard form, from the script headers (e.g. make_story_anims.py:2-3, make_kiss_anims.py:2, make_c01_anims.py:5):
  `"C:/Program Files/Blender Foundation/Blender 5.2/blender.exe" --background --python Tools/Anim/<script>.py -- <args>`
- The Plant prop scripts also pass `--factory-startup` (make_generator_props.py:4-6).
- Every script reads its own arguments after `--` (sys.argv) and starts with `bpy.ops.wm.read_factory_settings(use_empty=True)`.
- Arguments per script:
  - make_story_anims.py: `-- [Clip ...] [--photos] [--at=1,10,34]`. With no clip names it builds every clip.
  - Cinematic scripts (c01, walter, menu, boiler, sun, tower, cup): `-- [--quick] [--photos] [--export]`.
  - kiss: `-- [--photos] [--export] [--raw]`. c15: `-- [--look] [--photos] [--export]`.
  - make_gear.py: `-- Eric|Mia [--photos]`.
  - make_ladder.py: `-- 23 9` (lengths in metres).
  - Plant props: `-- [--photos] [--export] [--nobake] [--only=A,B] [--tridebug]`.

2. The two rigs clips are keyed on
A) Gameplay clips: Lyra UE5 mannequin skeleton
- Source rig: Assets_Source/Anim/SKM_Manny.fbx, written by Tools/Anim/export_manny.py.
  - export_manny.py exports the anim MM_Unarmed_Idle_Ready together with its skeleton (export_preview_mesh=False). A SkeletalMesh export asserts headless.
  - Run: `UnrealEditor-Cmd.exe Game.uproject -run=pythonscript -script=<abs>`.
- make_story_anims.py:28-31 imports it and keys the armature's pose bones directly.
  - The idle's frame 1 is the BASE pose (lines 76-80); reset() restores it.
  - Space: armature space in cm, the figure faces -Y, its right side is -X, 30 fps (lines 9, 21).
  - Posing tools:
    - reach(): two-bone IK (line 130).
    - aim(), turn(): bone turns (lines 112, 121).
    - orient_hand(): sets the wrist, clamped to 65 deg (line 248).
    - grip_at(): closes the hand round a bar using the centre of the middle finger's curl (lines 225-246).
    - body(): whole-body poser (line 1594).
    - strike_pose / gear_pose / pick_pose / prone_* helpers.
  - check_wrists() flags any wrist bent past 75 deg. The run ends with "WRISTS ok" or a list of broken frames (lines 274, 2518).
  - key(frame) keys location + rotation_quaternion on every pose bone (line 289).
  - bdir()/tip() (lines 94-109) correct for left-side bones whose FBX tails point back at their parent (the 12-07 "left fingers curled backwards" bug).
- Clip registry:
  - CLIPS dict at line 2225: about 60 clips (TiedTree, LiftDoor, Climb*, Rope*, Draw/Stow Back/Holster/Bow, Melee*, Pick*, Takedown*, Use*, Carry*, Cover*, Prone*, HandFist, ...).
  - Tools/Anim/clips/*.py adds more (boats, boss_cover, car, deaths, home, ladder_zip, stance_land, useprops, water; 46 `CLIPS[...]` entries). They are exec'd into the script's own globals (lines 2502-2510). A broken file only loses its own clips.
- Pair clips: the PAIRS dict (line 1875) draws the partner red in photos; PAIR_Y = 32 cm.

B) Cinematic clips: the real MetaHuman bodies
- Tools/Anim/pairlib.py (shared since 2026-12-09) loads:
  - Assets_Source/Gear/Body_Eric.fbx / Body_Mia.fbx, written by export_hero_bodies.py (Eric = SKM_MHC_Dwight_BodyMesh, Mia = SKM_MHC_Eva_BodyMesh, plus Bomber_Eric and Top_Mia).
  - Faces from Assets_Source/Anim/Kiss/Face_*.fbx; the face rig follows the body through COPY_TRANSFORMS (pairlib.py:40-103).
- export_hero_bodies.py has to run in the full editor: `UnrealEditor.exe Game.uproject -ExecutePythonScript=<abs>`. The commandlet crashes on material baking. The script quits the editor by itself.
- Other bodies: pairlib.pawn() loads Character Creator rigs (Walter = CasualPackV2 Old2, Hailey = Kid2).
- Steps inside pairlib:
  - retarget() copies pack clips by bone name, scaling the pelvis by its height (line 164).
  - hand_to() / make_anchor() lay a hand on the other body using a BVH surface (lines 467-503).
  - drape_fingers() curls each finger until it lies 0.3-0.9 cm off the surface (line 402).
  - fix_arm() / measure_hinges() keep the elbow a pure hinge and put the forearm twist on the twist bones (lines 559-626).
  - seam_loop() blends a loop's ends (line 511).
- Input clips come from export_*_refs.py, run in the open editor (Saved/SurvivalNatureBake.txt = `exec py <abs>`):
  - export_kiss_refs: Romantic pack.
  - export_c01_refs: 200+ Camp log sits, MC_Core_Motion kneels, plus the stone mesh.
  - export_c15_refs, export_school_refs, export_walter_refs, export_prologue_refs.
- Outputs:
  - Assets_Source/Anim/<Scene>/Out/AS_<Scene>_<Eric|Mia|Walter|Hailey>.fbx.
  - numbers.txt (offsets that the sequence scripts read).
  - Per-frame prop JSONs (gun_walter1.json, cup_ap2.json, photo_tower.json, ...) holding the prop in the actor's mesh space, UE cm / deg.

3. Hand-shape library (make_story_anims.py:33-64, 159-213)
- export_grip_refs.py (in the editor, or headless with -run=pythonscript) exports clips with known-good hands to Assets_Source/Anim/Ref/*.fbx:
  - zipline2: 3DPlatformerGameBundle Two_Handed_Zipline_Anim.
  - pulley, topulley.
  - guard: BoxingAttacks KB_Guard_T (the boxer fist).
  - rifle / pistol: Lyra MM_*_Idle_Hipfire.
  - grenade: MM_Rifle_GrenadeToss.
- _ref_hands() reads the local finger quaternions at frame 1. REF_HANDS = {'zipline': zipline2, 'fist': guard}.
- _shape_quats() turns those into named shapes:
  - fist = the boxer's fist exactly.
  - relaxed = a per-finger share of the fist (RELAX_T: thumb 0.3, index 0.28, middle 0.33, ring 0.38, pinky 0.43).
  - open = 0.12; reach = 0.2; press = 0.08.
  - wrap = zipline slerped 0.6 toward the fist; zip = 0.35.
  - hook / lift / clasp = relaxed mixed toward zip at 0.85 / 0.75 / 0.7.
  - blend_shape(a, b, t) mixes any two shapes. Named blends:
    - GUN_GRIP = wrap->fist 0.3 (line 1133).
    - PINCH = relaxed->fist 0.55.
    - TOOL_GRIP = 0.45 (TOOL_GRIP_L = 0.75).
    - BOW_FIST = 0.55.
    - APPLE / BERRY / CUP / FOOD / BOTTLE (lines 1494-1497, 1796-1797).
- hand_shape(s, shape) sets every finger, thumb and metacarpal bone (user rule: all finger joints, every clip).
- AS_HandFist (line 2034) is both fists only. SurvivalAnimInstance loads it (/Game/Survival/Animations/Story/AS_HandFist, SurvivalAnimInstance.cpp:667) and lays it over the bought RT_ strikes (ApplyFists).

4. FBX export from Blender
- Gameplay clips, make_story_anims.py export() (line 2486):
  - Sets scene fps back to 30; importing the 60 fps refs had halved every clip.
  - Selects the armature only and writes Assets_Source/Anim/AS_<Clip>.fbx with `export_scene.fbx(use_selection=True, object_types={'ARMATURE'}, add_leaf_bones=False, bake_anim=True, bake_anim_use_all_actions=False, bake_anim_use_nla_strips=False, bake_anim_force_startend_keying=True, bake_anim_simplify_factor=0.0)`.
- Cinematics, pairlib.export_clip() (line 527): the same options, but the armature is renamed exactly 'root' and written at the origin (base_matrix), because the sequence places the actor.
- Naming: AS_<Clip> for gameplay; AS_<Scene>_<Hero> for cinematics; SM_<Name> for props.

5. Import into Unreal (all Python, headless with the editor closed unless noted)
- Gameplay clips: Tools/Anim/import_story_anims.py.
  - Run: `UnrealEditor-Cmd.exe Game.uproject -run=pythonscript -script=<abs> -unattended -nullrhi`.
  - Takes every Assets_Source/Anim/AS_*.fbx onto skeleton /Game/Characters/Shared/Mannequin/Meshes/SK_Mannequin.
  - Destination: AS_Climb*/AS_Rope*/AS_Ladder* go to /Game/Survival/Animations/Climb, everything else to /Game/Survival/Animations/Story.
  - Options: FBXIT_ANIMATION, import_bone_tracks, FBXALIT_EXPORTED_TIME. The old asset is deleted first.
  - To import only some clips: put the names in Saved/ImportStoryAnims_only.txt. Report: Saved/ImportStoryAnims.txt.
  - The MetaHuman and NPC skeletons play these as compatible skeletons. C++ loads them by path (SurvivalAnimInstance.cpp:667, 839, 1004-1109, ...).
- Cinematics: Tools/Anim/cine_import.py import_all(), called by import_kiss/c01/c15/school/walter/menu/prologue_anims.py.
  - Each <name>_<Hero>.fbx goes onto that body's skeleton (BODY map: Dwight, Eva, CasualPackV2 Old2, Kid2) at /Game/Survival/Animations/Cinematic.
  - enable_root_motion is set to False.
  - retarget_source_asset is set to the hero's own body mesh. Without it Eric's head sat 27 cm too high.
  - import_props() brings static props (SM_*, cm, origin = grip/base) into /Game/Survival/Props/Cinematic.
  - Run these in the open editor through `exec py` in Saved/SurvivalNatureBake.txt, or headless with -run=pythonscript (import_prologue_anims.py:4).

6. Testing in the game (dev words in Saved/SurvivalDevStart.txt, read at SurvivalPlayerController.cpp:155)
- clipat=N:Clip[@Rate][;...] (SurvivalPlayerController.cpp:1405-1443):
  - Plays /Game/Survival/Animations/<Folder default Story>/<Clip> through ASurvivalCharacter::DevPlayClip N s after landing.
  - Default rate is 1.25. `Folder/Clip` picks another folder.
  - It plays the clip as an UPPER-BODY action. Full-body and timed clips need audit_live.py instead.
- rec=FPS recfrom=S recto=S (lines 641-684):
  - Steps a fixed 1/FPS through time dilation.
  - Writes Saved/DevShots/Rec/Rec_NNNNN.png, or C<k>_NNNNN.png per camera.
  - Wait for "rec done" in the log.
- followcam=D,H,YO[,FOV[,LZ]];... (lines 685-720): cameras that ride with the survivor; with rec= the frames take the cameras in turn.
- Also: cine=N:Name, guardhit=, camshot=/camshotland, keyseq=, slomo.
- Recipe from the memory file anim-audit-recipe.md:
  - Dev line: `pick freeplay goto=3257,3316 noon rec=10 recfrom=8 recto=19 followcam=380,30,35,45,10;380,30,95,45,10 clipat=9:AS_PickHigh;12.5:AS_PickBush`.
  - Hands close-up camera: `followcam=260,20,15,40,25;...`.
  - Afterwards delete the txt and run `git checkout -- Saved/SaveGames/*.sav`, because a `pick` run overwrites the tracked saves.
- Batch tool: `py -3 Tools/Anim/audit_batches.py list|run <batch> [survivor]|sheets <batch>`.
  - 8 batches of 8 clips: carry, stow, melee, use, fight, dodge, climb, rope (audit_batches.py:19-30).
  - Launches `UnrealEditor.exe Game.uproject Map_World -game -windowed -resx=1280 -resy=720 -log=Audit_<batch>.log` (line 85) with the line built at line 78.
  - Motion blur is turned off; short clips are slowed to last 3 s (lengths in audit_cliplen.json).
  - ffmpeg tiles one 4x2 sheet per clip into Saved/AnimAudit/<batch>/<Clip>.png.
  - Saves are restored afterwards.
- `py -3 Tools/Anim/audit_live.py run <choke|knife|strikes|climb|gap|rope|cover|facegain..>` films clips the way the game really plays them (takedown=, stealthkill=, keyseq=). Sheets go to Saved/AnimAudit/live/.
- Blender-side checks:
  - make_story_anims.py `--photos` or `--at=` renders Workbench stick-figure rods (photos() at line 2422): front/side/back/q_fl/q_fr/top, plus hand close-ups hand{l,r}_{front,out,top}. Output: Saved/AnimPhotos/<Clip>_<frame>_<view>.png.
  - Cinematic photos go to Saved/KissPhotos, Saved/MenuPhotos, and so on.

7. Props modelled in Blender
- Gun gear: Tools/Anim/make_gear.py (400 lines).
  - Loads Body_<Hero>.fbx. U = 1 or 0.01, detected from the body height.
  - Fits strap ribbons by raycasting from inside the body to its skin, then pulling them taut. Weights come from the body under the strap. A "Bulky" shape key adds +3 cm for thick tops.
  - Exports SK_Sling_<Hero>.fbx and SK_Belt_<Hero>.fbx (armature + mesh, bake_anim=False; line 270).
  - Exports SM_HolsterPouch.fbx (global_scale=0.01, axis_forward='X', axis_up='Z'; line 374). Photos go to Saved/GearPhotos.
  - Import: Tools/Anim/import_gear.py (commandlet) brings them into /Game/Survival/Gear.
    - The skeletal meshes use the body's skeleton; update_skeleton_reference_pose is False.
    - SM_HolsterPouch is imported as a static mesh.
    - M_GearStrap is a duplicate of BasicShapeMaterial with used_with_skeletal_mesh set.
  - There are no textures: the game uses MIDs (webbing / leather) in ASurvivalCharacter::UpdateGunStraps.
- Purifier-plant props: Tools/Plant/make_{generator,control,outside,tower}_props.py (about 1700-2000 lines each).
  - Modelled in metres from bmesh primitives (box, cyl, ring, gear, pipe, blade, bolts, boolean holes).
  - Procedural Principled materials per KIND: paint, steel and others, with rust, edge wear, dust, AO and bevel nodes.
  - finish() joins the parts, removes doubles, smooths, and marks edges sharp at 40 deg.
  - uv_unwrap(): smart_project, with small bits weighted down through a 'uvw' face attribute.
  - bake() renders in Cycles (16-48 samples, GPU if available, margin 12) at 4096 or 2048 px per prop (e.g. lines 1872-1873):
    - T_<Name>_BaseColor (sRGB), Roughness, Metallic: EMIT bakes.
    - Normal: tangent space, OpenGL +Y.
    - AO.
  - Export: `export_scene.fbx(object_types={'MESH'}, global_scale=1.0, apply_unit_scale=True, apply_scale_options='FBX_SCALE_ALL', axis_forward='-Z', axis_up='Y', mesh_smooth_type='FACE', use_tspace=True, path_mode='STRIP')` (line 854).
  - Output: Assets_Source/Plant/<Name>/<Name>.fbx + .blend + the textures + sockets.json + _record.json (size_cm). Photos and log go to Saved/PlantPhotos/<group>/.
  - Import: Tools/Plant/import_plant.py.
    - Run: `UnrealEditor-Cmd.exe Game.uproject -run=pythonscript -script="<abs>/Tools/Plant/import_plant.py" -unattended`. Env PLANT_ONLY="A B" limits it to those folders.
    - Creates /Game/Survival/World/PurifierPlant/<Name>/SM_<Name> (was Survival/Plant until reorg stage 12b) plus MI_<Name> on master /Game/Survival/Tripo/M_TripoPBR, with the textures in Textures/. The normal map gets flip_green_channel=True.
    - Checks the size against size_cm and re-imports a mesh that is off by x100.
    - Collision: the BIG set gets complex-as-simple, small parts get a convex hull. Report: Saved/PlantImport.txt.
- Cinematic hand props (notebook, pencil, bag, bandage, mother photo + T_MotherPhoto.png): written by make_boiler/sun/tower/cup_anims.py to .../Prologue/Out/SM_*.fbx and imported with cine_import.import_props.
- Ladder: Tools/Blender/make_ladder.py builds SM_LadderSteel_<m>m.fbx with a UCX_ collision box into Assets_Source/Props/Ladder. Tools/Imports/import_ladders.py brings it in.

8. Other related scripts
- Tools/Anim/set_gun_points.py (commandlet): sets each gun's reload points.
- probe_ladder_rungs.py, turn_c15_chair.py, assign_melee.py, live_grid.py, audit_strip.py.
- Tools/Imports/tripo_*_prep.py and mixamo_add_skin.py are Blender-side prep scripts for imported Tripo and Mixamo assets.

Key paths
- C:/Users/moham/Documents/Unreal Projects/Game/Tools/Anim/make_story_anims.py
- C:/Users/moham/Documents/Unreal Projects/Game/Tools/Anim/pairlib.py
- C:/Users/moham/Documents/Unreal Projects/Game/Tools/Anim/import_story_anims.py
- C:/Users/moham/Documents/Unreal Projects/Game/Tools/Anim/cine_import.py
- C:/Users/moham/Documents/Unreal Projects/Game/Tools/Anim/export_grip_refs.py
- C:/Users/moham/Documents/Unreal Projects/Game/Tools/Anim/audit_batches.py
- C:/Users/moham/Documents/Unreal Projects/Game/Tools/Anim/audit_live.py
- C:/Users/moham/Documents/Unreal Projects/Game/Tools/Anim/make_gear.py
- C:/Users/moham/Documents/Unreal Projects/Game/Tools/Anim/import_gear.py
- C:/Users/moham/Documents/Unreal Projects/Game/Tools/Plant/make_generator_props.py
- C:/Users/moham/Documents/Unreal Projects/Game/Tools/Plant/import_plant.py
- C:/Users/moham/Documents/Unreal Projects/Game/Assets_Source/Anim/Ref/
- C:/Users/moham/Documents/Unreal Projects/Game/Source/Game/Player/SurvivalPlayerController.cpp (lines 641-720 and 1405-1443)

## CRITIC
CORRECTIONS AND ADDITIONS TO THE SIX AREA MAPS (read only; I checked the claims against the code)

Most line references in all six maps check out: Evaluate order (SurvivalAnimInstance.cpp:1774-1784), GunAnimsFor :56, UpdateGunLocomotion :140, ApplyLeftHand :241, StartReloadPath :381, UpdateHeldGrip SurvivalCharacter.cpp:2619, the cover functions SurvivalCharacter.cpp:1066-1216, TryStealthKill :3918, CanBeTakenDown SurvivalStoryNPC.cpp:146, and the Blender line numbers in make_story_anims.py. The errors and gaps are below.

A. WRONG OR IMPRECISE CLAIMS

1. Stealth, the biggest error. The chokehold is NOT quiet. StartChokehold (SurvivalGuardBrain.cpp:254-255) sets bChoked and then calls Fall(By) with a non-null By. Fall (:1205-1236) then:
   - calls Shout(GS_Down);
   - drops loot (AmmoRifle, Token, Bandages);
   - because By is set, sets bProvoked = true and calls CallOthers(By) (:1231-1235).
   CallOthers (:665-695) provokes every same-side guard within 45 m that is not down or hidden. Guards that are on duty and can see the player go straight into combat (EnterCombat). The others become Alerted, walk to the player's position and shout GS_Alert.
   - So any new takedown variant must pass nullptr (or a quiet flag) to Fall, or the gang is alerted every time.
   - bChoked is never cleared: there is no `bChoked = false` in Source, and ComeBack (:1238) does not reset it. A guard that comes back and is later shot falls with AS_TakedownVictim again.

2. Gun-carry, first person. "Strafe clips only show while aiming, in practice always Fwd" is true only in third person. In first person, ApplyViewMode (SurvivalCharacter.cpp:~1575) sets bUseControllerRotationYaw = true. UpdateGunFacing (:1562) is third-person only. So first person faces the camera and does play the Bwd/Left/Right walk and jog clips.
   - First person is the full MetaHuman body with the camera at FirstPersonEyeOffset (SurvivalCharacter.h:460). There is no separate arms mesh. SurvivalOutfitComponent::SetFirstPerson (:251) only hides head pieces.

3. Gun-carry, UpperMask. The bone spine_02 itself is weighted 0.7, its children 1.0, and spine_01 0.35 (SurvivalAnimInstance.cpp:2091-2100). The map said spine_02 is 1.

4. Gun-carry, "IdleBreak clips unused". Guards do use MM_Rifle_IdleBreak_Scan (SurvivalGuardBrain.cpp:62-64, pose 8). Guards also use MM_Rifle_Reload (:65-67, pose 9). Only the player never uses IdleBreak.

5. Gun-carry: "GunPoints for 31 guns". set_gun_points.py has 29 entries, not 31. The bow is not among them.
   - The points come from the skeletal twins' joints (SKM mesh space). StartReloadPath subtracts GripPoint, which is set in the static mesh's space (SurvivalAnimInstance.cpp:384, :443).
   - UNVERIFIED: that the SM_ and SKM_ meshes share a pivot and axes. If they don't, every reload path is offset.

6. Gun-carry: "No left-hand IK on pistols". That is true only for the carry (LeftHandWeight, :923). ApplyLeftHand runs whenever LeftPath != None (:243), so pistols do get left-hand IK during their reload path.
   - Frame 3 keys mean "the clip's own support hand" and fade the IK out there (:315-317, :347-349, Rest = 3 for pistols at :389).
   - Snipers also run a left-hand Bolt path after every shot (:788-794, keys at :303-307). The map left this out.

7. Reload map: "ServerFire reloads by itself when empty (cpp:387, :451-454, :620)" is wrong.
   - :387 is AIFireAt, used by the companion.
   - :454 is FireOnce on the client, which calls Reload().
   - :620 is only the bow's auto-nock.
   - ServerFire itself only returns when the gun is empty (:585-589).

8. Reload map. ReloadTime is fixed per gun whatever the round count (ServerReload_Implementation :762).
   - A shotgun mimes exactly 3 shells (StartReloadPath :420) but FinishReload (:766-781) fills the whole tube.
   - CancelReload (:784) clears the timer and bReloading on the server only. It sends no multicast; clients drop the path once bReloading replicates (AnimInstance :897-901).

9. Casings, an added risk. The shell burst spawns with HeldMesh's rotation (SurvivalFirearmComponent.cpp:849). The held gun's frame is MakeFromYZ(forward, up) (SurvivalCharacter.cpp:2696), so mesh +X is the survivor's LEFT. StartReloadPath's comment confirms "X = the survivor's left" (:383).
   - If the NS_Ejection systems throw along local +X, casings fly out to the left. Real guns eject right. Needs a look in game.
   - The port is also at barrel height (MuzzleOffset.Z) and 25% of the barrel length forward. That is a guess, not the real ejection port.

10. Cover map, an addition. The cover branch (SurvivalAnimInstance.cpp:1626-1659) replaces only the base locomotion. With a long gun in cover:
   - bAimPose stays true and bLeftHand has no cover check (:923-927), so the left-hand IK pulls the left palm off the wall press onto the fore-end;
   - ApplyAimPitch still bends the spine;
   - UpdateHeldGrip points the gun along the actor's yaw, which in cover faces the wall (UpdateCover :1211-1214), so the barrel points into the wall.
   This is inferred from the code, not seen in game. CanTakeCover also accepts bWantsToCrouch, not only bIsCrouched (:1069).

11. Bow map:
   - DA_Item_Bow was cloned from DA_Item_Gun_Pistol01 (make_bow_items.txt:5). set_gun_points.py later wrote reload points only into the 29 gun assets. Points copied with the clone don't matter: GunAnimsFor and the reload branch exclude Bow (:815).
   - tripo_set10_items.py:54-60 confirms the bow is placed by HeldOffset with GripPoint zero.
   - GetGearSlot's bow branch (:6062-6071) uses Gun->GripPoint, which is zero, and ignores HeldOffset. The draw blend (:2654-2661) uses a grip guessed from the bounding box. So the back slot, the draw blend and the in-hand pose each use a different grip rule.

B. CONFIRMED HIGH-IMPACT RISKS
- Zombie knife kill: FindTarget (SurvivalZombie.cpp:962-993) hears any survivor within HearRange (550 cm, .h:61) times the weather scale, in any direction and with no stance check. Think re-targets every 0.25 s (:1029) and sets bChasing (:1103). TryStealthKill rejects zombies that are IsChasing (SurvivalCharacter.cpp:3933). So a real sneak-up from more than 120 cm will almost always fail outside heavy weather. Confirmed in code; needs a hands-on test.
- Guard sight: Reach = max(1200, 4000 x StanceScale x NightScale) (SurvivalGuardBrain.cpp:581-582, also :985). Crouching never brings it under 12 m. There is no hearing of footsteps.

C. MISSED SYSTEMS AND FILES
1. Companion AI (Player/SurvivalCompanion.h/.cpp). The other hero is AI in solo play. It fires through Firearm->AIFireAt (:559) and AIStopAiming (:588), and reloads through AIFireAt (FirearmComponent :387). It uses the same anim instance and grip code, so changes to gun carry, reload, casings and cover affect it too. It is also a stealth factor: it attacks zombies near either hero, though it "never starts a fight with a gang" (header comment).
2. Guard gun pose: the rifle's hand offset is GRifleGrip, adjustable with the dev word `guardgun=` (SurvivalGuardBrain.cpp:48-49). Guards walk at 170 and jog at 360 (:45-46) with MM/MF Rifle clips. Any takedown victim has to blend out of these.
3. Takedown while holding a gun or bow: CanBeTakenDown has no weapon check. PlayTakedown (SurvivalCharacter.cpp:3786) leaves the held mesh in the right palm. Left-hand IK switches off during actions (:926), but the gun stays rigid in the palm through the choke. Inferred: it will clip into the victim.
4. Sprint speed: the gun does not change sprint speed (SurvivalMovementComponent.cpp:86-94); only aiming caps it, at 0.55 x walk. Wading (Wade) also scales speed.
5. Shotgun shells: the Shotgun kit has CycleDelay 0.35 and the Sniper 0.45 (FirearmComponent :134, :143). The shell burst still spawns at the moment of the shot (:845-850); only the casing sound waits 0.45 s + CycleDelay.
6. Unverified for all of the above: the working tree has uncommitted edits in SurvivalPlayerController.cpp, SurvivalHUD.cpp, SurvivalGameMode.cpp, SurvivalStrings.inl and SurvivalStoryProp.cpp (git status). Line numbers in those files may drift. SurvivalCharacter.cpp, SurvivalAnimInstance.cpp and SurvivalFirearmComponent.cpp are unmodified.

D. SMALL CONFIRMATIONS AND OTHER DETAILS
- metahuman_base_skel.uasset contains the "SK_Mannequin" string 4 times, which supports the compatible-skeleton claim.
- Lyra has no sprint clips; only Jog, plus Start/Stop/Pivot in Content/Characters/Shared/Mannequin/Animations/Locomotion/Rifle.
- AS_CoverLowRifle and SM_Quiver are referenced by no other asset (a byte search of Content/Survival found only the assets themselves). Their only code mention is Tools/Anim/clips/boss_cover.py:270-271, a Silas (gang boss) file, which hints the gun-cover clips may have been meant for NPCs.
- Assets_Source/Anim/Ref holds only grenade, guard, pistol, pulley, rifle, topulley and zipline2 .fbx files. There is no reload or sprint reference.
- Both the MuzzleOffset flash and the shell are on HeldMesh: the flash is attached (SpawnSystemAttached, :838), the shell is not (:849). This matches the reload map.

Key files: C:/Users/moham/Documents/Unreal Projects/Game/Source/Game/Story/SurvivalGuardBrain.cpp, C:/Users/moham/Documents/Unreal Projects/Game/Source/Game/Player/SurvivalAnimInstance.cpp, C:/Users/moham/Documents/Unreal Projects/Game/Source/Game/Player/SurvivalCharacter.cpp, C:/Users/moham/Documents/Unreal Projects/Game/Source/Game/Player/SurvivalFirearmComponent.cpp, C:/Users/moham/Documents/Unreal Projects/Game/Source/Game/Player/SurvivalCompanion.cpp, C:/Users/moham/Documents/Unreal Projects/Game/Source/Game/Enemies/SurvivalZombie.cpp, C:/Users/moham/Documents/Unreal Projects/Game/Tools/Anim/set_gun_points.py, C:/Users/moham/Documents/Unreal Projects/Game/Tools/Anim/clips/boss_cover.py, C:/Users/moham/Documents/Unreal Projects/Game/Tools/Imports/tripo_set10_items.py