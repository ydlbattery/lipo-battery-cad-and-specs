# LiPo Pouch Enclosure & Mechanical Clearance Guide

Lithium-polymer (LiPo) pouch cells use a soft aluminum-laminate film rather than a rigid metal can. Designing proper mechanical clearance in your CAD assembly prevents premature cell swelling stress, enclosure bowing, and internal short circuits.

---

## 1. Thickness Clearance (Swelling & Tolerance)

- **Reserve 8% to 10% extra thickness** (minimum `+0.5 mm` on thin cells) above the nominal cell thickness.
  - Example: A `503450` cell has a nominal thickness of `5.0 mm`. Design the battery bay height to at least **`5.5 mm`** (`5.0 mm + 10%`).
- **Use compressible foam pads** (e.g., 0.5–1.0 mm PORON or EVA) on the top face rather than rigid ribs pressing directly on the pouch. Rigid point loads can dent the separator over vibration cycles.
- You can account for this automatically in the sizing CLI:
  ```bash
  python3 scripts/find_battery.py --max-t 6.0 --max-w 35 --max-l 55 --swelling-pct 10
  ```

---

## 2. Width & Length Margins (Sealing Tabs & PCM)

- **Side-seal width (`W`):** Standard pouch cells have folded side heat-seals along the long edges. Leave **`+0.5 mm to +1.0 mm`** total width clearance in the pocket so the cell slides in without scraping the aluminum-laminate edge.
- **Length (`L`) & Protection Circuit Module (PCM):**
  - On standard protected cells, the PCM sits on the top terrace (where the nickel tabs exit) and is wrapped in Kapton/protective tape.
  - While the model code (`TTWWLL`) represents nominal finished dimensions, always reserve **`+2.0 mm to +4.0 mm`** along the wire-exit end for **lead wire bend radius** and strain relief.
- **Never pinch or crease the top terrace seal** against an enclosure boss or screw post.

---

## 3. PCB & Enclosure Safety Rules

1. **No sharp edges:** Keep through-hole PCB pins, un-chamfered ribs, and self-tapping screw tips away from the pouch body. Add an insulating Mylar/fish-paper barrier if the battery sits directly behind a mainboard.
2. **Avoid adhesive directly on weak seams:** Use double-sided acrylic/VHB tape on the flat central body of the pouch, never across the top terrace or wire solder joints.
3. **Thermal isolation:** Keep the battery bay separated from high-dissipation components (buck/boost inductors, power amplifiers, SoCs) to stay within typical `0 °C – 45 °C` charge / `-20 °C – 60 °C` discharge limits.
4. **PCM & Cutoff Voltage:** Standard 1S LiPo PCM boards provide over-charge (~4.25–4.30 V), over-discharge (~2.75–3.0 V), over-current, and short-circuit protection.

---

## Official YDL Battery References

- [3.7V LiPo Battery PCM Protection Board Guide](https://ydlbattery.com/blogs/lipo-battery-technology/3-7v-lipo-battery-pcm-protection-board-guide?utm_source=github&utm_medium=3d&utm_campaign=lipo-battery-cad-and-specs&utm_content=doc_enclosure_clearance)
- [Custom 3.7V LiPo Battery Configurator & Engineering Quote](https://ydlbattery.com/pages/custom-3-7v-lipo-battery?utm_source=github&utm_medium=3d&utm_campaign=lipo-battery-cad-and-specs&utm_content=doc_enclosure_clearance)
- [Interactive 3D STEP Battery Generator](https://3d.ydlbattery.com/?utm_source=github&utm_medium=3d&utm_campaign=lipo-battery-cad-and-specs&utm_content=doc_enclosure_clearance)
