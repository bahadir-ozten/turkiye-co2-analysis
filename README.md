# Türkiye CO₂ Emissions Analysis (1990–2024)

A small, reproducible data-analysis project examining the trajectory of **Türkiye's
carbon-dioxide emissions** using the public **Our World in Data (OWID)** CO₂ dataset
(~50,000 rows, all countries, 1750–2024).

Built as a hands-on environmental-data project: load → clean → analyze → visualize,
in Python with **pandas** and **matplotlib**.

![Türkiye CO₂ emissions trend](turkiye_co2_trend.png)

## Key findings

- Isolated **160 years** of Türkiye records (1865–2024) from the **50,411-row** global dataset.
- **Total CO₂ emissions rose +232%** — from **155 Mt (1990)** to **513 Mt (2024)**.
- **Per-capita CO₂ rose +113%** — from 2.76 t to 5.87 t per person.
- Türkiye produced **1.33%** of global CO₂ in 2024.
- 2024 emissions fuel mix: **Coal 41%, Oil 27%, Gas 24%, Cement 8%**.

(Findings regenerate automatically into [`FINDINGS.md`](FINDINGS.md) on every run.)

## How to run

```bash
pip install -r requirements.txt
python analyze_turkiye_co2.py
```

The script downloads the latest OWID data, computes the statistics above, writes
`FINDINGS.md` and `turkiye_co2_processed.csv`, and saves the chart `turkiye_co2_trend.png`.

## Files

| File | Description |
|------|-------------|
| `analyze_turkiye_co2.py` | The analysis script (download, clean, analyze, plot) |
| `turkiye_co2_trend.png` | Emissions trend chart (1960–2024) |
| `turkiye_co2_processed.csv` | Cleaned Türkiye time-series extract |
| `FINDINGS.md` | Auto-generated key findings |
| `requirements.txt` | Python dependencies |

## Data source

Our World in Data — CO₂ and Greenhouse Gas Emissions:
https://github.com/owid/co2-data (CC-BY 4.0).

## Author

**Mustafa Bahadır Özten** — Environmental Engineering, Hacettepe University.
Climate-tech · environmental data · sustainable design.
