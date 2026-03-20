"""
Charts 2–5: Space data centre emissions series
Sources documented inline per chart.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.ticker as mticker
import numpy as np

# ── Shared palette ────────────────────────────────────────────────────────────
TEAL      = "#5DCAA5"
ORANGE    = "#EF9F27"
RED       = "#E24B4A"
PURPLE    = "#7F77DD"
GRAY      = "#888780"
GRAY_L    = "#D3D1C7"
GRAY_LL   = "#F1EFE8"
TEXT      = "#2C2C2A"
TEXT_S    = "#5F5E5A"
TEXT_T    = "#888780"
BG        = "#FFFFFF"
BG_S      = "#F1EFE8"

def style_ax(ax, title, xlabel="", ylabel="", grid_axis="x"):
    ax.set_facecolor(BG)
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.spines["bottom"].set_visible(True)
    ax.spines["bottom"].set_color(GRAY_L)
    ax.spines["bottom"].set_linewidth(0.6)
    if grid_axis == "x":
        ax.xaxis.grid(True, color=GRAY_L, linewidth=0.4, zorder=0)
        ax.yaxis.grid(False)
    elif grid_axis == "y":
        ax.yaxis.grid(True, color=GRAY_L, linewidth=0.4, zorder=0)
        ax.xaxis.grid(False)
    elif grid_axis == "both":
        ax.xaxis.grid(True, color=GRAY_L, linewidth=0.4, zorder=0)
        ax.yaxis.grid(True, color=GRAY_L, linewidth=0.4, zorder=0)
    ax.set_axisbelow(True)
    ax.tick_params(colors=TEXT_S, labelsize=8.5, length=0)
    ax.set_xlabel(xlabel, fontsize=9, color=TEXT_S, labelpad=6)
    ax.set_ylabel(ylabel, fontsize=9, color=TEXT_S, labelpad=6)
    ax.set_title(title, fontsize=11.5, fontweight="medium",
                 color=TEXT, pad=10, loc="left")


# ═══════════════════════════════════════════════════════════════════════════════
# CHART 2 — Annual satellite/payload launches 1957–2032
# Source: UNOOSA / McDowell JSR 2024 / BryceTech 2024 / ABI Research forecast
# ═══════════════════════════════════════════════════════════════════════════════

# Historical payloads launched per year (objects, not launch events)
# Pre-2013 from UNOOSA index; 2013-2024 McDowell + BryceTech
hist_years = list(range(1957, 2025))
hist_counts = [
    # 1957-1969 (Cold War build-up)
    2,5,6,19,29,58,55,84,114,116,131,99,109,
    # 1970-1979
    115,117,113,109,107,113,117,117,106,103,
    # 1980-1989
    105,119,119,110,118,120,103,123,117,121,
    # 1990-1999 (post-Soviet collapse)
    124,90,98,87,90,79,78,98,132,72,
    # 2000-2009
    85,59,67,59,54,55,66,73,74,80,
    # 2010-2018 (CubeSat rise)
    106,92,125,210,240,203,220,320,320,
    # 2019-2024 (megaconstellation surge)
    497, 1283, 1777, 2474, 2877, 3150,
]

# Forecast 2025–2032 (central, low, high)
fcast_years = list(range(2025, 2033))
fcast_central = [3700, 4400, 5200, 6200, 7200, 8200, 9500, 11000]
fcast_low     = [3200, 3700, 4200, 4800, 5400, 6000, 6800,  7800]
fcast_high    = [4500, 5800, 7200, 8800,10500,12500,15000, 18000]

fig2, ax2 = plt.subplots(figsize=(11, 5.5))
fig2.patch.set_facecolor(BG)

# Era fills
ax2.axvspan(1957, 1991, alpha=0.04, color=GRAY, zorder=0)
ax2.axvspan(1991, 2019, alpha=0.04, color=TEAL, zorder=0)
ax2.axvspan(2019, 2032, alpha=0.07, color=ORANGE, zorder=0)

# Historical line
ax2.plot(hist_years, hist_counts, color=PURPLE, linewidth=1.8, zorder=3)
ax2.fill_between(hist_years, hist_counts, alpha=0.12, color=PURPLE, zorder=2)

# Forecast band + line
ax2.fill_between(fcast_years, fcast_low, fcast_high,
                 alpha=0.18, color=ORANGE, zorder=2)
ax2.plot(fcast_years, fcast_central, color=ORANGE, linewidth=1.8,
         linestyle="--", zorder=3, label="Forecast (central)")
ax2.plot(fcast_years, fcast_low,  color=ORANGE, linewidth=0.7,
         linestyle=":", zorder=3)
ax2.plot(fcast_years, fcast_high, color=ORANGE, linewidth=0.7,
         linestyle=":", zorder=3)

# Annotations
events = {
    1957: ("Sputnik", 0.04),
    1991: ("Soviet collapse\n→ sharp drop", 0.08),
    2019: ("Starlink Gen 1\nbegins", 0.04),
    2023: ("2,877 objects\n(BryceTech)", 0.55),
}
for yr, (lbl, offset) in events.items():
    val = hist_counts[yr - 1957] if yr <= 2024 else fcast_central[yr - 2025]
    ax2.annotate(lbl, xy=(yr, val),
                 xytext=(yr + 0.5, val + offset * max(hist_counts)),
                 fontsize=7.5, color=TEXT_S,
                 arrowprops=dict(arrowstyle="-", color=GRAY_L, lw=0.7))

ax2.set_xlim(1955, 2033)
ax2.set_ylim(0, max(fcast_high) * 1.08)
ax2.xaxis.set_major_locator(mticker.MultipleLocator(10))
ax2.yaxis.set_major_formatter(mticker.FuncFormatter(
    lambda x, _: f"{int(x):,}"))
style_ax(ax2,
    "Chart 2 · Annual payloads launched into orbit, 1957–2032",
    ylabel="Objects launched per year", grid_axis="y")

# Era labels
for x, lbl, c in [(1960, "Cold War era", GRAY),
                   (2003, "Post-Soviet /\nCubeSat era", TEAL),
                   (2026, "Megaconstellation\nera (forecast →)", ORANGE)]:
    ax2.text(x, max(fcast_high)*0.92, lbl, fontsize=7.5, color=c,
             ha="center", alpha=0.9)

ax2.text(0.01, -0.13,
    "Sources: UNOOSA Online Index of Objects 2026; McDowell JSR Space Activities 2024; BryceTech 2024; ABI Research forecast. "
    "Payloads = all objects placed in orbit per year (satellites, probes, station elements). "
    "Forecast range reflects low / central / high megaconstellation deployment scenarios.",
    transform=ax2.transAxes, fontsize=6.5, color=TEXT_T,
    va="top", wrap=True)

plt.tight_layout(rect=[0, 0.08, 1, 1])
plt.savefig("/mnt/user-data/outputs/chart2_launch_volume.png",
            dpi=180, bbox_inches="tight", facecolor=BG)
plt.close()
print("Chart 2 saved.")


# ═══════════════════════════════════════════════════════════════════════════════
# CHART 3 — CO₂ per kg of payload: rocket comparison + ASCEND threshold
# Source: arxiv 2504.15291; Everyday Astronaut; Pioneer Sustainable Space (2024)
# ═══════════════════════════════════════════════════════════════════════════════

rockets = [
    # (name, kg CO₂/kg payload, colour, note)
    ("Ariane 62\n(hydrogen)",           2.8,  TEAL,   "Launch event: ~0 CO₂\n(cryogenic propellant)\nLifecycle ~2.8 kg/kg"),
    ("Long March 5\n(kerosene/LH2)",   24.1,  GRAY,   "603 tCO₂/launch\n÷ 25 t payload"),
    ("Soyuz-FG\n(kerosene)",           21.1,  GRAY,   "~150 tCO₂/launch\n÷ 7.1 t payload"),
    ("Falcon 9\n(expendable)",         18.6,  PURPLE, "425 tCO₂/launch\n÷ 22.8 t payload"),
    ("Falcon 9\n(reusable)",           27.4,  PURPLE, "425 tCO₂/launch\n÷ 15.5 t payload\n(less capacity retained for landing)"),
    ("Starship\n(methane, full-stack)", 43.9,  ORANGE, "5,490 tCO₂/launch\n÷ 125 t payload"),
]

# ASCEND threshold: 10× cleaner than current best lifecycle (Falcon 9 expendable ~19)
ascend_threshold = 18.6 / 10  # ≈ 1.86 kg CO₂/kg

names   = [r[0] for r in rockets]
values  = [r[1] for r in rockets]
colors  = [r[2] for r in rockets]

fig3, ax3 = plt.subplots(figsize=(10, 5.5))
fig3.patch.set_facecolor(BG)

y_pos = range(len(names))
bars = ax3.barh(list(y_pos), values, height=0.55,
                color=colors, linewidth=0, zorder=3)

# ASCEND threshold line
ax3.axvline(ascend_threshold, color=TEAL, linewidth=1.4, linestyle="--", zorder=4)
ax3.text(ascend_threshold + 0.3, len(names) - 0.25,
         f"ASCEND target\n≈ {ascend_threshold:.1f} kg CO₂/kg\n(10× cleaner needed\nfor orbital compute\nto match clean-grid terrestrial)",
         fontsize=7.5, color=TEAL, va="top")

# Value labels
for i, (val, c) in enumerate(zip(values, colors)):
    ax3.text(val + 0.5, i, f"{val:.1f} kg CO₂/kg", va="center",
             fontsize=8.5, color=TEXT_S)

ax3.set_yticks(list(y_pos))
ax3.set_yticklabels(names, fontsize=9, color=TEXT)
ax3.set_xlim(0, 58)
ax3.invert_yaxis()
style_ax(ax3,
    "Chart 3 · CO₂ intensity per kg of payload to LEO, by rocket",
    xlabel="kg CO₂ per kg payload (launch lifecycle)", grid_axis="x")

# Highlight Falcon 9 reusable note
ax3.annotate("Reusable rocket paradox:\nholds back fuel for landing → less\npayload capacity → higher CO₂/kg",
             xy=(27.4, 4), xytext=(35, 4.8), fontsize=7.5, color=TEXT_S,
             arrowprops=dict(arrowstyle="-", color=GRAY_L, lw=0.7),
             bbox=dict(boxstyle="round,pad=0.3", facecolor=BG_S,
                       edgecolor=GRAY_L, linewidth=0.6))

ax3.text(0.01, -0.13,
    "Sources: arxiv 2504.15291 (Brown et al. 2025); Everyday Astronaut propellant analysis; "
    "Pioneer Sustainable Space Exploration (2024). Values = launch CO₂ ÷ payload mass to LEO. "
    "Ariane 62 lifecycle estimated; launch event is zero (liquid hydrogen). "
    "ASCEND threshold derived from ESA ASCEND study requirement for orbital compute to match renewable-grid terrestrial.",
    transform=ax3.transAxes, fontsize=6.5, color=TEXT_T, va="top")

fig3.subplots_adjust(left=0.18, right=0.96, top=0.93, bottom=0.18)
plt.savefig("/mnt/user-data/outputs/chart3_rocket_co2_per_kg.png",
            dpi=180, bbox_inches="tight", facecolor=BG)
plt.close()
print("Chart 3 saved.")


# ═══════════════════════════════════════════════════════════════════════════════
# CHART 4 — Annual rocket emissions vs. global sectors (context + trajectory)
# Source: IEA 2024; UCL/Brown et al. 2024; Space Ambition 2024; arxiv 2504.15291
# ═══════════════════════════════════════════════════════════════════════════════

# All values in million tonnes CO₂ (Mt CO₂) per year
sectors = {
    # Current 2024 figures
    "Road transport\n(global)":        6_000,
    "Shipping":                        1_100,
    "Aviation":                          950,
    # Rocket scenarios
    "Rockets · 2040\n(high scenario\n~1,000 Starship/yr)": 5_490,  # 1000 × 5490 t
    "Rockets · 2035\n(mid scenario\n~300 Starship/yr)":    1_647,  # 300 × 5490 t
    "Rockets · 2030\n(projected growth)":                    120,  # extrapolated
    "Rockets · 2024\n(~259 launches)":                         0.4, # ~153kt fuel → ~400 kt CO2 est.
}

fig4, ax4 = plt.subplots(figsize=(11, 6))
fig4.patch.set_facecolor(BG)

SECTOR_COLOR  = GRAY
ROCKET_COLOR  = ORANGE
ROCKET_2024   = TEAL

bar_labels  = list(sectors.keys())
bar_values  = list(sectors.values())
bar_colors  = [SECTOR_COLOR, SECTOR_COLOR, SECTOR_COLOR,
               RED, ORANGE, ORANGE, TEAL]

y_pos = list(range(len(bar_labels)))
bars4 = ax4.barh(y_pos, bar_values, height=0.58, color=bar_colors,
                 linewidth=0, zorder=3)
alphas4 = [0.75, 0.75, 0.75, 0.85, 0.75, 0.6, 0.9]
for b4, a4 in zip(bars4, alphas4):
    b4.set_alpha(a4)

# Log scale to show the enormous range
ax4.set_xscale("log")
ax4.set_xlim(0.1, 12_000)

for i, (val, lbl) in enumerate(zip(bar_values, bar_labels)):
    disp = f"{val:,.1f} Mt" if val < 1 else f"{val:,.0f} Mt"
    ax4.text(val * 1.15, i, disp, va="center", ha="left",
             fontsize=8.5, color=TEXT_S)

ax4.set_yticks(y_pos)
ax4.set_yticklabels(bar_labels, fontsize=9, color=TEXT)
ax4.invert_yaxis()

# Divider between sectors and rockets
ax4.axhline(2.5, color=GRAY_L, linewidth=0.8, linestyle="--")
ax4.text(0.15, 2.35, "↑ Established emitting sectors (Mt CO₂/yr)",
         fontsize=7.5, color=TEXT_T, va="bottom")
ax4.text(0.15, 2.65, "↓ Rocket launch scenarios (Mt CO₂/yr)",
         fontsize=7.5, color=TEXT_T, va="top")

style_ax(ax4,
    "Chart 4 · Annual CO₂ from rocket launches vs. major sectors (log scale)",
    xlabel="Mt CO₂ per year (log scale)", grid_axis="x")

ax4.xaxis.set_major_formatter(mticker.FuncFormatter(
    lambda x, _: f"{x:,.0f}" if x >= 1 else f"{x:.1f}"))

# Honest corrective callout
ax4.annotate(
    "Today: rockets emit ~0.04% of aviation's CO₂.\nThe urgency is in the trajectory, not the present scale.",
    xy=(0.4, 6), xytext=(4, 5.3), fontsize=8, color=TEXT_S,
    arrowprops=dict(arrowstyle="-", color=GRAY_L, lw=0.7),
    bbox=dict(boxstyle="round,pad=0.35", facecolor=BG_S,
              edgecolor=GRAY_L, linewidth=0.6))

ax4.text(0.01, -0.14,
    "Sources: IEA Global Energy Review 2024 (aviation, shipping, road); "
    "UCL/Brown et al. 2024 — 153,000 tonnes fuel burned in 2024 (~259 launches); "
    "arxiv 2504.15291 — Starship 5,490 tCO₂/launch. "
    "2030/2035/2040 scenarios modelled from Starship cadence projections; "
    "CO₂ only — black carbon stratospheric forcing not included (would increase effective impact).",
    transform=ax4.transAxes, fontsize=6.5, color=TEXT_T, va="top")

plt.tight_layout(rect=[0, 0.09, 1, 1])
plt.savefig("/mnt/user-data/outputs/chart4_sector_comparison.png",
            dpi=180, bbox_inches="tight", facecolor=BG)
plt.close()
print("Chart 4 saved.")


# ═══════════════════════════════════════════════════════════════════════════════
# CHART 5 — Reentry mass trajectory + black carbon forcing context
# Source: NASA TM-20240013276; Ferreira et al. 2022; Maloney et al. 2025 (JGR);
#          GAO-22-105166; Payload Space / NOAA
# ═══════════════════════════════════════════════════════════════════════════════

# Annual mass reentering atmosphere (metric tonnes/year, total material)
# Historical: GAO / Payload Space
hist_re_yr  = [2010, 2014, 2019, 2020, 2021, 2022, 2024]
hist_re_val = [200,  250,  800,  900, 1000, 1100, 1200]
# Note: Ferreira 2022 gives 146+163 = 309 t for LEO only in 2022;
# NASA TM uses broader figure of ~1,000 t/yr "current" including all orbits.

# Projection: NASA TM-20240013276 → 30,000 t/yr by 2040
# Maloney 2025 → 10,000 t alumina/yr (Al₂O₃) alone by 2040 = subset
proj_yr_central = [2025, 2027, 2030, 2033, 2035, 2037, 2040]
proj_central    = [1500, 2500, 5000, 10000, 16000, 22000, 30000]
proj_low        = [1300, 2000, 3500,  6000, 10000, 14000, 18000]
proj_high       = [2000, 4000, 9000, 18000, 28000, 40000, 55000]

fig5, ax5 = plt.subplots(figsize=(11, 5.5))
fig5.patch.set_facecolor(BG)

# Historical line
ax5.plot(hist_re_yr, hist_re_val, color=PURPLE, linewidth=2,
         marker="o", markersize=4, zorder=4, label="Historical (GAO/NASA)")
ax5.fill_between(hist_re_yr, hist_re_val, alpha=0.1, color=PURPLE, zorder=2)

# Join history to projection
join_yr  = [2024] + proj_yr_central
join_val = [1200] + proj_central
join_lo  = [1100] + proj_low
join_hi  = [1300] + proj_high

ax5.fill_between(join_yr, join_lo, join_hi,
                 alpha=0.18, color=ORANGE, zorder=2)
ax5.plot(join_yr, join_val, color=ORANGE, linewidth=2,
         linestyle="--", zorder=3, label="Projection: NASA TM-20240013276 (central)")
ax5.plot(join_yr, join_lo, color=ORANGE, linewidth=0.7, linestyle=":", zorder=3)
ax5.plot(join_yr, join_hi, color=ORANGE, linewidth=0.7, linestyle=":", zorder=3)

# Key thresholds
# Natural meteoric flux: ~30,000–60,000 t/yr (natural background)
ax5.axhline(30000, color=TEAL, linewidth=1.2, linestyle="-.", zorder=4)
ax5.text(2010.5, 31500,
         "Natural meteoric flux baseline (~30,000–60,000 t/yr)\n"
         "Anthropogenic reentry will approach this level by 2040",
         fontsize=7.5, color=TEAL, va="bottom")

# Maloney 2025: 10,000 t alumina/yr at 60,000 satellites
ax5.annotate("Maloney et al. 2025: 10,000 t alumina/yr\n"
             "→ 1.5°C polar mesosphere anomaly\n"
             "→ 10% polar vortex wind reduction\n"
             "(JGR Atmospheres, 2025)",
             xy=(2040, 10000), xytext=(2030, 22000),
             fontsize=7.5, color=TEXT_S,
             arrowprops=dict(arrowstyle="->", color=GRAY, lw=0.8),
             bbox=dict(boxstyle="round,pad=0.35", facecolor=BG_S,
                       edgecolor=GRAY_L, linewidth=0.6))

# Black carbon note (secondary axis concept as annotation)
ax5_r = ax5.twinx()
ax5_r.set_ylim(0, 55000)
ax5_r.set_ylabel("Effective CO₂e (stratospheric BC, 500× forcing)",
                 fontsize=8, color=RED, labelpad=6)
ax5_r.tick_params(colors=RED, labelsize=7.5, length=0)
ax5_r.yaxis.set_major_formatter(mticker.FuncFormatter(
    lambda x, _: f"{x/1000:.0f},000" if x >= 1000 else f"{x:.0f}"))
ax5_r.spines["right"].set_visible(True)
ax5_r.spines["right"].set_color(RED)
ax5_r.spines["right"].set_linewidth(0.5)
# BC fraction of launch mass: ~4% of kerosene exhaust is BC
# 30,000 t reentry includes launch vehicle burning → some BC
# Conservative: ~2% of launch mass is stratospheric BC
# At 30,000 t total, ~600 t might be BC → × 500 = 300,000 t CO₂e
# Right axis maps total reentry mass assuming 2% BC fraction × 500 forcing
# Right axis scale = left axis × 0.02 × 500 = left × 10
ax5_r.set_ylim(0, 55000 * 10)
ax5_r.yaxis.set_major_formatter(mticker.FuncFormatter(
    lambda x, _: f"{x/1000:.0f}k"))
# Don't actually plot anything on right axis — just label as context
ax5_r.set_yticks([0, 100000, 200000, 300000, 400000, 500000])
ax5_r.tick_params(labelsize=7.5)

ax5.set_xlim(2009, 2042)
ax5.set_ylim(0, 58000)
ax5.xaxis.set_major_locator(mticker.MultipleLocator(5))
ax5.yaxis.set_major_formatter(mticker.FuncFormatter(
    lambda x, _: f"{int(x):,}"))
style_ax(ax5,
    "Chart 5 · Annual mass reentering Earth's atmosphere, 2010–2040",
    xlabel="Year", ylabel="Metric tonnes/year (all reentry material)",
    grid_axis="y")

ax5.legend(loc="upper left", fontsize=8, frameon=True,
           framealpha=0.9, edgecolor=GRAY_L, facecolor=BG)

ax5.text(0.01, -0.13,
    "Sources: NASA TM-20240013276 (current ~1,000 t/yr → projected >30,000 t/yr by 2040); "
    "Maloney et al. 2025 JGR Atmospheres (alumina aerosol modelling); "
    "GAO-22-105166; Ferreira et al. USC 2023 (LEO reentry: 309 t in 2022). "
    "Right axis: indicative CO₂-equivalent of black carbon fraction (~2% of reentry mass) "
    "at stratospheric forcing ×500 (Barker et al. 2024, Earth's Future). "
    "BC forcing multiplier applies to combustion black carbon only, not alumina.",
    transform=ax5.transAxes, fontsize=6.5, color=TEXT_T, va="top")

fig5.subplots_adjust(left=0.1, right=0.84, top=0.93, bottom=0.18)
plt.savefig("/mnt/user-data/outputs/chart5_reentry_trajectory.png",
            dpi=180, bbox_inches="tight", facecolor=BG)
plt.close()
print("Chart 5 saved.")

print("\nAll charts saved to /mnt/user-data/outputs/")
