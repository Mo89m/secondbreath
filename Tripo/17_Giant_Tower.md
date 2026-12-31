# 17. The giant air-filtering station (build brief)

2026-12-26. Replaces section A of `16_Purifier_Plant.md` (the 27 m tower). One station per 1 km block, sixteen in all.
Builder script: `Tools/Plant/make_giant_tower.py`. Parts we own: `Saved/PlantKit/kit.json`.

The owner's order: huge, complex, many fans, a beautiful engineered geometric form that says AIR FILTERING STATION, a whole industrial complex, and REAL walls, metals and floors.

---

## 0. The decision

**Base design: the octagon with buttress frames (design 1). Air path and drama: design 2.** One machine, one breath, bottom to top:

1. **Dark, louvred, dirty trunk** (z 0 to 54): draws in the 50 m of dirty air, all round.
2. **Black throat** (z 54 to 57.5): the clear cut between dirty and clean.
3. **Pale fan head** (z 57.5 to 91.5): eight faces, two giant 9 m fans on each, then a terrace and a set-back top storey with a 7 m fan on each. Four 7 m stacks on the roof.

**Second version, after the first look (2026-12-26).** One straight pillar became a stepped form: a belt of 3 m fans under a truss (z 30-38), one tall bay (z 38-54), columns that end under the head, a terrace, a crown that flares, four 2.2 m clean-air ducts down the diagonal faces, two side stacks of different height, a crane.

| Taken from | What |
|---|---|
| Design 1 | Octagon inside a 14 m radius; free-standing buttress columns; hopper level you look up into; roof plant on the hall; filter house with a passage; dirty/clean told by colour |
| Design 2 | One path: in low, out high; trunk that steps OUTWARD with fans in the soffit; giant fan walls; portal legs over the queue; one red blade tip per rotor; shutdown from the top down; ash curtains |
| Dropped: two "lungs" | It blew clean air out BELOW a dirty intake and drew the upper intake from 52 to 76 m, above the 50 m dirty layer |
| Dropped: the 28 m square | Its corners stood 18.4 m from the axis (limit 14) |
| Dropped: silos 17 m and stacks 26 m at y +14.6 | Outside the 14 m radius above 9 m. Silos are now under 9 m; the stacks stand on the hall roof |
| Changed: base at x -7 with the pipe rack | The rack is 6.0 m long (x -10.7 to -4.7), so it would pierce the wall. The base has an open pipe bay for it |

A grey block-out of exactly these numbers was tested by script against the place limits (0 vertices outside) and looked at from the gate, from the street and from 180 m. It reads at once as "air goes in below, comes out above".

---

## 1. Axes, limits, fixed numbers

**All coordinates in this document are UNREAL axes, metres from the tower axis**: hero side (film gate, queue) = **-y**, plant hall = **-x**, east kerb = +x, service side = +y, ground z 0.

**In Blender y is negated: Blender = (x, -y, z). The hero side is therefore modelled at Blender +Y.** (The old "front = Blender -Y" rule would put the front at Unreal +y, away from the gate. Do not turn the finished thing 180 degrees: that also swaps the hall side.) First import test: a block with one bump at Unreal -y and two at -x.

Words: `az` = azimuth in Unreal, 0 = +x, 90 = +y, 180 = -x, **270 = -y hero**. Faces k = 0..7 at az 45k. Corners at az 22.5 + 45k. `p` = distance from the axis to a face plane. `R` = distance from the axis along a corner line. `l` = sideways along a face.

| Limit | Value | Used |
|---|---|---|
| Below z 9 | x within 7.0; y within 12.0 (main), 19.0 (wings) | x 7.0; y 11.9; 19.0 |
| Above z 9 | 14.0 m from the axis in every direction, a true radius | just under 14.0 (side stacks, status lamps) |
| Hall roof | z 8.6 to 18.6, x -12.3 to -32.3, y within 6 | x -14.5 to -32.1, z to 18.6 |
| Lane, hall to base | 5.3 m, roller door | free, nothing below z 9 |
| Height | 80 to 110 | roof lip 99.5, side stacks 99.0 and 104.6, masts 106.4 |

Stack: **base 0-9, knee 9-14, trunk stage one 14-30, fan belt 30-38, tall bay 38-54, throat 54-57.5, head 57.5-81.5, terrace 81.5, top storey 81.5-91.5, crown 91.5-99.5, masts to 106.4.**

Two rhythms only: the 45 degree bay, and the floor (8 m in the trunk, 12 m in the head). Pipes, cables, lift and ladders live in the eight corner risers, never scattered over the faces.

---

## 2. The main structure

### M01 Base house, z 0-9 (`SM_GT_Base`, needs true collision)
- Body x ±7.0, y ±8.0. Concrete plinth z 0-1.2, 60 mm chamfer, form-board joints every 1.2 m, buffer kerb. Steel above. Frames at y ±2.3 and ±7.3. Transfer girder z 7.8-9.0 all round (the side knees land on it at y ±5.3).
- **Hero face (y -8):** portal in the middle, x ±2.5, z 0-5.4, 1.5 m deep, two steps, steel double door 2.4 x 2.6 m, gauge board, lamp. Each side (centre x ±4.5) a 3.4 x 6 m bay: **one 3.0 m intake fan** behind a bird screen (centre z 5.4), louvres below it z 1.2-3.6. Over the portal **five 1.2 m clean-air fans** in a row in a hood that hangs from the girder, clear of columns and lintel (y -8.62, z 7.55), tilted 30 degrees down: this is why people queue here. Their air comes down the two front ducts and through the box duct on the roof deck.
- **+y face:** same two 3.0 m fans; a plain steel door in place of the portal; no clean-air row.
- **East face:** louvre field y -7 to +7, z 1.2-7.2, cartridges visible 0.35 m behind the blades.
- **West face:** louvre field y -7 to +2.3. **Open pipe bay y +2.9 to +6.1, z 0-5.2, 2.6 m deep** (back wall at x -4.4) for the existing pipe rack: three flanged ports in the back wall at y +4.5, z 3.0-3.8.
- Roof deck z 9.0 (diamond plate) round the clean riser, kit railing on every edge.
- Doors are closed set dressing. There is no walk-in interior in this version.

### M02 Legs and knees, z 0-14
- **Four portal legs** (`SM_GT_Leg`, one mesh, mirrored copies as their own meshes): box 1.9 x 1.8 m, x ±4.0 to ±5.9, y ±10.1 to ±11.9, concrete foot z 0-1.3 with 16 M36 anchor bolts, box girder above with stiffeners every 1.5 m. From z 9 they rake outward to the corner columns at z 14 (centre x ±5.2, y ±12.35). Clear way between a pair: 8.0 m wide, over 9 m high. **The queue stands between the legs, under the overhang.**
- The leg at (+x, +y) is hollow: the lift starts in it.
- **Four side knees:** box girders 1.2 m deep, 0.6-1.2 m wide, from the base's transfer girder (x ±7.0, y ±5.3, z 9) to the columns (x ±12.84, y ±5.32, z 14). Pin plates and ribs at both ends. Nothing of them below z 9 outside x ±7.

### M03 Hopper level, z 9-14 (`SM_GT_KneeRing`)
The ceiling people look up into, and the first proof of the machine.
- Clean riser: a smooth pale octagonal funnel, p 5.0 at z 9 widening to p 8.95 at z 14.
- **20 ash hoppers**, three per straight face at l -2.9, 0, +2.9, two on each diagonal face (the clean-air duct passes in the middle): mouth 2.8 x 1.4 m at z 13.8, spout 0.3 m at z 11.6 (on the +y and diagonal faces z 12.55). Each with rotary valve, vibrator motor and poke hatch. A 0.35 m ring screw conveyor joins the spouts and drops through the (-x, +y) leg.
- Ring girder: octagon p 12.2, z 13.0-14.0, ribs every 0.8 m; opened with a stiff frame for the four ducts.

### M04 Trunk stage one, z 14-30 (2 floors), louvre plane p 10.4
### M05 Trunk stage two, z 30-54: the fan belt (z 30-38) and the tall bay (z 38-54), louvre plane p 12.05
Floors (top of grating) z **14, 22, 30, 38, 46**.

**One shared bay, 32 places: `FilterBay`** with three brothers: `FilterBayOpen` x3 (a gate swung round, men at the cartridges), `FilterBayBare` x3 (a gate gone, a torn tarp), `FilterBayDuct` x4 (the clean-air duct leaves through it). Every place has its own tone and ash number. 7.4 wide x 8.0 high, origin bottom centre on the louvre plane. From outside inward:

| Depth from the louvre plane | Part |
|---|---|
| 0-0.30 | 18 blades, pitch 0.40, 45 degrees, 3 mm folded edges, in **three hinged gates** (2.4 m each) with hinges, handle, padlock; field z +0.3 to +7.5 |
| 0.30-0.65 | dirty space, ash lip and slope at the foot |
| 0.65-1.45 | cartridges, 0.30 m wide, 0.80 m long, pitch 0.38: 19 across x 18 high = 342 (own mesh `SM_GT_CartridgeBank`) |
| 1.45 | tube sheet; pulse-air header and valve row along the top edge |

Clean core behind the tube sheet: p 8.95 (265 m2) in stage one, p 10.6 (372 m2) in stage two.

- **Fan belt** (`FanBelt` x8, z 30-38): two 3.0 m intake fans to a face, over them a riveted truss 2.8 m deep, louvres behind it. It pushes air into the dirty space above and below.
- **Tall bay** (z 38-54): two louvre floors tied into one by 16 m posts (`TallPost` x32).
- **Clean-air ducts** (`DowncomerA/B`, 4): 2.2 m round, on the diagonal faces, from the clean core at z 27.2 down to a box on the base's roof. Behind each the walkway is 1 m deep and its rail goes round.
- **Side stacks** (`StackN` to z 104.6, `StackS` to z 99.0): 0.72 m, damp air of the dryers, up the east face.
- **Shell** (`SM_GT_TrunkA`, `SM_GT_TrunkB`): corner posts, floor beams, panel strips, inner walls.
- **The step, z 29.5-30:** a 1.65 m soffit (p 10.4 to 12.05) all round with **three 1.2 m intake fans per face, facing down**. Ash spouts 0.3 m between them.
- **Eight corner risers** 14-57.3: box R 11.2-12.55, 1.5 m wide, with a door 0.75 x 2.0 m at every floor. az 67.5 = **lift** (car 1.0 x 1.1 m, starts at the ground in the leg). az 112.5 = **caged ladder** with rest landings every 4 m. az 157.5 = ash downpipe. Others = pulse air, cables, water.
- **Eight buttress columns** (`SM_GT_Column`): box 0.6 x 0.6 m, R 13.3-13.9, z 13 to 57.4, **standing free of the wall**, held by tie beams at z 22, 30, 38, 46, 54; on top a crosshead that carries the head, with a fin up its corner. In stage one the gap behind them is over 1.3 m: deep shadow, the best line of the form.
- West bay of the first floor: swapped for the duct collar when the roof plant is there (W4).

### M06 Throat, z 54-57.5 (`SM_GT_Throat`)
Wall set back to p 11.0, dark. Inside, silencer splitters. Outside, ring walkway p 11.0-13.0 at z 54, compressed-air ring main 0.4 m, four air receivers 1.0 x 2.8 m (diagonal faces), switch cabinets. On the hero face the **control cabin**: 6.1 x 2.5 m, real glass (z 55.15-56.5), behind it a dim room with sloping desk, dials, screens, chairs, lockers, two ceiling lamps.

### M07 Fan head, z 57.5-91.5
Two storeys of 12 m, feet z **57.5, 69.5**: shell `HeadStorey` (x2), wall p 12.0. Inside stands the **dark core** (`HeadCore`, z 57 to 91): an eight-sided duct 6.6 m wide with a baffle to each corner, so that nobody sees the sky through two opposite fans. Then the **terrace** at z 81.5 (`Terrace`, p 10 to 12, railed, hatches at az 112.5 and 292.5) and the **set-back top storey** z 81.5-91.5 (`TopStorey`, wall p 10.0, two doors) with eight 7 m wall fans (`FanCell70W`, rotor p 10.45, z 86.6). On the terrace, north-west, a luffing crane (`Derrick`) that changes the fans.

**One shared cell, 16 times: `FanCell90`**, origin on the rotor axis at the rotor plane:
- Rotor plane p 12.45, centre 6.95 m above the storey foot.
- Shroud inner radius 4.54, outer 4.62, p 12.0-12.7. Bell-mouth lip out to radius 4.80 at p 12.95. Not wider: neighbours nearly meet at the corners.
- Guard: 12 radial bars and 5 rings, 25 mm, domed to p 13.15 in the middle.
- Behind: 9 stator vanes, three-arm motor bridge, motor pod 1.4 x 2.4 m, one lamp, one inspection platform.
- Under each cell a 2.1 m panel band with an access door 0.75 x 2.0 m at l 3.2 and the cell number F01-F24.
- Inside, a clean plenum; caged ladders on the inner side of the corners up to the terrace hatches; one more inside the top storey up to the roof deck (hatch at -3.5, +8.5). NO ENTRY FAN RUNNING.

### M08 Crown, z 91.5-99.5 (`Crown`)
Eight facets that flare OUT from p 10.0 to p 10.9 at z 97. Deck at z 94.5. **Four flared stacks** for 7.0 m fans at (±4.0, ±4.0), lips at z 99.5; their guards are clipped to the lip. Lifting eyes, a 3 m davit at +y.

### M09 Masts (`SM_GT_Mast` x4)
Lattice 0.4 m at (±7.2, ±7.2), z 94.5-106.4. Red lamp, rod, wind meter on one.

---

## 3. The complex: six optional modules

Each has its own origin (own bottom centre), its own on/off flag and its own entry in the module list. The main structure is complete without them.

| Module | Place | What |
|---|---|---|
| **W1 South filter house** `SM_GT_SouthHouse` | x ±7, y -12.6 to -19, z 0-8.4 | Two houses 4.4 m wide with a 5.2 m passage to the portal between them, bridge over it z 5.5-8.4 with a hoist rail. Four 3.0 m intake fans, side louvres. Walls: kit panels |
| **W2 Blower house** `SM_GT_BlowerHouse` | x -7 to +0.6, y +12.6 to +19, z 0-8.2 (fan rings to 8.9) | Compressors for the cleaning pulses, pump skids seen through an open bay, four 1.2 m roof fans, 0.6 m pipes into the base. Walls: kit panels, windows, doors, vents |
| **W3 Ash silos** `SM_GT_Silo` x2 | centres (+5.3, +14.4) and (+5.3, +17.3), 2.8 m wide, z 0-8.84 | Skirt, 60 degree cone, cylinder z 4.3-7.6, ladder with a cage from 2.35 m, railed platform at the roof hatch, level gauge, small bag filter, skip under the spout (2.2 m clear), ash pipe from the leg |
| **W4 Roof plant** `SM_GT_RoofPlant` + `SM_GT_RoofTrunk` | x -14.5 to -31, y ±5.5, z 8.6-18.0 on the hall roof | Grillage on posts standing on the hall's two long walls; filter house z 10.2-16.6; **eight 3.0 m fans in two rows** on top blowing down; cartridge doors with a walkway at z 11. Trunk 5.0 x 4.0 m, z 14.6-18.6, x -14.5 to -10.4, into the west bay |
| **W5 Damp-air stacks** (part of W4) | (-31.4, ±4.6), 1.4 m wide, z 8.6-18.6 | The only honest white steam: from the compressor dryers and the ash wetting screw |
| **FILM houses** `FilmHouse`, `FilmHouseW`, `FilmAshPipe`, 2 more `Silo` | x ±8.6 to ±13.6, y -13.6 to -4.6, z 0-8.8; silos to x 17.3 | Only for the film park, never in the game: they stand OUTSIDE the game's limits. Two low filter houses beside the queue, three 3.0 m fans each, a 1.9 m duct from each roof up into the hopper floor. Needs that ground cleared in the park |
| **W6 Bridge** | y +4.6, z 11 to 14 | From the roof plant's walkway up to the first trunk floor, passing the column line (-12.84, +5.32) on its inner side. If it cannot pass cleanly, end it at a ladder to the trunk floor |

Where: game squares, all six. **A2**: decide after a look (the gang post stands south of the plant); W1 off by default. **D4**: tower axis is set by its world position, check W4 against the hall. On several squares the city's ruins reach the south side: test W1's ground first. **Film park: W1 off (the gate is at y -17.5), W4-W6 off (no hall there); W2, W3 and FILM on once the ground is cleared.**

---

## 4. Fans

Four rotor meshes, spin axis at the origin. **Axis = the rotor's own Y; -Y = the way it looks (outward).** Unreal rotation for a horizontal fan at az: yaw = az - 270. Looking up: roll +90. Looking down: roll -90. Test one of each before writing the list.

| Rotor | Size | Blades | Hub | Triangles |
|---|---|---|---|---|
| `SM_GT_Rotor90` | 9.0 m | 7, wide, twisted 42 to 18 degrees | 2.4 m | 14,000 |
| `SM_GT_Rotor70` | 7.0 m | 6 | 1.8 m | 10,000 |
| `SM_GT_Rotor30` | 3.0 m | 6 | 0.9 m | 7,000 |
| `SM_GT_Rotor12` | 1.2 m | 5 | 0.36 m | 3,000 |

One blade of every rotor has a red tip band: the eye can follow it as it slows.

| Group | Size | Count | Place (x, y, z) | Looks | Air | Real rpm | Film rpm |
|---|---|---|---|---|---|---|---|
| HEAD_1 | 9.0 | 8 | p 12.45 at az 0,45..315; z 64.45 | outward | out, clean | 72 | 72 |
| HEAD_2 | 9.0 | 8 | same, z 76.45 | outward | out | 72 | 72 |
| HEAD_3 | 7.0 | 8 | p 10.45; z 86.6 | outward | out | 90 | 90 |
| CROWN | 7.0 | 4 | (±4.0, ±4.0, 97.5) | up | out | 90 | 90 |
| BELT | 3.0 | 16 | p 11.9; l ±1.8 on each face; z 32.86 | outward | in, dirty | 240 | 84 |
| SOFFIT | 1.2 | 24 | p 11.26; l -2.6, 0, +2.6 on each face; z 29.68 | down | in, dirty | 600 | 100 |
| GROUND | 3.0 | 4 | (±4.5, ±7.75, 5.4) | ±y | in | 240 | 84 |
| PORTAL | 1.2 | 5 | (-2.8, -1.4, 0, 1.4, 2.8; -8.62; 7.55) | -y, 30 degrees down (roll -30) | out, clean | 600 | 100 |
| **Main structure** | | **77** | | | | | |
| ROOFPLANT (W4) | 3.0 | 8 | x -19.2, -22.7, -26.1, -29.6; y ±2.15; z 17.4 | up (air goes DOWN) | in | 240 | 84 |
| SOUTH (W1) | 3.0 | 4 | (±4.8, -18.57, 4.6) looking -y; (±6.56, -15.8, 4.6) looking ±x | outward | in | 240 | 84 |
| FILM (film park only) | 3.0 | 6 | (±11.1, -13.17, 4.6) looking -y; (±13.17, -11.2 and -7.0, 4.6) looking ±x | outward | in | 240 | 84 |
| BLOWER (W2) | 1.2 | 4 | x -5.9, -4.5, -3.1, -1.7; y +17.6; z 8.58 | up | cooling | 600 | 100 |
| **Whole complex in the game** | | **93** | | | | | |

p to x, y: x = p cos(az) - l sin(az); y = p sin(az) + l cos(az). At p 12.45 the diagonal fans stand at ±8.80, ±8.80.

At 24 pictures a second the film speeds move each blade about a third of a blade gap per picture: no standing-still or backward effect. Every rotor gets a random start angle and ±4 percent speed.

---

## 5. The air path and its numbers

1. **In, low, on every side.** Ground louvres and fans z 1.2-7.2; louvre bays z 14-54. Together they cover the whole 50 m dirty layer.
2. **Dirty space.** Behind the blades the heavy ash falls to the lip, down to the hoppers, screw conveyor, silo, skip.
3. **Filters.** 32 bays x 342 = **10,944 cartridges**; the sixteen belt fans push air to the bays above and below them. Workers open a louvre gate from the walkway and change them. Pulses of compressed air knock the ash off.
4. **Core.** Clean air rises inside the tube sheets.
5. **Throat.** Silencers. Above this line nothing is dirty.
6. **Out, high:** sideways through 16 giants of 9 m and 8 fans of 7 m between 60 and 90 m, straight up through four stacks at 99.5 m. A small part goes down the four ducts to the people at the gate. The filters are under suction, so a leak goes in, never out.

**The block:** 1,000 x 1,000 x 50 m = 50,000,000 m3.
**Fan face, hubs taken off:** 16 x 59.09 + 12 x 35.94 = **1,377 m2** (intake fans are not counted: it is the same air).

| Air speed at the fans | Flow | One change of the block's air |
|---|---|---|
| 8 m/s | 11,010 m3/s | 76 min |
| 9 m/s | 12,390 m3/s | 67 min |
| **10.5 m/s, normal** | **14,460 m3/s** | **58 min** |
| 12 m/s, ash storm | 16,520 m3/s | 50 min |

Checks at 10.5 m/s:
- Intake face: 32 bays x 53.3 m2 less the four duct holes, the belt about 260 m2, about 195 m2 at the ground: about 2,130 m2 = 6.8 m/s. A stiff wind at the blades; it pulls coats and dust.
- Core speed: about 39 m/s at the top of the trunk. **39 m/s is very fast for a duct** (the 14 m radius forces it). Hence the silencers, the roar, and no people inside while it runs.
- Each cartridge about 1.3 m3/s: beyond a real one. This is the story's better filter.
- Pressure about 1,650 Pa, about **30 MW** a station (9 m fan 1.1 MW, 7 m fan 0.7 MW). This is why a cut line kills it.
- Ash at 10 mg per m3: about **12 tonnes a day**. Trucks and shovels every day.
- "One change" is not "clean": air mixes, so a block needs three or four changes.

These are design sums for a believable machine, not an engineer's calculation.

---

## 6. Materials: real surfaces only

One master material `M_GT_Surface`. **The exact formula, texture paths and numbers are in `Assets_Source/Plant/giant_tower_materials.json`**; the pictures use the same. Fifteen names, no others:

| Slot | Textures (`Saved/PlantKit/Surfaces`) | Tiles per metre | Tint (linear) | Roughness | Metal |
|---|---|---|---|---|---|
| `GT_Concrete` | T_ConcreteGrunge_BC / _N / _ORM, normal strength 0.35 | 0.333 | 0.71 0.777 0.755 | G x 0.95 | 0 |
| `GT_HullDirty` | T_PaintedMetal_BC / _N / _ORM (PostApoc) | 0.40 | 1.02 1.22 1.10 | G x 0.85 | 0 |
| `GT_HullClean` | T_Tiling_Weld_Metal_Albedo, T_PlainMetal_N, T_Metal_1_ORM | 0.50 | 1.00 0.985 0.92 | G x 0.68 | 0 |
| `GT_Ribbed` | T_Shutter_Tile_BaseColor / _Normal / _ORM | 0.333 | 1 1 1 | G | 0 |
| `GT_Structure` | T_Tiling_Weld_Metal_Albedo, T_PlainMetal_N, T_Metal_1_ORM | 0.80 | 0.27 0.315 0.335 | G x 0.80 | 0 |
| `GT_Galv` | T_PlainMetal_BC / _N / _ORM | 0.5 | 1.05 1.07 1.08 | G + 0.15 | 0.5 |
| `GT_Rust` | T_OldRust_BC / _N / _ORM | 0.5 | 1 1 1 | G | 0 |
| `GT_Glass` | none: thin clear pane, dusty (only `CabinGlass`, `BridgeGlass`) | - | 0.52 0.60 0.58 | 0.06 | 0 |
| `GT_Machine` | T_PlainMetal_BC / _N / _ORM | 0.5 | 0.30 0.40 0.46 | G + 0.12 | 0 |
| `GT_Blade` | T_Steel_1_B / _N / _ORM | 0.7 | 3.1 3.2 3.25 | G + 0.24 | 0.55 |
| `GT_Media` | T_Tarp_Albedo; pleats and sack folds are geometry | 1.0 | 1.2 1.1 0.9; soot by vertex B | 0.95 | 0 |
| `GT_Yellow` | as `GT_Structure` | 0.8 | 0.95 0.52 0.04 | G x 0.75 | 0 |
| `GT_Red` | as `GT_Structure` | 0.8 | 0.60 0.055 0.04 | G x 0.75 | 0 |
| `GT_Emissive` | none; colour and strength by instance | - | - | - | - |
| `GT_Ash` | T_ConcreteGrunge_BC, T_Dust_N (AbandonedCars pack), normal strength 0.58, no _ORM: drifts, heaps, sack fill. T_Dust at full strength reads as rock | 1.90 | 0.47 0.47 0.415 | 0.96 | 0 |

The first `GT_HullClean` (T_PaintedMetal_B at 0.25) read as plaster: do not go back to it. T_Concrete_Raw_Damaged read as modelling clay (its normal map wrinkles): do not go back to it either. Concrete is cast against boards: the joints, tie holes and broken edges are geometry, the lowest 20 to 35 cm are dusty (vertex B). The rust rule on concrete is 5 times as strong as elsewhere; ash never rusts. The normal map's strength is 0.8 where nothing else is written (`normal_strength` in the json). Vertex G near a sheet's edge knocks the paint off: bare steel, then rust. Two numbers per placed part: `tone` (0.84 to 1.10, multiplies the colour) and `ash`.

**Laying the UVs:** 1 UV unit = 1 m; the tiling above is in the material. V runs up.

**Vertex colours, painted by the script from the geometry**
- **R** ambient darkness: under walkways, behind columns, inside hoods.
- **G** rust and streaks: starts under bolts, brackets, hopper lips and louvre feet, runs down 0.5-3 m. Shown with T_OldRust, broken up by T_Leaking_3_M.
- **B** ash and dust: on tops and ledges, on the leading edge of every louvre blade, in soft fans beside the louvres.

**Dirt tells the story.** Ash is heavy at z 1-30, half at z 30-54, nearly none above the throat. Nothing sooty above z 57.5. Yellow only on rails, ladder cages and moving-part guards. No hazard stripes round openings: that was the old toy look.

**Kit parts keep their own Unreal materials.** Rails in yellow: `MI_Tiling_Ladders_Painted_Yellow` where the master allows it.

**Missing from the export today (14:40):** 42 textures are listed in kit.json as ok but no .tga was written: the normals and ORM of the Industrial_Infrastructure pack (Walls, Beams, Weld_Metal, Diamond_Plate, Windows_Doors, Rust, Tarp and others), T_Concrete_5_N and T_LeakyDecals. Where such a part is missing the table above takes the normal or ORM of another owned steel. They matter only for the Blender preview of kit parts; in Unreal the parts carry their full materials. (kit.json's texture sizes all say 32: also wrong, the files are 1K to 6K.)

---

## 7. Kit parts and how they are placed

In `sockets.json` of the station: `"kit": [{"asset", "ue_location_cm", "ue_rotation_deg_pitch_yaw_roll", "scale"}]`. Scale stays 1 except where noted. Bounds below are Unreal local axes.

**The rule for every face:** yaw = az + 90. Then local +x runs along the face and **local -y points outward**. A part with its origin at p, l sits at x = p cos(az) - l sin(az), y = p sin(az) + l cos(az). Our own bays follow the same rule.

| Job | Parts (`/Game/SD_Art/Industrial_Infrastructure/Assets/...`) | Placing |
|---|---|---|
| Walkway, stage one, 1.5 m wide | Catwalks/SM_Catwalk_Floor_2M x3 + _1M | origin p 10.5, l from -3.5; z = floor |
| Walkway, stage two and head, 1.0 m wide | SM_Catwalk_Floor_1x1M_Beams + _1x1M_Metal_Grid_Perfect (some _Bent_01/_02) x7 | stage two p 12.05; head p 12.0 |
| Outer rails | SM_Catwalk_Floor_Railing_2M x3 + _1M | p 11.95 stage one, 13.0 stage two, 12.95 head |
| Corner landings | OWN mesh `SM_GT_CornerLanding` + Railing_0_5M / _0_25M | R 12.55-13.30 behind the column, joins both faces |
| Stairs, ground to z 14 | SM_Catwalk_Stairs_2M (2 m up over 2 m), SM_Catwalk_Floor_1_5M landings, SM_Catwalk_Stairs_Support_1_5M | +y portico, below |
| Ladders | Ladders/SM_Ladder_Module_1..3 + SM_Ladder_Cage_Module_1..3, _3_End | riser az 112.5; head plenum |
| Frames | Beams/SM_Beam_80x40_*, 40x20_* + _Connection*, _Diagonal_Connector | base, W1, W2, W4 grillage |
| Wing walls (4 m high, two rows) | Wall_Panels/SM_Wall_Panel_Beams_4x4M, _4x2M, _Windows_4x4M, _Door_Center_4x4M, _Vent_4x2M, _ElectricalBox_4x2M | origin at one end; panel runs local -y |
| Solid floors | Floor/SM_Floor_2x2M, _4x4M, sheets _Perfect and _Bent | base roof, W4, crown |
| Round posts | Support_Columns/SM_Column_Medium_5M (0.8 m), _Small_5M (0.3 m) + weld rings | W4 posts, pipe supports |
| Vents | SM_Wall_Vent_Medium + _Cover | throat, wings |
| Pipes 0.6 m | TreatmentStation SM_Pipe1_1 (3 m), _Lv, _Lh, _Cv, _Clamp | risers, W2 to base |
| Pipes 2.4 m | SM_Grandpipe1_2, _3, _Lv; 3.6 m wide with their side pipes, too big for the corners | W2 to base only, if there is room |
| Pumps | OvergrownFactory SM_Industrial_PumpMotorSkid_01 | W2 bay, hopper level, throat |

**Not useful:** SM_Fan_1 and _2 are quarter housings. SM_Column_Large_Merged_* are offshore legs. Underwater_* no.

**Stairs on the +y side, two lanes:** lane A y 10.45-11.95, lane B y 8.85-10.35. B: z 0 to 4 (x -2 to +2). A: 4 to 8 (back). A 1 m flight to the base roof at z 9. B: 8 to 10. A: 10 to 14, ending on the trunk walkway through a gap in its inner side. Landings 1.5 x 1.5 m. Clear head height 2.1 m everywhere: shorten the +y hoppers for it.

**The walking test (must pass):** from the ground by stairs to z 9 and 14; right round every trunk floor; by ladder or lift between floors to z 57.5; right round the throat; by the plenum ladders to z 69.5, 81.5 and the crown deck. With W4 the first trunk floor is cut by the duct: both ends stay reachable the other way round. No gap over 30 mm between a kit part and the hull, no rail in the air, no open edge without a rail.

---

## 8. Lights

`"lights": [{name, group, type, ue_location_cm, ue_rotation, colour, size, intensity, real}]`. Groups switch one by one.

| Group | What | Count | Colour |
|---|---|---|---|
| STATUS | Vertical slots 0.16 x 6.0 m on the head's corners (on the side stacks where they stand in front), middles at z 63.5, 75.5, 86.5. The station's sign from 2 km: green running, amber weak, dark dead | 24 | green |
| FANLAMP | On the motor bridge behind each rotor of the head: the blades chop it. The most important light for scale | 24 (4 real shadows near the camera) | 4000 K |
| BAY | Thin strip in the dirty space, foot of each filter bay: louvres glow in lines, cartridges in silhouette (strength 34) | 32 | 4300 K |
| UNDER | Floods under the ring girder z 13.3, down past the hoppers | 16 (6 real) | 2200 K sodium |
| UNDER, on the trunk | Floods under the walkways z 38, 46 and 54, down on the intakes: without them the trunk is a black gap at night | 48 (9 real, south, south-west and south-east) | 4300 K |
| SOFFIT | Floods beside the soffit fans, z 29.4 | 16 | 4000 K |
| WALK | Caged bulkheads every 4 m on all walkways | 121, emissive; a few real | 2700 K |
| WINDOWS | Control cabin strip (z 55.8, -y), W2 windows, door lamp | 8 | 3000 K |
| PORTAL | Two lamps at the portal, two amber beacons (shutdown only) | 4 | 3000 K, amber |
| AVIATION | Masts z 105, columns z 54.5 at az 67.5, 157.5, 247.5, 337.5; slow pulse; on battery | 8 | red |

No lantern on top. No green wash over the crown: that made the old one a lighthouse. The game's one `Lamp` is set to 0.95 of the height with a reach of 0.9 of it: at this size it would flood the square. Give it a fixed 25 m reach at the throat.

---

## 9. What the player sees from two metres

- **Portal:** door worn bright round the handle; gauge board, one dial per bay, most needles in the red; log-book box, hard-hat hooks, breathing masks, fire-hose cabinet, drain grate, painted queue line.
- **An open louvre gate on the east side:** six cartridges out, a trolley with cream new ones and black used ones, a chain hoist above. One picture that says "filters people change".
- **Round cartridge ends** behind the blades, some torn, one missing with a black hole.
- **Under the hoppers:** ash heaps 0.3 m high, a shovel, a bucket, boot prints, a half-filled bag.
- **Leg feet:** M36 bolts with washers and paint marks, grout pads, rust rings on the concrete, paint scrapes at truck height.
- **Pipe bay:** hand wheels at chest height, drip tray, wet stain.
- **W3:** skip under the spout, canvas sleeve, ash fan on the ground, tyre-worn kerb.
- **Stencils** (raised letters 2 mm thick, `GT_HullClean` on dark, `GT_Structure` on pale; numbers as separate meshes to swap): AIR 04 (2.4 m high, hero ring girder and throat), INTAKE, CLEAN AIR, FILTER BAY 12, F01-F24 (F17-F24 are the 7 m ones), ASH, KEEP CLEAR, MAX LOAD 500 LB, NO ENTRY FAN RUNNING, height marks 20 M to 50 M on the lift corner's column. Nothing else, no symbols.
- **INTAKE** stands on a board under the ground fans (z 3.3 to 3.7), at the inner side of the legs.
- **Always true size:** rail 1.0 m (kit), door 2.1 m, rungs 0.3 m, blade pitch 0.40 m.
- **After the fall:** bird nests on the throat ring, a hanging cable end, one gate missing on floor 3, the lift stopped between floors, one giant fan with a broken blade.

---

## 10. Triangles (own geometry, each mesh counted once)

Measured, not planned: **1.29 million** for the station's meshes, film houses included (1.32 million with the unused stencils); limit 2 million. Placed: 5.5 million of our own, 1.6 million of kit parts. Heaviest: Base 189,100, Crown 71,900, HeadStorey 69,900, TopStorey 57,700, a film house 57,100, KneeRing 48,000, RoofPlant 47,500, CartridgeBank 43,100. Each `_record.json` has its own number.

This holds only if bays, cells and banks stay shared meshes placed from a list. All Nanite, except the two glass meshes.

---

## 11. Files

- `Assets_Source/Plant/Giant<Mesh>/Giant<Mesh>.fbx` + `_record.json` (size, slots, triangles): several material slots, vertex colours, no textures.
- `Assets_Source/Plant/giant_tower_materials.json`: the master material's formula and the 15 slots.
- `Assets_Source/Plant/giant_tower_sockets.json`: `stack`, `instances`, `fans`, `lights`, `kit`, each with its group: MAIN | W1 | W2 | W3 | W4 | W4_OFF | W6 | FILM. The axes and the spin rule are written in the file.
- Again: `blender -b -P Tools/Plant/make_giant_tower.py -- build all`, then `export`, `check`, `shots all`. `check` has seven parts: `limits`, `coplanar` (faces that would flicker, inside a module), `flicker` (the same between all placed parts of the whole station), `light` (no daylight through the head's walls), `spin` (every rotor in its place against the whole station), `hang` (parts in the air), `walk`. After any change of a material, `build all` again: the cached modules carry their materials with them, and the pictures would show the old one.
- Unreal: `/Game/Survival/World/PurifierPlant/GiantTower/`.
- `SurvivalPurifier.cpp` now stacks six meshes by their bounding boxes. It needs instead: this list, one flag per wing, instanced meshes for kit and bays, a new clearance box, and rotors that turn only within about 400 m (a still or blurred disc beyond).
- `import_plant.py` expects one baked material per folder and imports no vertex colours: the station needs its own importer (vertex colours = replace, slots by name).

---

## 12. Film: how to show that it is enormous

The old shots S09, S12, S13, S16, S18 frame a 27 m tower and must be framed again, not only re-dressed. S14's green light on the curtain still works (STATUS).

**Always:** something of known size in the picture (person, rail, truck, bird, window). Haze in layers at 20, 80 and 300 m. Slow moves. Never the whole station alone against empty sky.

1. **S13, the queue looks up.** 18 mm, eye height 1.3 m, at (-1.4, -16), behind mother and child. Start on faces and the portal fans moving their hair. One 7 s tilt, no cut: between the two legs, hoppers and sodium lamps, the soffit fans, louvre floors with one worker on each, to the first giant fan. Stop there: the top is lost in haze.
2. **S12, the giant starts.** 85 mm from a roof 90 m away at 64 m height. A man in a yellow helmet walks the 1 m walkway under fan F07. He is a fifth of its height. The red blade tip begins to move; the lamp behind throws blade shadows over him.
3. **S16, the city measures it.** 60 mm, 350 m away, camera at 70 m, sliding 20 m. Roofs of 25-60 m pass in front quickly, the station hardly moves. Birds cross the throat and are thrown outward. Three more stations behind, each paler.
4. **S09, the last piece.** Night, 35 mm, low. Two cranes lower **one 9 m fan cell** into the second storey of the head; four men on ropes. A welder's sparks fall past lit louvres for 3 seconds: the fall gives the height without a word.
5. **S18, still green.** From the gate, legs and green slots high above armed men: the fan turns over the gang that pays to keep it turning.

**The shutdown (inside S16, 5.6 s; the full version is for the game):** STATUS from the top storey down, 0.4 s apart; then WALK, BAY, SOFFIT, WINDOWS. Small fans stop first (2 s), then 3 m, the giants last (10-14 s in film, 60 s in the game). Four damper bangs come late over the distance. Ash that was bending INTO the louvres loses its way and falls straight. The soffits drop a curtain of ash. Only the red lamps blink on.

**Air you can see:** ash bends in within 8 m of any louvre; every 20-40 s one bay thumps and puffs (the cleaning pulse), walking round the building like breathing; the clean side shows no smoke, only a clear hole in the haze and a flag blown outward. Steam only from W5.

---

## 13. Order of building

1. **Axis test block**, imported, checked at Unreal -y and -x.
2. **Grey block-out** of all modules with fans and people; limit script over every vertex; pictures from the gate, the hall lane, 180 m and 1 km. Agree the form here.
3. **Material plates**: each slot, 4 x 4 m, daylight. Fix tints.
4. **FilterBay + CartridgeBank**, one bay to final quality, picture from 2 m. This sets the standard.
5. **FanCell90 + Rotor90**, picture from 90 m and from the walkway.
6. Trunk shells, columns, risers, step with soffit fans, throat, head storeys.
7. Base, legs, knees, hopper level: the most time, everyone sees it.
8. Kit pass: walkways, rails, stairs, ladders; the walking test.
9. Crown, stacks, masts.
10. Vertex colours, stencils, lights.
11. Wings W4, W2, W3, W1, W6.
12. Export, own importer, one station in a test map; then code, film shots, and the 16 squares.

## 14. Judge it by this

- [ ] A stranger says "it cleans air" from one still.
- [ ] No vertex outside the limits; the lane, the pipe rack and the gate are free.
- [ ] 77 fans on the main structure, 93 with the complex; each stops by itself.
- [ ] Dirty below, clean above, readable at 1 km in haze.
- [ ] From 2 m: thickness, bolts, seams, real rust; no stretched or blurred surface.
- [ ] Every walkway can be walked.
- [ ] It is not a lighthouse, not a rocket, not a castle.

## 15. Open risks

1. **Proportion:** 28 m wide by 99.5 m high is still tall. The 14 m radius allows no more width; legs, free columns and the low complex carry the weight. If it looks thin in the square, take out trunk floor 5 (8 m lower; the tall bay is then gone too).
2. **Tight spots:** 9 m rings near the corners; the lift in its leg; the stairs under the +y hoppers; W6 past the column. Solve them in step 2.
3. **The hall roof cannot carry W4** by itself: the posts must be seen to stand on the walls.
4. **Shimmer** of louvres and rails at distance: test a moving camera at 350 m early.
5. **Game cost:** a 100 m building on 16 blocks changes every skyline, the world map picture and shadows. A cheap far version is needed. Zip lines, travel points and lights tied to the old tower must be checked.
6. **Film crowd:** the front legs stand at x ±4.0 to ±5.9, y -10.1 to -11.9. Actors of S13 and S18 standing there must move.
