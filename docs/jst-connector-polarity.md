# JST & Micro Battery Connector Polarity Guide

Incorrect battery polarity is one of the fastest ways to damage a charging IC (e.g., TP4056, MCP73831, BQ24075) during hardware bring-up. **Never assume a JST connector's pinout by color or connector family alone** — always verify red (`+`) and black (`-`) wire positions against your PCB silkscreen and schematic before plugging in.

---

## 1. Visual Polarity Check (Latch Facing Up)

When holding a 2-pin housing with the **locking tabs / latch facing UP** and the **open pin side facing TOWARD you** (wire leads exiting away from you):

| Convention | Pin 1 (Left) | Pin 2 (Right) | Common Ecosystems |
| :--- | :--- | :--- | :--- |
| **Standard / Adafruit / SparkFun (PH 2.0)** | **Black (`-` GND)** | **Red (`+` VBAT)** | Most Adafruit Feather, SparkFun LiPo chargers, many IoT dev boards |
| **Reverse Polarity** | **Red (`+` VBAT)** | **Black (`-` GND)** | Some RC receivers, legacy medical/industrial boards, custom OEM harnesses |

> **Field Rule:** With the female battery plug and male PCB header aligned in their mated orientation, verify that **Red (`+`)** on the battery aligns with **`+` / `VBAT`** on the PCB before power-on. If reversed, you can unlatch the metal crimp pins with fine tweezers and swap them cleanly without cutting wires.

---

## 2. Common LiPo Battery Connectors Compared

| Connector Series | Pitch | Max Current (Typical) | Typical Wire Gauge | Common Use Cases |
| :--- | :--- | :--- | :--- | :--- |
| **JST SH (1.0 mm)** | 1.00 mm | ~1.0 A | 28–30 AWG | Ultra-thin wearables, smart rings, hearing/sensor nodes |
| **JST GH (1.25 mm)** | 1.25 mm | ~1.0 A | 28–30 AWG | Compact drones, Pixhawk telemetry, miniature handhelds |
| **Molex PicoBlade (1.25 mm)** | 1.25 mm | ~1.0 A | 28–30 AWG | Medical sensors, compact industrial instruments |
| **JST ZH (1.5 mm)** | 1.50 mm | ~1.0 A | 26–28 AWG | Compact IoT loggers, handheld meters |
| **JST PH (2.0 mm)** | 2.00 mm | ~2.0 A | 24–26 AWG | Most 200 mAh – 3000 mAh 3.7V LiPo dev boards & ESP32/nRF52 devices |
| **JST XH (2.5 / 2.54 mm)** | 2.50 mm | ~3.0 A | 22–24 AWG | Higher-current 3.7V–7.4V packs, balance leads, bench equipment |

> Note: Connector current ratings depend on mating contact material, ambient temperature, and wire gauge. For continuous currents above 2 A on a 2.0 mm pitch, verify contact temperature rise or move to JST XH / dual-pin / bare leads.

---

## 3. Recommended Wire Gauge by Continuous Current

| Continuous Current | Recommended Wire (UL1007 / UL1571 / Silicone) | Notes |
| :--- | :--- | :--- |
| ≤ 0.5 A | 28–30 AWG | Ultra-flexible for tight bend radii in wearables |
| 0.5 A – 1.5 A | 26 AWG | Standard pairing for JST PH 2.0 mm on 300–1500 mAh cells |
| 1.5 A – 3.0 A | 22–24 AWG | Recommended for 2000–5000 mAh cells to minimize voltage drop |
| 3.0 A – 6.0 A | 18–20 AWG | High-discharge packs; keep lead length short |

---

## 4. 3-Wire NTC Thermistor Pinout (Optional)

When a 3.7V LiPo pack includes an integrated temperature sensor (typically **10 kΩ NTC @ 25 °C, B = 3950** or **B = 3435**, e.g. `5758102-10k-NTC-Bare-Wire`):

- **Red:** `VBAT (+)`
- **White / Yellow:** `NTC` (connected between `NTC` and `GND`, or isolated per charger IC datasheet)
- **Black:** `GND (-)`

Always confirm whether your charger IC (such as BQ24295, BQ25895, nPM1300) expects a 10 kΩ B3950 or B3380/B3435 curve and whether the NTC shares battery `GND`.

---

## Official YDL Battery References

- [Understanding Lithium Battery Terminal Polarity](https://ydlbattery.com/pages/understanding-lithium-battery-terminal-polarity?utm_source=github&utm_medium=3d&utm_campaign=lipo-battery-cad-and-specs&utm_content=doc_jst_polarity)
- [JST PH 2.0 Small Battery Connector Guide](https://ydlbattery.com/blogs/knowledge-about-lipo-battery/ph2-0-small-battery-connector-guide?utm_source=github&utm_medium=3d&utm_campaign=lipo-battery-cad-and-specs&utm_content=doc_jst_polarity)
- [Battery Connector Reference Table](https://ydlbattery.com/pages/connector-in-one-table?utm_source=github&utm_medium=3d&utm_campaign=lipo-battery-cad-and-specs&utm_content=doc_jst_polarity)
