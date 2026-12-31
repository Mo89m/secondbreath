# Tripo — الدفعة 11: قطع البناء بالمطرقة (2026-12-05)

**ليش هاي الدفعة:** البيت اللي يبنيه اللاعب بالمطرقة (أساس، حايط، باب، شباك، أرضية، درج، سقف) هسه مرسوم **مكعبات** بمادة خشب أو حجر
(`SurvivalBuildPiece.cpp` يبنيها من `/Engine/BasicShapes/Cube`). هذا أكثر شي يبين ناقص باللعبة، لأن القصة تخلي اللاعب يبني الملاذ بنفسه.
باقي الأشياء اللي كانت ناقصة (المختبر، القرية، البوابة، الزنازين، الطفل، الضخام، الزيتون، معطف الذئب...) خلصت بالدفعات 2–7.

**كل برومبت كامل لوحده:** انسخه مرة وحدة والصقه، ما تضيف عليه شي. نفس مواد الدفعة 10 (خشب دردار باهت، حبل قرّاص، مسامير صدئة) حتى تطلع القرية متناسقة ويه السياج والمشاعل.
الإعدادات: Tripo v3.1، PBR شغّال، Texture: Detailed، بدون T-Pose، **Face limit: 20000** (السكربت ينزّلهن: حيطان 8–10k، أرضيات 6k، أساس ودرج 10–12k، باب 6k؛ لأن القطع تتكرر هواية).
بعد التحميل: كل موديل بمجلد باسمه بالضبط (مثل `Downloads\BuildWallWood\`).

**شغلي بعدين:** أحط الموديل مكان المكعبات (يتمدد على نفس القياس)، والمكعبات تبقى مخفية للتصادم، فالمشي والبناء ما يتغيرون.

## القياسات (لازم تطابق الشبكة: خلية 3 م، طابق 3 م)

| # | الاسم | القياس (سم) | ملاحظة |
|---|---|---|---|
| 1 | BuildFoundationWood | 300 × 300 × 160 | منصة خشب على جذوع |
| 2 | BuildFloorWood | 300 × 300 × 20 | أرضية ألواح (الطابق الثاني) |
| 3 | BuildWallWood | 300 عرض × 300 طول × 20 | حايط كامل |
| 4 | BuildDoorwayWood | 300 × 300 × 20 | فتحة باب بالنص 120 × 230 |
| 5 | BuildWindowWood | 300 × 300 × 20 | فتحة شباك بالنص 110 عرض، من 110 لـ 210 طول |
| 6 | BuildStairsWood | 300 طول × 240 عرض × 300 ارتفاع | 10 درجات |
| 7 | BuildRoofWood | 330 × 320 × 20 | لوح سقف مايل (اللعبة تميّله) |
| 8 | BuildFoundationStone | 300 × 300 × 160 | منصة حجر |
| 9 | BuildFloorStone | 300 × 300 × 20 | أرضية بلاط حجر |
| 10 | BuildWallStone | 300 × 300 × 20 | حايط حجر |
| 11 | BuildDoorwayStone | 300 × 300 × 20 | فتحة باب 120 × 230 |
| 12 | BuildWindowStone | 300 × 300 × 20 | فتحة شباك 110، من 110 لـ 210 |
| 13 | BuildStairsStone | 300 × 240 × 300 | 10 درجات حجر |
| 14 | BuildRoofStone | 330 × 320 × 20 | سقف قرميد/ألواح حجر رقيقة |
| 15 | BuildDoor | 120 × 230 × 7 | الباب نفسه (دايماً خشب، يندار على E) |

## البرومبتات (كل واحد كامل — انسخ والصق)

### خشب

**1. BuildFoundationWood**
```
A square modular building foundation block for a survival camp, exactly square from above and 160 cm thick: a flat deck of thick rough split planks of weathered pale ash wood on top, the four sides closed with horizontal stacked logs with bark patches, corners notched log-cabin style, rusty nail heads and a few hand-twisted pale tan-green nettle-fiber cord lashings at the corners, perfectly flat top, straight vertical sides. Handmade survival building piece, modular, straight clean edges, realistic PBR materials, single object, no ground, no base, no background
```
**2. BuildFloorWood**
```
A thin square modular floor panel for a survival cabin, exactly square from above and only 20 cm thick: rough split planks of weathered pale ash wood laid side by side over two hidden joists, slightly uneven boards with small gaps, rusty nail heads in rows, worn and dusty, perfectly flat top, straight edges on all four sides. Handmade survival building piece, modular, straight clean edges, realistic PBR materials, single object, no ground, no base, no background
```
**3. BuildWallWood**
```
A flat square modular wall panel for a survival cabin, as wide as it is tall and only 20 cm thick: horizontal rough split planks of weathered pale ash wood nailed onto two upright log posts at the sides, small gaps between some boards, rusty nail heads, hand-twisted pale tan-green nettle-fiber cord lashings at the posts, both faces finished, straight vertical sides and a straight top edge. Handmade survival building piece, modular, straight clean edges, realistic PBR materials, single object, no ground, no base, no background
```
**4. BuildDoorwayWood**
```
A flat square modular wall panel with an empty doorway for a survival cabin, as wide as it is tall and only 20 cm thick: horizontal rough split planks of weathered pale ash wood on upright log posts, a rectangular doorway opening in the middle of the bottom edge, 40 percent of the panel width and three quarters of its height, framed with squared log posts and a thick log lintel, rusty nail heads, nettle-fiber cord lashings at the corners, no door in the opening, both faces finished. Handmade survival building piece, modular, straight clean edges, realistic PBR materials, single object, no ground, no base, no background
```
**5. BuildWindowWood**
```
A flat square modular wall panel with an open window for a survival cabin, as wide as it is tall and only 20 cm thick: horizontal rough split planks of weathered pale ash wood on upright log posts, a square window opening in the centre, about one third of the panel wide, its bottom at one third of the height and its top at two thirds, framed with squared logs and a plank sill, no glass, one rough plank shutter hanging open on cord hinges, rusty nail heads, both faces finished. Handmade survival building piece, modular, straight clean edges, realistic PBR materials, single object, no ground, no base, no background
```
**6. BuildStairsWood**
```
A straight wooden staircase for a survival cabin, ten steps climbing evenly from the floor to the height of one storey, as long as it is high, each step a thick rough plank of weathered pale ash wood on two heavy sloping log stringers, the space under the steps closed with vertical planks, rusty nails, hand-twisted pale tan-green nettle-fiber cord lashings, no handrail. Handmade survival building piece, modular, straight clean edges, realistic PBR materials, single object, no ground, no base, no background
```
**7. BuildRoofWood**
```
A flat rectangular roof panel for a survival cabin, slightly longer than it is wide and 20 cm thick, lying flat: overlapping rough split wooden shingles of weathered pale ash wood in rows, a few patched with rusty tin sheets, on top of plank boards, moss in the joints, straight edges on all four sides, flat underside showing the boards. Handmade survival building piece, modular, straight clean edges, realistic PBR materials, single object, no ground, no base, no background
```

### حجر

**8. BuildFoundationStone**
```
A square modular building foundation block for a survival camp, exactly square from above and 160 cm thick: walls of rough grey fieldstones laid in pale lime mortar on all four sides, a top of large flat grey flagstones fitted together, a few weathered pale ash wood beams set into the top edge, moss in some joints, perfectly flat top, straight vertical sides. Handmade survival building piece, modular, straight clean edges, realistic PBR materials, single object, no ground, no base, no background
```
**9. BuildFloorStone**
```
A thin square modular floor panel, exactly square from above and only 20 cm thick: large flat grey flagstones of irregular shapes fitted tightly together with pale lime mortar joints, slightly worn and dusty, a little moss in a corner, perfectly flat top, straight edges on all four sides. Handmade survival building piece, modular, straight clean edges, realistic PBR materials, single object, no ground, no base, no background
```
**10. BuildWallStone**
```
A flat square modular wall panel, as wide as it is tall and only 20 cm thick: rough grey fieldstones laid in courses with pale lime mortar, larger squared corner stones at both sides, a weathered pale ash wood beam along the top edge, a few stains and moss, both faces finished, straight vertical sides and a straight top edge. Handmade survival building piece, modular, straight clean edges, realistic PBR materials, single object, no ground, no base, no background
```
**11. BuildDoorwayStone**
```
A flat square modular wall panel with an empty doorway, as wide as it is tall and only 20 cm thick: rough grey fieldstones in pale lime mortar, a rectangular doorway opening in the middle of the bottom edge, 40 percent of the panel width and three quarters of its height, its sides lined with squared grey stones and a thick weathered pale ash wood lintel beam on top, no door in the opening, both faces finished. Handmade survival building piece, modular, straight clean edges, realistic PBR materials, single object, no ground, no base, no background
```
**12. BuildWindowStone**
```
A flat square modular wall panel with an open window, as wide as it is tall and only 20 cm thick: rough grey fieldstones in pale lime mortar, a square window opening in the centre, about one third of the panel wide, its bottom at one third of the height and its top at two thirds, a flat stone sill and a weathered pale ash wood lintel, two rusty iron bars across the opening, no glass, both faces finished. Handmade survival building piece, modular, straight clean edges, realistic PBR materials, single object, no ground, no base, no background
```
**13. BuildStairsStone**
```
A straight solid stone staircase, ten steps climbing evenly from the floor to the height of one storey, as long as it is high, each step a thick slab of rough grey stone, the sides built of grey fieldstones in pale lime mortar, worn step edges, moss in a few joints, no handrail. Handmade survival building piece, modular, straight clean edges, realistic PBR materials, single object, no ground, no base, no background
```
**14. BuildRoofStone**
```
A flat rectangular roof panel, slightly longer than it is wide and 20 cm thick, lying flat: overlapping thin grey slate stone tiles in neat rows on top of weathered pale ash wood boards, a few cracked tiles, moss and lichen in the joints, straight edges on all four sides, flat underside showing the boards. Handmade survival building piece, modular, straight clean edges, realistic PBR materials, single object, no ground, no base, no background
```

### الباب

**15. BuildDoor**
```
A rustic plank door for a survival cabin, tall rectangle about twice as tall as it is wide and 7 cm thick: vertical rough split planks of weathered pale ash wood held by two horizontal battens and a diagonal brace on the back, rusty iron strap hinges on the left edge, a carved wooden handle and a simple wooden latch on the right edge, rusty nail heads, both faces finished, straight edges. Handmade survival building piece, realistic PBR materials, single object, no ground, no base, no background
```

## ملاحظات

- **الأهم: الحواف مستقيمة والوجه مسطح.** القطع تتلاصق بالشبكة، فإذا Tripo طلّع حايط معوّج أو بيه قاعدة، عيده. "no ground, no base" مكتوبة بكل برومبت لهالسبب.
- فتحة الباب والشباك تقريبية بالموديل. أنا أمددها حتى تطابق الفتحة الحقيقية (الباب 120 × 230، الشباك 110 × 100). إذا الفتحة طلعت بمكان غلط (مو بالنص)، عيد بس هاي القطعة.
- السقف لوح مسطح، واللعبة تميّله وتحط الجملون (المثلثات) تحته بنفس المادة.
- ابدي بالخشب (1–7 + الباب 15): اللاعب يبني بيه أول. الحجر بعدين.
- المجموع 15 موديل.
