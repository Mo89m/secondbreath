# Tripo — الدفعة 5 (موقع Tripo Studio، 2026-11-27)

بدل الشراء من Fab: القرية الجبلية (#15)، بوابة القلعة (#12)، زنازين القلعة (#11)، وأبواب المختبر (#5).
الموجود من قبل (لا تعيده): StoneCottage، StoneCottageB، MountainClinic، BlueHouse، LabWallPanel، IsolationGlassWall، BlastDoor.

## شلون تولّد كل وحدة (نفس الدفعة اللي قبل)
1. **Text to 3D**، الصق البرومبت بالضبط + سطر النهاية تحت.
2. الإعدادات: أحدث موديل (P2.0 أو أحسن) · **PBR** + أعلى دقة (2K، و4K للبوابة) · Topology: Triangle · Polycount مثل الجدول · **Number of Generation: 4** واختار الأحسن · **T-Pose: لا** (ماكو شخصيات بهاي الدفعة).
3. **Download:** FBX ويا الخامات (أو GLB).
4. حط كل موديل بمجلد باسمه: `C:\Users\moham\Downloads\<الاسم>\` (مثل الدفعة اللي قبل، مثلاً `Downloads\StoneBarn\`).
5. گلّي "خلصت"، وأنا أستوردها وأحطها باللعبة وأصوّرها.

## سطر النهاية (ينضاف لكل برومبت)
```
game-ready asset, realistic PBR textures, clean topology, single object, centered, no text, no logos, no people
```

## الجدول

| # | الاسم | Polycount | الحجم الحقيقي | وين |
|---|---|---|---|---|
| 1 | StoneHutSmall | 25000 | 5 م | قرية A2 — كوخ صغير |
| 2 | StoneBarn | 40000 | 12 م | قرية A2 — مخزن/حظيرة |
| 3 | VillageWell | 15000 | 2 م | ساحة القرية |
| 4 | DryStoneWall | 15000 | 4 م | سياج القرية والمدرّجات (يتكرر) |
| 5 | CitadelGateFrame | 50000 | 14 م | بوابة القلعة الشمالية (الفصل 12) — الإطار ثابت |
| 6 | CitadelGateLeaf | 30000 | 4 م | درفة البوابة — نحط ثنتين وتنفتح بالكود |
| 7 | CellBarsWall | 20000 | 4 م | زنازين القلعة — حايط قضبان بباب |
| 8 | WallShackles | 10000 | 1 م | سلاسل بالحايط (زنزانة سجن القلعة ورا المطبخ) |
| 9 | PrisonCot | 15000 | 2 م | سرير الزنزانة |
| 10 | LabPressureDoor | 30000 | 3.5 م | المختبر داخل هورايزن — باب ضغط |
| 11 | DeconArch | 30000 | 3 م | المختبر — ممر تعقيم قبل غرفة العزل |

> **#5 و#6:** إذا طلع الإطار ويّا الدرفات بقطعة وحدة، ما يخالف، بس الأحسن **إطار بلا درفات** حتى البوابة تنفتح صدگ.
> **#4 و#7:** اختار النتيجة **المسطّحة** (حايط مستقيم)، مو شكل مربع أو منحني.

## البرومبتات

### 1. StoneHutSmall
```
Tiny one-room mountain stone hut, rough grey fieldstone walls, a low wooden door, one small window, a sloped roof of old wooden planks weighed down with flat stones, a lean-to woodshed on one side, moss and weeds, abandoned, post-apocalyptic, realistic
```

### 2. StoneBarn
```
Old rectangular mountain barn, lower half rough stacked stone, upper half weathered dark timber planks, a wide double wooden barn door, a small hay loft opening above the door, a pitched corrugated metal roof with rust patches, hay bales by the wall, post-apocalyptic, realistic
```

### 3. VillageWell
```
Old round village stone well, low wall of rough grey stones about one meter high, a wooden roof frame on two posts with a crank and a rope, a metal bucket hanging from the rope, moss on the stones, realistic
```

### 4. DryStoneWall
```
Straight section of a dry stone wall, 4 meters long and 1.2 meters high, rough grey fieldstones stacked without mortar, flat capstones on top, moss and small weeds in the gaps, flat straight wall segment, realistic
```

### 5. CitadelGateFrame
```
Massive fortified gate frame of a ruined city stronghold, two thick concrete guard towers joined by a steel beam overhead, welded steel plates and sandbags on the towers, barbed wire coils on top, floodlights, an empty opening between the towers where the gate doors would hang, no doors, post-apocalyptic, realistic
```

### 6. CitadelGateLeaf
```
One heavy gate door leaf 4 meters tall and 3 meters wide, made of welded scrap steel plates and corrugated sheets riveted onto a thick steel frame, spray painted warning stripes, rust and dents, big hinges on one side, flat rectangular panel, post-apocalyptic, realistic
```

### 7. CellBarsWall
```
Prison cell front wall 4 meters wide and 3 meters tall, a row of thick vertical iron bars set in a concrete frame, one barred cell door with a heavy lock in the middle, rust and chipped paint, flat straight wall segment, fortress stockade, realistic
```

### 8. WallShackles
```
Pair of rusty iron wrist shackles hanging on short heavy chains from an iron plate bolted to a wall, old and grimy, realistic
```

### 9. PrisonCot
```
Narrow old prison cot, a rusty steel bed frame bolted to the floor, a thin stained mattress, a folded grey wool blanket, realistic
```

### 10. LabPressureDoor
```
Heavy sci-fi laboratory pressure door, a thick white and grey steel frame 3.5 meters tall, a sealed sliding door with a round viewing window, yellow and black hazard stripes on the edges, a keypad panel and warning lights beside it, hydraulic pistons, grime and scratches, abandoned research facility, realistic
```

### 11. DeconArch
```
Sci-fi decontamination shower arch for a laboratory, a short walk-through passage of white panels 3 meters long, rows of spray nozzles inside, a grated metal floor, small status lights and a control panel on the side, slightly dirty, abandoned research facility, realistic
```
