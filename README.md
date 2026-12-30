# YDL 3.7V LiPo Battery 3D STEP Models & Engineering Spec Database

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![LiPo Cells](https://img.shields.io/badge/3.7V_LiPo_Catalog-529_Models-075e70.svg)](data/lipo-cells.csv)
[![Certified Models](https://img.shields.io/badge/IEC_62133--2_%2F_UN38.3-37_Models-16a34a.svg)](docs/certified-models.md)
[![3D STEP Generator](https://img.shields.io/badge/Interactive_3D_STEP-3d.ydlbattery.com-1e2d7d.svg)](https://3d.ydlbattery.com/?utm_source=github&utm_medium=3d&utm_campaign=lipo-battery-cad-and-specs&utm_content=readme_badge)

Open-source **3D CAD (`.step`) models**, a **529-model 3.7V LiPo pouch cell specification dataset (`CSV` / `JSON`)**, a zero-dependency **Python enclosure sizing CLI**, and hardware design references for PCB and mechanical engineers.

> **Need a custom size, wire length, or connector in STEP format right now?**
> Use our free browser-based **[Interactive 3D LiPo Battery STEP Generator](https://3d.ydlbattery.com/?utm_source=github&utm_medium=3d&utm_campaign=lipo-battery-cad-and-specs&utm_content=readme_callout)** to configure thickness, width, length, lead length, and JST connector type and download a 3D STEP file immediately.

---

## Included 3D STEP Models

All `.step` files follow `ISO-10303-21` (Open CASCADE AP214) and are free to use in commercial and open-source hardware designs.

| Model | Dimensions (T × W × L) | Rating | Configuration | Certifications | STEP File | Reference |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **503450** | `5.0 × 34 × 50 mm` | 3.7V / 1000mAh (3.70Wh) | JST PHR-2 (2.0 mm) | IEC 62133-2, EN 62133-2, UL 62133, UN38.3 | [`YDL_503450_5x34x50mm_jst-phr-2.step`](models/step/YDL_503450_5x34x50mm_jst-phr-2.step) | [Product Page](https://ydlbattery.com/products/3-7v-1000mah-503450-lithium-polymer-ion-battery?utm_source=github&utm_medium=3d&utm_campaign=lipo-battery-cad-and-specs&utm_content=step_503450) |
| **102050** | `10.0 × 20 × 50 mm` | 3.7V / 1000mAh (3.70Wh) | JST PHR-2 (2.0 mm) | IEC 62133-2, UN38.3 | [`YDL_102050_10x20x50mm_jst-phr-2.step`](models/step/YDL_102050_10x20x50mm_jst-phr-2.step) | [Product Page](https://ydlbattery.com/products/3-7v-1000mah-102050-lithium-polymer-ion-battery?utm_source=github&utm_medium=3d&utm_campaign=lipo-battery-cad-and-specs&utm_content=step_102050) |
| **602525** | `6.0 × 25 × 25 mm` | 3.7V / ~350–400mAh | JST PHR-2 (2.0 mm) | Custom build | [`YDL_602525_6x25x25mm_jst-phr-2.step`](models/step/YDL_602525_6x25x25mm_jst-phr-2.step) | [3D Generator](https://3d.ydlbattery.com/?model_name=602525&utm_source=github&utm_medium=3d&utm_campaign=lipo-battery-cad-and-specs&utm_content=step_602525) · [Custom Inquiry](https://ydlbattery.com/pages/custom-3-7v-lipo-battery?utm_source=github&utm_medium=3d&utm_campaign=lipo-battery-cad-and-specs&utm_content=step_602525) |
| **523450** | `5.2 × 34 × 50 mm` | 3.7V / 1000mAh (3.70Wh) | Standard pouch cell | — | [`YDL_523450_5.2x34x50mm.step`](models/step/YDL_523450_5.2x34x50mm.step) | [Product Page](https://ydlbattery.com/products/ydl-3-7v-1000mah-523450-lithium-polymer-battery?utm_source=github&utm_medium=3d&utm_campaign=lipo-battery-cad-and-specs&utm_content=step_523450) |
| **5758102** | `5.7 × 58 × 102 mm` | 3.7V / 5000mAh (18.5Wh) | 3-Wire + 10kΩ NTC (Bare Wire) | — | [`YDL_5758102_5.7x58x102mm_10k-ntc_bare-wire.step`](models/step/YDL_5758102_5.7x58x102mm_10k-ntc_bare-wire.step) | [Product Page](https://ydlbattery.com/products/3-7v-5000mah-5758102-lithium-polymer-ion-battery?utm_source=github&utm_medium=3d&utm_campaign=lipo-battery-cad-and-specs&utm_content=step_5758102) |

---

## Find a Battery by Enclosure Dimensions (Python CLI)

Zero external dependencies (Python 3 standard library only). Filter all **529 cells** by maximum enclosure cavity size, LiPo swelling allowance, capacity, or certification status:

```bash
# Find IEC 62133 / UN38.3 certified cells that fit a 6.0 x 35 x 55 mm bay with 10% swelling margin
python3 scripts/find_battery.py --max-t 6.0 --max-w 35 --max-l 55 --swelling-pct 10 --certified --limit 6
```

Sample output:

```text
Model   mAh   Wh    Size (T x W x L mm)  Cert  STEP  Product URL
------  ----  ----  -------------------  ----  ----  -------------------------------------------------------------------------------
503450  1000  3.70  5 x 34 x 50          Yes   Yes   https://ydlbattery.com/products/3-7v-1000mah-503450-lithium-polymer-ion-battery
423448  700   2.59  4.2 x 34 x 48        Yes   -     https://ydlbattery.com/products/3-7v-700mah-423448-lithium-polymer-ion-battery
503040  600   2.22  5 x 30 x 40          Yes   -     https://ydlbattery.com/products/3-7v-600mah-503040-lithium-polymer-ion-battery
503035  500   1.85  5 x 30 x 35          Yes   -     https://ydlbattery.com/products/3-7v-500mah-503035-lithium-polymer-ion-battery
502535  450   1.67  5 x 25 x 35          Yes   -     https://ydlbattery.com/products/3-7v-450mah-502535-rechargeable-lipo-battery
502025  200   0.74  5 x 20 x 25          Yes   -     https://ydlbattery.com/products/3-7v-200mah-502025-lithium-polymer-ion-battery
```

More examples:

```bash
# Search by model prefix and export JSON
python3 scripts/find_battery.py --model 502030 --format json

# List only models with bundled STEP files as a Markdown table
python3 scripts/find_battery.py --step-only --format markdown

# Find thin wearable cells <= 3.5 mm thick with >= 150 mAh
python3 scripts/find_battery.py --max-t 3.5 --min-mah 150 --sort thickness
```

---

## Datasets & Compliance Index

| File | Description | Records |
| :--- | :--- | ---: |
| [`data/lipo-cells.csv`](data/lipo-cells.csv) | 3.7V LiPo pouch cells (`model`, `voltage_v`, `capacity_mah`, `energy_wh`, `thickness_mm`, `width_mm`, `length_mm`, `certified`, `safety_standards`, `step_file`, `product_url`) | 529 |
| [`data/lipo-cells.json`](data/lipo-cells.json) | Same catalog in structured JSON format | 529 |
| [`data/certified-models.csv`](data/certified-models.csv) | Models with ready-to-supply IEC 62133-2, EN 62133-2, UL 62133, UN38.3 & MSDS documentation | 37 |

---

## Hardware Engineering Reference Guides

- **[Certified Models Index (`docs/certified-models.md`)](docs/certified-models.md)** — Full 37-model table covering 30 LiPo pouch cells and 7 battery packs with IEC 62133-2 / UL 62133 / UN38.3 / Class 9 DG notes.
- **[JST & Micro Connector Polarity Guide (`docs/jst-connector-polarity.md`)](docs/jst-connector-polarity.md)** — PH 2.0 / SH 1.0 / GH 1.25 / Molex PicoBlade pinout checks, reverse-polarity warnings, wire gauge table, and 3-wire 10kΩ NTC pinouts.
- **[Enclosure & Mechanical Clearance Guide (`docs/enclosure-clearance-design.md`)](docs/enclosure-clearance-design.md)** — 8–10% swelling margin, side-seal width allowance, PCM terrace protection, and wire bend radius rules.
- **[LiPo Naming Convention (`docs/lipo-naming-convention.md`)](docs/lipo-naming-convention.md)** — How to decode 6-digit (`TTWWLL`) and 7-digit (`TTWWLLL`) pouch battery model codes.

---

## Custom Batteries & Official Resources

- **Official Website:** [ydlbattery.com](https://ydlbattery.com/?utm_source=github&utm_medium=3d&utm_campaign=lipo-battery-cad-and-specs&utm_content=readme_resources)
- **Interactive 3D STEP Generator:** [3d.ydlbattery.com](https://3d.ydlbattery.com/?utm_source=github&utm_medium=3d&utm_campaign=lipo-battery-cad-and-specs&utm_content=readme_resources)
- **Custom 3.7V LiPo Battery Configurator & RFQ:** [ydlbattery.com/pages/custom-3-7v-lipo-battery](https://ydlbattery.com/pages/custom-3-7v-lipo-battery?utm_source=github&utm_medium=3d&utm_campaign=lipo-battery-cad-and-specs&utm_content=readme_resources)
- **Technical Guides Hub:** [ydlbattery.com/pages/technical-guides](https://ydlbattery.com/pages/technical-guides?utm_source=github&utm_medium=3d&utm_campaign=lipo-battery-cad-and-specs&utm_content=readme_resources)

## License

MIT License — see [LICENSE](LICENSE). All STEP files, CSV/JSON datasets, and engineering scripts may be freely used in personal, academic, open-source, and commercial hardware projects.
