# LiPo Pouch Battery Naming Convention (`TTWWLL`)

Most 3.7V Lithium Polymer (LiPo) pouch cells follow a **6-digit or 7-digit dimensional model code** (`TTWWLL` or `TTWWLLL`) representing **Thickness × Width × Length** in millimeters.

---

## 1. 6-Digit Code (`TTWWLL`)

| Digits | Meaning | Example: `503450` | Example: `103450` | Example: `402030` |
| :--- | :--- | :--- | :--- | :--- |
| `TT` | Thickness | `50` → **5.0 mm** | `10` → **10.0 mm** | `40` → **4.0 mm** |
| `WW` | Width | `34` → **34 mm** | `34` → **34 mm** | `20` → **20 mm** |
| `LL` | Length | `50` → **50 mm** | `50` → **50 mm** | `30` → **30 mm** |

> **Why does `10` mean `10.0 mm` instead of `1.0 mm`?**
> When the first two digits are `10`–`25` (e.g., `102050`, `103450`, `112852`, `126090`), they almost always indicate **10.0 mm – 25.0 mm** thickness. Ultra-thin `1.0 mm` cells are typically written `01xxxx` (e.g., `013050` = `1.0 × 30 × 50 mm`, 100 mAh). Capacity quickly confirms which one it is: a `102050` cell at 1000 mAh has ~100 mAh/cm³ (10 mm thick), whereas a 1 mm cell of that footprint could only hold ~100 mAh.

---

## 2. 7-Digit Code (`TTWWLLL`)

When cell length reaches **100 mm or longer**, the length field expands from 2 digits to 3 digits:

| Model Code | Thickness (`TT`) | Width (`WW`) | Length (`LLL`) | Typical Capacity |
| :--- | :--- | :--- | :--- | :--- |
| `5758102` | `5.7 mm` | `58 mm` | `102 mm` | 5000 mAh |
| `4050122` | `4.0 mm` | `50 mm` | `122 mm` | 3000 mAh |
| `1160100` | `11.0 mm` | `60 mm` | `100 mm` | 10000 mAh |
| `7565121` | `7.5 mm` | `65 mm` | `121 mm` | 8000 mAh |

---

## 3. Search by Dimensions

Use the included Python CLI to find matching cells directly from your enclosure dimensions:

```bash
python3 scripts/find_battery.py --max-t 6.0 --max-w 35 --max-l 55 --swelling-pct 10
```
