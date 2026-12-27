import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[3]
path = PROJECT_ROOT / "data" / "processed" / "question_wise_csv" / "rq2.csv"

df = pd.read_csv(path)

print("Dataset shape:", df.shape)
print("Columns:", df.columns.tolist())
print("Data types:\n", df.dtypes)

print(df["size_emp"].unique())

print(df["geo"].nunique())

print(df["OBS_VALUE"].isna().sum())

print(df.duplicated(
    subset=["geo", "size_emp"]
).sum())

print(df.groupby("size_emp").size())

eu_mask = df["geo"].str.contains(
    "European Union", case=False, na=False
)

eu_avg = df[eu_mask].copy()
countries = df[~eu_mask].copy()

print("Country observations:", countries.shape)
print("EU aggregate observations:", eu_avg.shape)

print(eu_avg[["size_emp", "OBS_VALUE"]])

size_mapping = {
    "From 10 to 49 persons employed": "Small",
    "From 50 to 249 persons employed": "Medium",
    "250 persons employed or more": "Large"
}

countries["size_emp"] = countries["size_emp"].map(size_mapping)
eu_avg["size_emp"] = eu_avg["size_emp"].map(size_mapping)

plot_df = countries.pivot(
    index="geo",
    columns="size_emp",
    values="OBS_VALUE"
)

plot_df = plot_df[["Small", "Medium", "Large"]]

plot_df = plot_df.sort_values(
    by="Large",
    ascending=False
)

print(plot_df.shape)
print(plot_df.isna().sum())

from matplotlib.lines import Line2D
from matplotlib.ticker import PercentFormatter, MultipleLocator

# Prepare EU-27 reference row
eu_values = eu_avg.set_index("size_emp")["OBS_VALUE"]
eu_values = eu_values[["Small", "Medium", "Large"]]

# Validate data
assert plot_df.shape == (27, 3)
assert not plot_df.isna().any().any()
assert len(eu_values) == 3
assert not eu_values.isna().any()

# Colours and markers
colors = {
    "Small": "#FDB863",
    "Medium": "#E87518",
    "Large": "#A63603"
}

markers = {
    "Small": "o",
    "Medium": "s",
    "Large": "^"
}

# Create figure
fig, ax = plt.subplots(figsize=(11, 14))

y = np.arange(len(plot_df))

# Horizontal row guides
for pos in y:
    ax.axhline(pos, color="#EEEEEE", linewidth=0.7, zorder=0)

# Connecting lines: minimum to maximum
ax.hlines(
    y=y,
    xmin=plot_df.min(axis=1),
    xmax=plot_df.max(axis=1),
    color="#999999",
    linewidth=1.5,
    zorder=1
)

# Plot country markers
for size in ["Small", "Medium", "Large"]:
    ax.scatter(
        plot_df[size],
        y,
        color=colors[size],
        marker=markers[size],
        s=85,
        edgecolors="#663300",
        linewidths=0.5,
        zorder=3
    )

# EU-27 reference row
eu_y = len(plot_df) + 0.5

ax.axhspan(
    eu_y - 0.55,
    eu_y + 0.55,
    color="#FFF0DC",
    zorder=0
)

ax.axhline(
    eu_y - 0.75,
    color="#888888",
    linestyle="--",
    linewidth=1
)

ax.hlines(
    eu_y,
    eu_values.min(),
    eu_values.max(),
    color="#777777",
    linewidth=2,
    zorder=1
)

for size in ["Small", "Medium", "Large"]:
    ax.scatter(
        eu_values[size],
        eu_y,
        color=colors[size],
        marker=markers[size],
        s=110,
        edgecolors="#663300",
        linewidths=0.7,
        zorder=3
    )

# Country labels
ax.set_yticks(list(y) + [eu_y])
ax.set_yticklabels(list(plot_df.index) + ["EU-27"])

ax.get_yticklabels()[-1].set_fontweight("bold")

ax.set_ylim(eu_y + 0.8, -0.8)

# Percentage axis
max_value = max(plot_df.max().max(), eu_values.max())
upper_limit = min(100, np.ceil((max_value + 2) / 10) * 10)

ax.set_xlim(0, upper_limit)

ax.xaxis.set_major_locator(MultipleLocator(10))
ax.xaxis.set_major_formatter(PercentFormatter(100, decimals=0))

ax.set_xlabel(
    "Reported AI adoption rate (% of enterprises)",
    fontsize=12,
    labelpad=12
)

# Vertical grid
ax.grid(
    axis="x",
    color="#DDDDDD",
    linewidth=0.8,
    linestyle="--"
)

ax.set_axisbelow(True)

# Remove unnecessary borders
for spine in ax.spines.values():
    spine.set_visible(False)

ax.tick_params(axis="both", length=0, labelsize=10, pad=8)

# Title
fig.text(
    0.05, 0.965,
    "Reported Enterprise AI Adoption by Company Size",
    fontsize=21,
    fontweight="bold"
)

fig.text(
    0.05, 0.940,
    "Across EU Member States (2025)",
    fontsize=19,
    fontweight="bold"
)

fig.text(
    0.05, 0.910,
    "Percentage of enterprises using at least one AI technology, "
    "by enterprise size class.",
    fontsize=11,
    color="#555555"
)

# Legend
legend_elements = [
    Line2D(
        [0], [0],
        marker=markers[size],
        color="none",
        markerfacecolor=colors[size],
        markeredgecolor="#663300",
        markeredgewidth=0.5,
        markersize=10,
        label=label
    )
    for size, label in [
        ("Small", "Small (10–49)"),
        ("Medium", "Medium (50–249)"),
        ("Large", "Large (250+)")
    ]
]

fig.legend(
    handles=legend_elements,
    loc="upper left",
    bbox_to_anchor=(0.04, 0.895),
    ncol=3,
    frameon=False,
    fontsize=11,
    title="Enterprise size (persons employed)",
    title_fontsize=11
)

# Footer
fig.text(
    0.05, 0.065,
    "Countries are ordered by large-enterprise AI adoption, "
    "from highest to lowest.",
    fontsize=10,
    color="#555555"
)

fig.text(
    0.05, 0.045,
    "Horizontal lines represent the range across the three size classes. "
    "The EU-27 row shows published aggregates.",
    fontsize=9,
    color="#555555"
)

fig.text(
    0.05, 0.025,
    "Source: Eurostat (isoc_eb_ai), 2025 | "
    "Chart: Syed Abdullah Hasan | Python – Matplotlib",
    fontsize=9,
    color="#777777"
)

# Layout
fig.subplots_adjust(
    left=0.20,
    right=0.96,
    top=0.835,
    bottom=0.14
)

# Save outputs
output_dir = PROJECT_ROOT / "outputs" / "exercise-07"
output_dir.mkdir(parents=True, exist_ok=True)

fig.savefig(
    output_dir / "RQ2_matplotlib_v1.png",
    dpi=300,
    bbox_inches="tight"
)

fig.savefig(
    output_dir / "RQ2_matplotlib_v1.pdf",
    bbox_inches="tight"
)

plt.show()