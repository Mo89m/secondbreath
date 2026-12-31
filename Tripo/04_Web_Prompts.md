# Tripo — برومبتات لموقع Tripo (رصيد الويب)

رصيد الـ CLI (حساب المطورين) قليل، فالقطع الكبيرة والشخصيات تتولّد من **موقع Tripo Studio** برصيدك (3675).

## شلون تولّد كل وحدة
1. **Text to 3D**، الصق البرومبت بالضبط (وياه سطر النهاية تحت).
2. الإعدادات:
   - **AI Model:** أحدث موديل موجود (P2.0 أو أحسن).
   - **Texture:** شغّل **PBR** + أعلى دقة (2K أو 4K للكبار).
   - **Topology:** Triangle. **Polycount:** مثل الجدول.
   - **Number of Generation:** 4، واختار الأحسن.
   - **T-Pose:** شغّله **بس** للشخصيات (القسم ب).
3. **Download:** صيغة **GLB** (أو FBX ويا الخامات).
4. حط كل موديل بمجلد اسمه نفس الاسم بالجدول:
   `C:\Users\moham\Downloads\tripo2_raw\<الاسم>\model.glb`
   (مثلاً `...\tripo2_raw\StoneCottage\model.glb`)
5. گلّي "خلصت"، وأنا أحوّلها وأستوردها وأحطها باللعبة.

## سطر النهاية (ينضاف لكل برومبت بالقسم أ)
```
game-ready asset, realistic PBR textures, clean topology, single object, centered, no text, no logos, no people
```

## أ. قطع ومباني

| الاسم | Polycount | يسد أي نقص (Purchase_List) |
|---|---|---|
| StoneCottage | 30000 | #15 قرية المرتفعات A2 — بيت حجر |
| StoneCottageB | 30000 | #15 — بيت حجر ثاني، شكل مختلف |
| MountainClinic | 40000 | #15 — عيادة القرية |
| BlueHouse | 40000 | #14 البيت الأزرق (الفصل 3 والنهاية) — من برّا |
| LabWallPanel | 30000 | #5 — قطعة حايط مختبر بشاشات |
| IsolationGlassWall | 30000 | #5 — جدار زجاج غرفة العزل بإطار |

> الـ CLI جرّب هذول الثنين (الدفعة 4) بس طلعن كونسول وخزانة مو حيطان، فبالموقع اختار نتيجة **مسطّحة** مثل حايط.

### StoneCottage
```
Small old mountain stone cottage, rough grey stone walls, one wooden door, two small windows with wooden shutters, a slate roof with a stone chimney, moss on the stones, a wooden bench by the door, abandoned, post-apocalyptic, realistic
```
### StoneCottageB
```
Old two-storey mountain stone house, rough stacked stone walls, a wooden balcony on the upper floor, a pitched roof of dark slate, a wooden door with iron hinges, small square windows, firewood stacked against the wall, weathered, realistic
```
### MountainClinic
```
Small mountain village clinic building, whitewashed stone walls, a wide wooden door with a small porch roof, two windows with white curtains, a flat roof with a water tank, a painted red heart and heartbeat line on the wall above the door, weathered, realistic
```
> (قاعدة اللعبة: ماكو هلال أو صليب — رمز الطب = قلب + نبضة.)

### BlueHouse
```
Small old one-storey American country house painted faded sky blue, white window frames, a front porch with two wooden steps, a low pitched roof with a flat walkable section and a short ladder at the side, a small chimney, peeling paint, weeds round the base, post-apocalyptic, realistic
```
### LabWallPanel
```
Sci-fi laboratory wall panel section 4 meters wide and 3 meters tall, white and grey modular panels, three dark wall monitors, a row of switches and status lights, cable trays and pipes along the top, grime and scratches, abandoned research facility, realistic
```
### IsolationGlassWall
```
Thick glass isolation wall section 4 meters wide and 3 meters tall in a heavy white steel frame, a small sliding pass-through hatch in the middle, a speaker grille and a red intercom button on the frame, scratched glass, abandoned laboratory, realistic
```

## ب. شخصيات (شغّل T-Pose + Rig)

> **⛔ (2026-12-26) الموديلين AshGiant وLauraAsh قدام وانبدلوا. لا تولّدهم من جديد بهذي البرومبتات.** الشكل الصحيح بـ `Docs/Story/01_Canon.md` القسم 8: لورا حوالي 55 والرماد بذراعها اليسرى وكتفها ورقبتها بس، والضخام رجال حقيقيين (2.10 م الحد) عليهم قشرة، بلا توهّج. انسوّوا ببلندر من أجسام حزمنا (27-12: `LauraAsh2`، `AshGiant2`)، وبعدهم ما ثبتوا باللعب.

| الاسم | ليش | ملاحظة |
|---|---|---|
| ~~AshGiant~~ (انبدل) | #4 الرماديين الضخام + الزعيم (الفصل 13) | بعد التوليد: **Rig** (Biped) + **Animation** walk/attack إذا متوفرة |
| ~~LauraAsh~~ (انبدل) | #10 لورا (الفصل 13-15) | Rig Biped |

### AshGiant (قديم، لا تستعمله)
```
Huge hulking grey ash-covered mutant giant, 3 meters tall, massive arms and hunched shoulders, cracked grey skin like dried ash with faint glowing green cracks, torn remains of a work jumpsuit, bald head, standing in T-pose, full body, game character, realistic PBR textures, clean topology, centered, no text
```
### LauraAsh (قديم، لا تستعمله)
```
Woman scientist in her late thirties, short dark hair, wearing a torn white lab coat over grey clothes, the left half of her body from the shoulder to the hip covered in cracked grey ash like stone, standing in T-pose, full body, game character, realistic PBR textures, clean topology, centered, no text
```
