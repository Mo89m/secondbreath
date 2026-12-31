# Tripo — الدفعة 10: طقم الصناعة المتناسق (2026-12-02)

الفكرة (طلب المستخدم 2026-12-02): الأدوات تبين **من صدك مصنوعة** من المواد اللي يجمعها اللاعب.
مستويين:

- **المستوى 1 – بدائي:** صوان منحوت + يد خشب + حبل ألياف القرّاص + صمغ راتنج الصنوبر. يتصنع باليد أو على نار المخيم.
- **المستوى 2 – حديد:** خردة تنصهر بـ**فرن الحدادة** إلى سبائك، وتتركب على **طاولة العمل** بعد ما تلكه **مخطط**.

**كل برومبت كامل لوحده:** الستايل والمواد مكتوبة داخله. انسخ البرومبت مرة وحدة والصقه بـ Tripo، ما تضيف شي.
كل البرومبتات توصف نفس المواد بنفس الكلمات (حبل القرّاص، صمغ الصنوبر، الصوان، خشب الدردار، الحديد المطروق) حتى يطلع الطقم متناسق.

إعدادات الموقع: Tripo v3.1، PBR شغّال، Texture: Detailed، بدون T-Pose (أغراض مو شخصيات)، **Face limit: 20000 لكل الموديلات**.
`tripo_glb_prep.py` ينزّل كل موديل وحده لرقمه (جدول FACES بالسكربت): مواد صغيرة 5k، أدوات بالإيد 9k، مشاعل/منقل/نبتة 10k، سياج/باب/ممشى 12k، طاولة/فرن 20k، طريق الحصو 3k.
بعد التحميل: `Downloads/tripo2_raw/<Name>/model.glb` ثم `tripo_glb_prep.py <Name>` + الاستيراد مع `TRIPO_ONLY`.

## الحجم الحقيقي (للـ SIZE table بـ tripo_finish.py)

| # | الاسم | الحجم | الاستعمال بالعبة |
|---|---|---|---|
| 1 | NettlePlant | 110 سم طول | نبتة الألياف (بدل الشجيرة اللي تعطي Fiber) |
| 2 | NettleFiber | 35 سم | DA_Item_Fiber |
| 3 | FiberRope | 30 سم قطر اللفة | DA_Item_Rope (بدل الحبل الحالي) |
| 4 | PineResin | 12 سم | DA_Item_Resin |
| 5 | PitchGlue | 25 سم | DA_Item_PitchGlue |
| 6 | Charcoal | 15 سم | DA_Item_Charcoal |
| 7 | FlintNodule | 14 سم | DA_Item_Flint |
| 8 | StoneHatchet | 45 سم | DA_Item_Hatchet |
| 9 | StoneKnife | 25 سم | DA_Item_Knife |
| 10 | StoneHammer | 35 سم | DA_Item_Hammer |
| 11 | StonePickaxe | 60 سم | DA_Item_Pickaxe |
| 12 | PrimitiveBow | 140 سم | DA_Item_Bow |
| 13 | FlintArrow | 75 سم | DA_Item_Arrow (السهم الطاير بالهوا) |
| 14 | ArrowBundle | 75 سم | أيقونة/حزمة أسهم على الأرض |
| 15 | Quiver | 60 سم | للشكل (على الظهر لاحقاً) |
| 16 | ScrapMetal | 30 سم | DA_Item_ScrapMetal |
| 17 | MetalBar | 20 سم | DA_Item_MetalBar |
| 18 | SteelHatchet | 50 سم | DA_Item_SteelHatchet |
| 19 | SteelPickaxe | 70 سم | DA_Item_SteelPickaxe |
| 20 | SteelKnife | 28 سم | DA_Item_SteelKnife |
| 21 | Workbench | 180 × 80 × 95 سم | ASurvivalWorkbench |
| 22 | Forge | 150 × 110 × 160 سم | ASurvivalForge |
| 23 | BlueprintScroll | 40 سم | DA_Item_BlueprintMetalTools |
| 24 | PalisadeWall | 300 × 30 × 250 سم | قطعة سياج خشب مدبب |
| 25 | PlankFence | 300 × 15 × 120 سم | سياج ألواح واطي |
| 26 | FenceGate | 150 × 20 × 200 سم | باب السياج |
| 27 | GravelPath | 300 × 300 × 10 سم | قطعة طريق حصو |
| 28 | PlankWalk | 300 × 150 × 20 سم | ممشى ألواح (فوك الطين) |
| 29 | StandingTorch | 180 سم | مشعل على عمود |
| 30 | Brazier | 90 سم | منقل نار حديد |
| 31 | WallTorch | 50 سم | مشعل على الحايط |

## البرومبتات (كل واحد كامل — انسخ والصق)

### المواد

**1. NettlePlant**
```
A clump of tall wild stinging nettle plants growing from a small patch of dark forest soil: tough fibrous upright stalks with a pale tan-green tint near the base, serrated dark green leaves in opposite pairs, small hanging green flower tassels, a few roots showing at the soil edge. Handmade survival game prop, realistic PBR materials, natural muted colours, single object, no base, no background
```
**2. NettleFiber**
```
A loose bundle of dried stripped nettle stalk fibers: long pale tan-green strands, slightly wavy and fibrous, a few broken stalk pieces mixed in, tied around the middle with a few strands of hand-twisted pale tan-green nettle-fiber cord. Handmade survival game prop, realistic PBR materials, natural muted colours, single object, no base, no background
```
**3. FiberRope**
```
A neat coil of hand-twisted two-ply cord made of pale tan-green nettle fiber, clearly visible twist, slightly uneven thickness, fuzzy fibers sticking out, frayed loose ends, one end tied in a simple knot. Handmade survival game prop, realistic PBR materials, natural muted colours, single object, no base, no background
```
**4. PineResin**
```
A few raw lumps of sticky translucent golden-amber pine resin with glossy drips and small bits of bark stuck in them, resting on a curled piece of rough brown pine bark. Handmade survival game prop, realistic PBR materials, natural muted colours, single object, no base, no background
```
**5. PitchGlue**
```
A short stick of weathered pale ash wood with a large blob of hardened dark glossy amber pine-pitch glue on its tip, the pitch almost black at its thickest, tiny black charcoal specks mixed in, a few dried drips running down the stick. Handmade survival game prop, realistic PBR materials, natural muted colours, single object, no base, no background
```
**6. Charcoal**
```
A small pile of chunky black wood charcoal pieces, cracked surfaces with clearly visible wood grain and growth rings, matte black with a slightly silvery sheen on the breaks, a little black dust between the pieces. Handmade survival game prop, realistic PBR materials, natural muted colours, single object, no base, no background
```
**7. FlintNodule**
```
A raw flint nodule knocked open: rough chalky white cortex on the outside, glossy grey-black flint inside with sharp conchoidal flake scars and ripple marks, three loose sharp grey-black flakes lying beside it. Handmade survival game prop, realistic PBR materials, natural muted colours, single object, no base, no background
```

### أدوات بدائية

**8. StoneHatchet**
```
A primitive survival hatchet: a grey-black knapped flint axe head with sharp conchoidal flake scars, set into a split haft of weathered pale ash wood with small bark patches, tightly lashed with hand-twisted pale tan-green nettle-fiber cord in criss-cross wraps, the joint sealed with dark glossy amber pine-pitch glue. Handmade survival craft, realistic PBR materials, single object, no base, no background
```
**9. StoneKnife**
```
A primitive survival knife: a long grey-black knapped flint blade with sharp conchoidal flake scars along both edges, glued into a short handle of weathered pale ash wood with dark glossy amber pine-pitch glue, the handle wrapped in hand-twisted pale tan-green nettle-fiber cord. Handmade survival craft, realistic PBR materials, single object, no base, no background
```
**10. StoneHammer**
```
A primitive survival hammer: a heavy round smooth grey river stone wedged into a forked handle of weathered pale ash wood with small bark patches, bound with thick hand-twisted pale tan-green nettle-fiber cord, the gaps sealed with dark glossy amber pine-pitch glue. Handmade survival craft, realistic PBR materials, single object, no base, no background
```
**11. StonePickaxe**
```
A primitive survival pick: a long pointed grey-black knapped flint spike with sharp conchoidal flake scars, lashed across the top of a long haft of weathered pale ash wood with small bark patches, wrapped with hand-twisted pale tan-green nettle-fiber cord, dark glossy amber pine-pitch glue at the joint. Handmade survival craft, realistic PBR materials, single object, no base, no background
```

### القوس والأسهم

**12. PrimitiveBow**
```
A primitive survival self bow carved from one stave of weathered pale ash wood, strips of bark left on the back, tapered limbs with notched tips, the grip wrapped in hand-twisted pale tan-green nettle-fiber cord sealed with dark glossy amber pine-pitch glue, strung with a thin twisted pale tan-green nettle-fiber bowstring. Handmade survival craft, realistic PBR materials, single object, no base, no background
```
**13. FlintArrow**
```
A single primitive survival arrow: a long straight shaft of pale ash wood, a small grey-black knapped flint arrowhead with sharp conchoidal flake scars, lashed on with hand-twisted pale tan-green nettle-fiber cord and dark glossy amber pine-pitch glue, three trimmed grey feathers bound with the same cord at the back, a nock cut in the end. Handmade survival craft, realistic PBR materials, single object, no base, no background
```
**14. ArrowBundle**
```
A bundle of six primitive survival arrows lying together: straight pale ash wood shafts, small grey-black knapped flint arrowheads fixed with dark glossy amber pine-pitch glue, grey feather fletching, the bundle tied in the middle with hand-twisted pale tan-green nettle-fiber cord. Handmade survival craft, realistic PBR materials, single object, no base, no background
```
**15. Quiver**
```
A primitive survival quiver: a tube of rolled pale birch bark reinforced with worn brown leather strips, stitched with hand-twisted pale tan-green nettle-fiber cord, a leather carrying strap, five pale ash wood arrows with grey-black flint heads and grey feathers sticking out of the top. Handmade survival craft, realistic PBR materials, single object, no base, no background
```

### المستوى 2 (حديد)

**16. ScrapMetal**
```
A small pile of scavenged scrap metal: bent rusty steel brackets, a piece of an old car leaf spring, a few old bolts and nuts and a broken wrench, all dark grey steel covered in orange-brown rust, flaking paint on one piece. Post-apocalyptic survival game prop, realistic PBR materials, single object, no base, no background
```
**17. MetalBar**
```
A rough hand-forged steel bar: thick rectangular bar with uneven hammer-marked faces, dark grey steel with patches of black forge scale and small orange rust spots, slightly rounded hammered ends. Handmade survival blacksmith craft, realistic PBR materials, single object, no base, no background
```
**18. SteelHatchet**
```
A hand-forged survival hatchet: a dark grey steel head with visible hammer marks, black forge scale and small rust spots, a bright freshly filed cutting edge, fitted onto a carved haft of weathered pale ash wood, the joint wrapped in hand-twisted pale tan-green nettle-fiber cord and sealed with dark glossy amber pine-pitch glue. Handmade survival blacksmith craft, realistic PBR materials, single object, no base, no background
```
**19. SteelPickaxe**
```
A hand-forged survival pickaxe: a dark grey steel pick head with a pointed end and a flat chisel end, visible hammer marks, black forge scale and orange rust spots, fitted onto a long haft of weathered pale ash wood, a wrap of hand-twisted pale tan-green nettle-fiber cord just below the head sealed with dark glossy amber pine-pitch glue. Handmade survival blacksmith craft, realistic PBR materials, single object, no base, no background
```
**20. SteelKnife**
```
A hand-forged survival knife made from an old car leaf spring: dark grey steel blade with a rough hammer-marked spine, black forge scale and small rust spots, a bright freshly filed edge, handle scales of weathered pale ash wood fixed with two steel rivets and wrapped in hand-twisted pale tan-green nettle-fiber cord. Handmade survival blacksmith craft, realistic PBR materials, single object, no base, no background
```

### محطات الصناعة

**21. Workbench**
```
A sturdy handmade survival workbench: a thick top of split weathered pale ash logs on four log legs with bark patches, cross braces lashed with hand-twisted pale tan-green nettle-fiber cord, a stone vise block on one end, on the top a rusty hand saw, a grey-black flint knife, two coils of pale tan-green nettle cord, a jar of dark amber pine pitch, a rusty hammer-marked steel hatchet head waiting to be fitted and a blue blueprint paper pinned down with a nail. Handmade survival craft, realistic PBR materials, single object, no base, no background
```
**22. Forge**
```
A handmade survival blacksmith forge: a waist-high box built of stacked grey stones and dried clay, a charcoal fire pit on top with black charcoal and a faint orange glow, a worn leather bellows with a pale ash wood frame on the side, a short chimney of stacked stones, a tree-stump anvil beside it with an old rusty steel block on top, iron tongs and a dark hammer-marked steel bar resting on the edge. Handmade survival craft, realistic PBR materials, single object, no base, no background
```
**23. BlueprintScroll**
```
A rolled sheet of old faded blue engineering blueprint paper with worn creased edges, tied with hand-twisted pale tan-green nettle-fiber cord, one corner unrolled showing white technical line drawings of an axe head and a pickaxe head. Handmade survival game prop, realistic PBR materials, single object, no base, no background
```

### السياج والطريق والإنارة

**24. PalisadeWall**
```
A straight section of defensive survival palisade wall: a tight row of upright weathered pale ash logs with sharpened pointed tops, bark partly peeled, bound together with thick hand-twisted pale tan-green nettle-fiber cord at two heights, one horizontal brace log lashed behind. Handmade survival camp building piece, realistic PBR materials, single object, no base, no background
```
**25. PlankFence**
```
A straight section of low rustic survival fence: three rough split planks of weathered pale ash wood nailed across two upright log posts with bark patches, rusty nail heads, hand-twisted pale tan-green nettle-fiber cord lashings at each post. Handmade survival camp building piece, realistic PBR materials, single object, no base, no background
```
**26. FenceGate**
```
A rustic survival gate for a log fence: rough split planks of weathered pale ash wood in a square frame with a diagonal brace, hinges made of loops of thick hand-twisted pale tan-green nettle-fiber cord, a simple sliding wooden latch, a few rusty nails. Handmade survival camp building piece, realistic PBR materials, single object, no base, no background
```
**27. GravelPath**
```
A square, very flat tile of rough survival gravel path: packed small grey stones and brown dirt with a few flat grey stepping stones pressed in, edges blending into soil, almost no height, like a ground decal seen from above. Handmade survival camp ground piece, realistic PBR materials, single object, no base, no background
```
**28. PlankWalk**
```
A flat rectangular section of rustic survival boardwalk: split planks of weathered pale ash wood laid side by side across two log runners with bark patches, lashed with hand-twisted pale tan-green nettle-fiber cord, slightly worn and muddy, low and flat. Handmade survival camp ground piece, realistic PBR materials, single object, no base, no background
```
**29. StandingTorch**
```
A tall standing survival torch, unlit, no fire: a straight pole of weathered pale ash wood stuck in a small pile of grey stones, on top a thick head of pale tan-green nettle fiber soaked in dark glossy amber pine pitch, bound tight with hand-twisted nettle-fiber cord, the soaked head dark and sticky. Handmade survival camp prop, realistic PBR materials, single object, no base, no background
```
**30. Brazier**
```
A survival brazier, unlit, no fire: an old rusty steel bucket punched with rows of holes, standing on three hand-forged dark steel legs with hammer marks, filled with chunky black charcoal, orange-brown rust and black forge scale on the metal. Handmade survival camp prop, realistic PBR materials, single object, no base, no background
```
**31. WallTorch**
```
A short survival wall torch, unlit, no fire: a handle of weathered pale ash wood with a head of pale tan-green nettle fiber soaked in dark glossy amber pine pitch and bound with nettle-fiber cord, held in a hand-forged rusty steel bracket with hammer marks and two nail holes, made to be nailed on a wall. Handmade survival camp prop, realistic PBR materials, single object, no base, no background
```

## ملاحظات

- 2026-12-05: البرومبتات انكتبت من جديد، كل واحد كامل ويه ستايله (ما كو سطر ستايل منفصل بعد).
- المشاعل والمنقل **بدون نار** بالموديل: النار واللمعة تنضاف باللعبة (Niagara + ضوء) حتى تنطفي وتشتعل.
- الطريق (27، 28) لازم يكون **مسطح جداً**: يتمدد على الأرض كقطع 3×3 م.
- إذا Tripo طلع الحبل بلون مختلف بين القطع، أعد بس القطعة اللي شاذة. اللون المرجعي هو FiberRope (رقم 3).
- المجموع 31 موديل.
