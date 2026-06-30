# -*- coding: utf-8 -*-
"""
Türkiye CO2 Emissions Analysis (1990-present)
Real, reproducible analysis of Turkey's carbon emissions using the
Our World in Data (OWID) CO2 dataset.

Author: Mustafa Bahadir Ozten
Run:  python analyze_turkiye_co2.py
"""
import os
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OWID_URL = "https://raw.githubusercontent.com/owid/co2-data/master/owid-co2-data.csv"
HERE = os.path.dirname(os.path.abspath(__file__))
GREEN = "#1b5e20"
GREEN_SOFT = "#2e7d32"
BASE_YEAR = 1990


def load_turkiye():
    df = pd.read_csv(OWID_URL)
    tr = df[df["country"] == "Turkey"].copy()
    tr = tr[tr["co2"].notna()].sort_values("year")
    return df, tr


def pct(a, b):
    return (b - a) / a * 100.0 if a else float("nan")


def main():
    df, tr = load_turkiye()
    rows = len(df)

    base = tr[tr["year"] == BASE_YEAR].iloc[0]
    latest = tr.iloc[-1]
    ly = int(latest["year"])

    co2_change = pct(base["co2"], latest["co2"])
    pc_base = base.get("co2_per_capita")
    pc_latest = latest.get("co2_per_capita")
    pc_change = pct(pc_base, pc_latest) if pd.notna(pc_base) and pd.notna(pc_latest) else float("nan")

    share = latest.get("share_global_co2")

    # fuel mix in latest year
    fuels = {}
    for col, name in [("coal_co2", "Coal"), ("oil_co2", "Oil"), ("gas_co2", "Gas"), ("cement_co2", "Cement")]:
        v = latest.get(col)
        if pd.notna(v):
            fuels[name] = v
    fuel_total = sum(fuels.values()) if fuels else 0
    fuel_share = {k: (v / fuel_total * 100.0) for k, v in fuels.items()} if fuel_total else {}

    # ---- console output ----
    print("=" * 60)
    print(f"TÜRKİYE CO2 EMISSIONS ANALYSIS  ({BASE_YEAR}–{ly})")
    print("=" * 60)
    print(f"OWID dataset rows analyzed (all countries): {rows:,}")
    print(f"Turkey records with CO2 data: {len(tr)}  ({int(tr['year'].min())}–{ly})")
    print("-" * 60)
    print(f"Total CO2:  {base['co2']:.1f} Mt ({BASE_YEAR})  ->  {latest['co2']:.1f} Mt ({ly})   = {co2_change:+.0f}%")
    if pd.notna(pc_change):
        print(f"Per-capita: {pc_base:.2f} t ({BASE_YEAR})  ->  {pc_latest:.2f} t ({ly})   = {pc_change:+.0f}%")
    if pd.notna(share):
        print(f"Share of global CO2 ({ly}): {share:.2f}%")
    if fuel_share:
        mix = ", ".join(f"{k} {v:.0f}%" for k, v in fuel_share.items())
        print(f"Fuel mix ({ly}): {mix}")
    print("=" * 60)

    # ---- chart ----
    fig, ax = plt.subplots(figsize=(10, 5.6), dpi=130)
    plot = tr[tr["year"] >= 1960]
    ax.plot(plot["year"], plot["co2"], color=GREEN, linewidth=2.6)
    ax.fill_between(plot["year"], plot["co2"], color=GREEN_SOFT, alpha=0.12)
    ax.scatter([BASE_YEAR, ly], [base["co2"], latest["co2"]], color=GREEN, zorder=5)
    ax.annotate(f"{base['co2']:.0f} Mt", (BASE_YEAR, base["co2"]),
                textcoords="offset points", xytext=(6, -14), color=GREEN, fontweight="bold")
    ax.annotate(f"{latest['co2']:.0f} Mt ({ly})", (ly, latest["co2"]),
                textcoords="offset points", xytext=(-86, 4), color=GREEN, fontweight="bold")
    ax.set_title("Türkiye — Annual CO₂ Emissions (1960–%d)" % ly, fontsize=14, fontweight="bold", color="#15201a")
    ax.set_ylabel("CO₂ (million tonnes)")
    ax.set_xlabel("Year")
    ax.grid(True, alpha=0.25)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.tight_layout()
    chart = os.path.join(HERE, "turkiye_co2_trend.png")
    fig.savefig(chart)
    print(f"Saved chart: {chart}")

    # ---- processed data + findings ----
    keep = [c for c in ["year", "co2", "co2_per_capita", "co2_per_gdp",
                        "coal_co2", "oil_co2", "gas_co2", "share_global_co2"] if c in tr.columns]
    tr[keep].to_csv(os.path.join(HERE, "turkiye_co2_processed.csv"), index=False)

    with open(os.path.join(HERE, "FINDINGS.md"), "w", encoding="utf-8") as f:
        f.write(f"# Key Findings — Türkiye CO₂ Emissions ({BASE_YEAR}–{ly})\n\n")
        f.write(f"- Analyzed the full OWID CO₂ dataset (**{rows:,} rows**, all countries) and isolated "
                f"**{len(tr)} years** of Turkey records ({int(tr['year'].min())}–{ly}).\n")
        f.write(f"- **Total CO₂ emissions rose {co2_change:+.0f}%** — from {base['co2']:.0f} Mt in {BASE_YEAR} "
                f"to {latest['co2']:.0f} Mt in {ly}.\n")
        if pd.notna(pc_change):
            f.write(f"- **Per-capita CO₂ {pc_change:+.0f}%** — {pc_base:.2f} t to {pc_latest:.2f} t per person.\n")
        if pd.notna(share):
            f.write(f"- Turkey produced **{share:.2f}%** of global CO₂ in {ly}.\n")
        if fuel_share:
            mix = ", ".join(f"{k} {v:.0f}%" for k, v in fuel_share.items())
            f.write(f"- {ly} fuel mix of emissions: {mix}.\n")
    print("Saved: FINDINGS.md, turkiye_co2_processed.csv")


if __name__ == "__main__":
    main()
