# Tripo — مجموعة 16: محطة التنقية (2026-12-14)

كل منطقة بيها محطة تنقية فوك الأرض. فيها:
- بناية بيها مولّد كهرباء ضخم؛
- غرفة لوحة تحكم؛
- برج تصفية هواء عالي مركّب من عدة قطع.

كل جهاز إله قطع تنفك وتنركّب، حتى نسوي مهمات تصليح وتجميع.

## الطريقة (نفس الدفعات اللي فاتت)
1. حط البرومبت بـGemini حتى يطلعلك صورة، واختار الصورة اللي الأماكن الفارغة بيها واضحة.
2. بـTripo استخدم **Image to 3D** من الصورة.
3. حط الملفات بـ`Downloads/tripo/16` بنفس أسماء القطع (مثلاً `PlantGenerator.glb`)، وأني أدخّلهن وأركّبهن.

## إعدادات Tripo
| القطعة | الوضع | Polycount | Texture |
|---|---|---|---|
| قطع البرج، المولد، مكتب التحكم، البناية | **HD Model** | 20000–30000 | PBR 2K أو 4K |
| اللوحات الجدارية، الخزان، المحولة | HD Model | 15000 | PBR 2K |
| القطع اللي تنفك (مضخة، مروحة، فلتر...) | Smart Mesh | 5000 | PBR 1K |

- Topology: **Triangle**.
- Number of Generation: **4**، وتختار الأحسن.
- AI Model: P2.0.
- T-Pose: مطفّي.
- Privacy: خاص.

## الستايل الموحّد
هذا السطر ينضاف بآخر **كل** برومبت حتى تطلع القطع كلها من نفس العالم:
```
weathered post-apocalyptic industrial style, faded grey-green paint, yellow and black safety stripes, rust streaks, dust, scratches, game-ready asset, realistic PBR textures, clean topology, single object, centered, neutral grey background, no text, no logos, no people
```

## قطع عدنا من قبل، ما تحتاج تسويهن
DriveBelt, FuelFilter, CarBattery, SparkPlug, CircuitBoard, CircuitBoardSmall, Fuse, FuseBox, Breaker, BreakerPanel, CableCoil, JunctionBox, ValveWheel, ValveManifold, AirFilterCartridge, BrokenPipe, ServerRack, OldCRTTV, Multimeter, Toolbox, Wrench_HD, Screwdriver_HD.

البناية نفسها (جدران، أرضية، سقف، درج داخلي): أركّبها أني من الحزم اللي عدنا، لأن Tripo ما يطلّع بناية تنمشي من جوه. من Tripo نحتاج الأجهزة والبرج والقطع اللي تميّز المكان.

---

## A. البرج (يتركّب من 5 قطع فوك بعض، ارتفاعه الكلي ~28 م)
كل قطعة **أسطوانة قطرها 5 م**، وجهها العلوي والسفلي **مسطّح ونظيف**، حتى تنحط فوك بعض بلا فراغ.

### A1 `TowerBase` — القاعدة (6×6 م، ارتفاع 4 م)
```
Square concrete and steel foundation block for an air purification tower, 6 meters wide and 4 meters tall, heavy riveted steel frame on a concrete plinth, large air intake louvres with metal grilles on all four sides, one small steel maintenance door with a handle on the front side, thick pipes and cable conduits entering at the bottom, a flat round steel collar on top 5 meters across where a cylinder will sit, flat bottom
```

### A2 `TowerFilterStage` — طابق الفلاتر (أسطوانة 5 م، ارتفاع 5 م) — **يتكرر مرتين**
```
Cylindrical steel filter stage section of a giant air purification tower, 5 meters in diameter and 5 meters tall, perfectly flat top and bottom rims with bolt flanges, around the side six large rectangular hatch openings each with an EMPTY slot where a big filter cartridge slides in, hatch doors hinged open, small pressure gauge beside each slot, vertical steel ladder on one side, riveted panels, open stackable module
```

### A3 `TowerFanStage` — طابق المراوح (أسطوانة 5 م، ارتفاع 4 م)
```
Cylindrical steel fan housing section of a giant air purification tower, 5 meters in diameter and 4 meters tall, flat top and bottom rims with bolt flanges, on the side three big round openings with protective grilles, behind each grille an EMPTY fan hub axle with no blades (blades missing), electric motor housings, cable trays, small warning lamps, open stackable module
```

### A4 `TowerCatwalk` — طابق الممشى (أسطوانة 5 م، ارتفاع 3 م)
```
Cylindrical service section of a giant air purification tower, 5 meters in diameter and 3 meters tall, flat top and bottom rims, an outer steel grating catwalk ring 1 meter wide all around with yellow safety railings, a control junction box and a valve wheel on the wall, vertical pipes running up the outside, a ladder continuing up and down, open stackable module
```

### A5 `TowerTop` — الرأس (أسطوانة 5 م تصغر لفوك، ارتفاع 6 م)
```
Top exhaust cap of a giant air purification tower, starts as a 5 meter wide cylinder with a flat bottom bolt flange and narrows into a wide round clean-air exhaust chimney 6 meters tall in total, ring of exhaust vents near the top, a red aviation warning beacon light on the very top, small antenna mast, lightning rod, weathered steel
```

### قطع البرج اللي تنفك
`TowerFilterBlock` — فلتر البرج الكبير:
```
Large rectangular industrial air filter cartridge 120 cm tall, 80 cm wide and 40 cm deep, galvanized steel frame with two carry handles on the front, dense folded white-grey filter pleats visible through a metal mesh, some soot stains, realistic
```
`TowerFanRotor` — المروحة:
```
Industrial axial fan rotor with 6 wide curved steel blades, 180 cm in diameter, central hub with a bolt pattern and a keyed axle hole, scratched grey metal, one blade slightly bent, realistic
```

---

## B. المولّد الضخم

### B1 `PlantGenerator` — المولد (6 م طول، 2.5 م عرض، 3 م ارتفاع)
```
Huge industrial diesel power generator, 6 meters long, 2.5 meters wide, 3 meters tall, on a heavy steel skid base, big inline engine block with the side service covers removed showing EMPTY mounting places: an empty square bay where a radiator goes at the front, an empty socket for a fuel injection pump on the side of the engine, an empty cradle for a starter motor, an empty bracket for a battery, bare pulleys with no belt on them, a large alternator drum at the back with a cable output box, exhaust pipe stub on top without its muffler, control box with dead gauges, flat bottom
```

### قطع المولد اللي تنفك
`GenRadiator` — الرادياتير:
```
Large engine radiator core for an industrial generator, 140 cm wide and 120 cm tall and 20 cm deep, fine copper-brown cooling fins in a black steel frame, top and bottom water pipe necks, a filler cap, dented corner, realistic
```
`GenFuelPump` — مضخة الوقود:
```
Diesel fuel injection pump for a big industrial engine, 45 cm long, cast aluminium body with a row of six fuel line outlets on top, a drive gear at one end, mounting flange with bolt holes, oily grime, realistic
```
`GenStarterMotor` — السلف:
```
Heavy duty starter motor for a large diesel engine, 40 cm long cylinder, black painted body with a solenoid on top, small pinion gear at the front, copper terminal posts, mounting bracket, realistic
```
`GenMuffler` — الصالنصة:
```
Industrial generator exhaust muffler, horizontal steel drum 120 cm long and 45 cm wide with an inlet pipe flange underneath and a short curved rain-cap outlet pipe on top, heat-scorched rusty steel, mounting straps, realistic
```

### B2 `DieselTank` — خزان الوقود (خارج البناية)
```
Outdoor diesel fuel storage tank, horizontal steel cylinder tank 4 meters long and 1.8 meters in diameter on two concrete saddle supports, fill cap and vent on top, a hand pump with a crank handle at one end, fuel pipe going down into the ground, faded red-brown paint, flat bottom
```

### B3 `PowerTransformer` — المحوّلة (خارج البناية)
```
Electrical power transformer unit, grey steel box 2 meters wide, 1.5 meters deep, 2.2 meters tall with vertical cooling fins on the sides, three ceramic insulator bushings on top with thick cables, a warning lightning bolt symbol plate without text, on a concrete pad, chain-link around it is NOT included, flat bottom
```

---

## C. غرفة لوحة التحكم

### C1 `PlantControlDesk` — مكتب التحكم الرئيسي (4 م عرض، منحني)
```
Large curved industrial control room desk console, 4 meters wide, 1.2 meters tall at the back, angled front panel covered with rows of switches, knobs and round analog gauges, three EMPTY monitor frames with no screens in them, two EMPTY rectangular slots on the panel where plug-in circuit modules go, a big EMPTY keyhole for a master key switch, a row of six EMPTY indicator lamp sockets, a red emergency stop button, cable bundles hanging out under the desk, scratched steel, flat bottom
```

### C2 `PlantMimicBoard` — لوحة المخطط الجدارية (4 م عرض، 2 م ارتفاع)
```
Wall-mounted industrial mimic diagram board, 4 meters wide and 2 meters tall, dark green panel showing a simple process diagram made of coloured lines and symbols for a tower, a generator and pipes, small round indicator lamps along the lines, NO letters or words anywhere, steel frame, a few lamps broken, flat back
```

### C3 `PlantRelayCabinet` — خزانة الريلايات (1 م عرض، 2 م ارتفاع)
```
Tall industrial relay cabinet, steel cabinet 1 meter wide, 2 meters tall, 60 cm deep, front door hinged wide open, inside rows of DIN rails with some relay modules plugged in and several EMPTY gaps, a column of cable ducts, two EMPTY fuse holders, loose cut wires with bare copper ends, flat back
```

### قطع غرفة التحكم اللي تنفك
`ControlModule` — موديول التحكم:
```
Plug-in industrial control module card, 30 cm long and 20 cm tall, green circuit board inside a steel half-cover with a pull handle on the front edge, a row of small lamps and a connector strip at the back edge, realistic
```
`MasterKeySwitch` — مفتاح التشغيل:
```
Heavy industrial master key for a control panel, 12 cm long brass key with a big round red plastic head and a short chain with a steel tag (blank tag, no text), realistic
```
`IndicatorLamp` — لمبة البيان:
```
Industrial panel indicator lamp, 6 cm round chrome bezel with a green glass lens and a threaded back with two terminals, realistic
```
`MonitorCRT` — شاشة:
```
Old square industrial CRT monitor for a control desk, 45 cm wide beige-grey plastic and steel housing, curved dark screen, ventilation slots, a cable at the back, realistic
```

---

## D. البناية من برّه (اختياري، يميّز المحطة من بعيد)
### D1 `PlantRollerDoor` — باب الحديد الكبير (5×5 م)
```
Large industrial roller shutter door with its steel frame, 5 meters wide and 5 meters tall, horizontal corrugated steel slats half rolled up showing a dark opening below, motor box on top, yellow and black striped bottom edge, flat back
```
### D2 `PlantPipeRack` — رف الأنابيب (6 م طول)
```
Outdoor industrial pipe rack, steel frame 6 meters long and 4 meters tall carrying three large horizontal pipes and two cable trays, small valve wheels on the pipes, braces and bolts, flat bottom, straight ends so racks can join end to end
```

## E. المرجل (اختياري؛ ينحط بقاعة المولّد)
### E1 `BasementBoiler` — المرجل
```
Old cast-iron heating boiler, 2 meters wide, 1.5 meters deep, 2 meters tall, round furnace door with a small window, pressure gauge and thermometer on the front, thick insulated pipes going up into the ceiling, a coal shovel leaning on its side, heavy rust and soot, flat bottom
```

---

## الأولوية إذا الوقت ضيق
1. البرج: A1–A5 + TowerFilterBlock + TowerFanRotor.
2. المولد: B1 + GenRadiator + GenFuelPump + GenStarterMotor + GenMuffler.
3. غرفة التحكم: C1 + C3 + ControlModule + MasterKeySwitch + IndicatorLamp.
4. الباقي: C2, MonitorCRT, B2, B3, D1, D2, E1.

المجموع: 26 قطعة جديدة.
