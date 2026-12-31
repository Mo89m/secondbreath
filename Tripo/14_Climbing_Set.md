# Tripo — الدفعة 14: قطع التسلّق (2026-12-05)

لنظام التسلّق (`Docs/Climbing_Design.md`). القطع **مصمّمة للمسك**: حافات أفقية واضحة كل 60–80 سم، وغبار رماد فاتح على الحافات اللي تنمسك.
بس تبين طبيعية بالعالم المهدوم، مو مصبوغة.

**كل برومبت كامل لوحده:** انسخه مرة وحدة والصقه.
الإعدادات: Tripo v3.1، PBR شغّال، Texture: Detailed، بدون T-Pose، **Face limit: 20000** (السكربت ينزّلهن).
كل موديل بمجلد باسمه بالضبط.

| # | الاسم | الحجم | وين |
|---|---|---|---|
| 1 | ClimbCliffWall | 400 عرض × 600 طول × 150 سم | جرف المرتفعات (يتكرر) |
| 2 | ClimbCliffCorner | 300 × 300 × 600 سم | زاوية جرف (المشي الجانبي يدور) |
| 3 | ClimbRockLedge | 300 × 80 × 60 سم | حافة صخر تنحط على أي جرف بالأرض |
| 4 | ClimbRockPillar | 200 × 200 × 800 سم | عمود صخر بالمرتفعات |
| 5 | ClimbBrokenWall | 400 × 60 × 600 سم | حايط طابوق مهدوم بالمدينة |
| 6 | ClimbFacade | 400 × 80 × 900 سم | واجهة عمارة مهدومة (حافات شبابيك وبلكونات) |
| 7 | ClimbDrainPipe | 30 × 30 × 600 سم | أنبوب مطر على الحيطان |
| 8 | ClimbLadderRusty | 60 × 20 × 400 سم | سلّم حديد على الحايط |
| 9 | ClimbScaffold | 300 × 150 × 300 سم | سقالة (تتراكب) |
| 10 | ClimbVineWall | 400 × 40 × 500 سم | حايط حجر بيه لبلاب غليظ |
| 11 | GrappleAnchor | 150 سم | نقطة الخطّاف (حلقة حديد على جسر) |
| 12 | GrapplingHook | 40 سم | غرض: الخطّاف + الحبل |
| 13 | ClimbRopeHang | 600 سم | حبل معقّد معلّق (يتسلّق) |

## البرومبتات (كل واحد كامل — انسخ والصق)

### الطبيعة

**1. ClimbCliffWall**
```
A flat-backed section of a grey granite mountain cliff face, wider than it is deep, a mostly vertical front with clear horizontal rock ledges and cracks running across it every 60 to 80 centimetres, ledges deep enough for fingers and boots, a few small tufts of dry grass in the cracks, light grey ash dust on the top of each ledge, straight flat sides so many sections line up side by side. Survival game climbable environment piece, realistic PBR materials, single object, no ground, no background
```
**2. ClimbCliffCorner**
```
An outside corner section of a grey granite mountain cliff, two vertical faces meeting at a rounded corner, clear horizontal rock ledges wrapping around the corner every 60 to 80 centimetres, cracks and small grass tufts, light grey ash dust on the top of each ledge, flat back faces. Survival game climbable environment piece, realistic PBR materials, single object, no ground, no background
```
**3. ClimbRockLedge**
```
A single long horizontal grey granite rock ledge slab that sticks out of a cliff, a flat top surface wide enough to hang from and stand on, rough broken front edge, a flat back to set into a cliff, a little moss underneath and light grey ash dust on top. Survival game climbable environment piece, realistic PBR materials, single object, no ground, no background
```
**4. ClimbRockPillar**
```
A tall weathered grey granite rock pillar standing alone, roughly square, four times taller than it is wide, cracked into blocky layers that make natural horizontal ledges every 60 to 80 centimetres on all sides, a flat top to stand on, lichen patches and light grey ash dust on the ledges. Survival game climbable environment piece, realistic PBR materials, single object, no background
```

### المدينة

**5. ClimbBrokenWall**
```
A tall section of a ruined red brick building wall, the top edge broken and jagged, rows of bricks sticking out like steps, a broken window opening with a concrete sill, rusty rebar poking out, missing chunks showing holes deep enough to grab, soot and grey ash stains, the climbable edges dusted with pale ash, flat back. Post-apocalyptic survival game climbable ruin piece, realistic PBR materials, single object, no ground, no background
```
**6. ClimbFacade**
```
A narrow vertical slice of a ruined three-storey apartment building facade, grey concrete and cracked plaster, a column of window openings with protruding concrete window sills, small broken balcony slabs with bent railings, an air-conditioner bracket and a horizontal concrete band at each floor, all edges solid enough to hang from, grey ash dust on the ledges, burnt black streaks above the windows, flat back. Post-apocalyptic survival game climbable ruin piece, realistic PBR materials, single object, no ground, no background
```
**7. ClimbDrainPipe**
```
A long vertical rusty metal rain drainpipe running up a wall, round pipe with joint collars, held by heavy iron wall brackets every metre, a bent elbow at the bottom, flaking grey paint and orange rust, flat back side to fix on a wall. Post-apocalyptic survival game climbable prop, realistic PBR materials, single object, no background
```
**8. ClimbLadderRusty**
```
A tall rusty steel wall ladder, two flat side rails and round rungs every 30 centimetres, wall brackets at the top and bottom, a curved top end to grab when stepping off, flaking paint, rust streaks, one bent rung. Post-apocalyptic survival game climbable prop, realistic PBR materials, single object, no background
```
**9. ClimbScaffold**
```
One section of old construction scaffolding: rusty steel tube frame with cross braces, two weathered wooden plank walkways at different heights, a short steel ladder inside the frame, frayed safety netting hanging on one side, clamps and bolts, straight sides so sections stack. Post-apocalyptic survival game climbable structure, realistic PBR materials, single object, no ground, no background
```
**10. ClimbVineWall**
```
A section of old grey stone garden wall covered in thick woody climbing vines and ivy, the vine trunks as thick as an arm running up and across, making clear holds to climb, green and dry brown leaves, stones showing between the vines, a broken top edge, flat back. Survival game climbable environment piece, realistic PBR materials, single object, no ground, no background
```

### الخطّاف والحبل

**11. GrappleAnchor**
```
A grappling anchor point: a thick weathered wooden beam sticking out horizontally from a broken concrete block, a big rusty iron ring bolted under its end, a few wraps of old rope around the beam, grey ash dust on top. Post-apocalyptic survival game climbing prop, realistic PBR materials, single object, no background
```
**12. GrapplingHook**
```
A handmade survival grappling hook: three curved hand-forged steel hooks with hammer marks and rust spots welded around a short steel shaft with an eye at the end, tied to a neat coil of hand-twisted pale tan-green nettle-fiber rope, the knot sealed with dark glossy amber pine pitch. Handmade survival blacksmith craft item, realistic PBR materials, single object, no base, no background
```
**13. ClimbRopeHang**
```
A long thick climbing rope hanging straight down from a rusty iron ring, hand-twisted pale tan-green nettle-fiber rope with a big knot every 50 centimetres for gripping, frayed bottom end, a little dirt and ash on the knots. Survival game climbing prop, realistic PBR materials, single object, no background
```

## ملاحظات
- **الحافات هي الأهم.** إذا طلع جرف أملس بدون حافات أفقية واضحة، عيده. النظام يمسك بس الحافات.
- **الظهر مسطح** بالقطع 1، 5، 6، 7، 10، حتى تلتصق بالحيطان والجبل.
- الجرف (1) يتكرر هواية، فالسكربت ينزّله لـ 12 ألف.
- الخطّاف (12) نفس مواد الدفعة 10 (حديد مطروق + حبل قرّاص + صمغ)، حتى يبين من نفس طاولة العمل.
- المجموع 13 موديل.
