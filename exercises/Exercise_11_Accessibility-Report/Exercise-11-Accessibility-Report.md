# Exercise 11 · Accessibility report
Syed Abdullah Hasan · The European AI Divide · Eurostat (isoc_eb_ai)

I checked four charts using WebAIM and colour-vision simulations. I used 4.5:1 for normal text and 3:1 for essential graphics as course references. Each section explains any remaining limitations.

## 1 · Reported Enterprise AI Adoption Across EU Member States (2025)

[Original map](../../charts/RQ1/fig1_v4_before.png) · [Revised map](../../charts/RQ1/fig1_v4_after.png)

![Choropleth map showing reported AI adoption among enterprises with 10 or more persons employed across the 27 EU member states in 2025. Denmark reported the highest adoption rate at 42.03%, while Romania reported the lowest at 5.21%. The EU-27 benchmark was 19.95%.](../../charts/RQ1/fig1_v4_after.png)

### Contrast

I measured the following pairs manually with WebAIM Contrast Checker. I used Datawrapper settings for the fills and sampled the text, halos, arrows and borders from the export. Ratios are shown against 1. I used 4.5 for text and 3 for essential graphics as course references.

| Element | Foreground | Background | Ratio | Result |
|---|---|---|---:|---|
| T1 Title and subtitle | #181818 | #FFFFFF | 17.75:1 | Meets reference |
| T2 Dark labels on halo | #1B1B1B | #FFFFFF | 17.22:1 | Meets reference |
| T3 Light labels on halo | #FFFFFF | #050505 | 20.36:1 | Meets reference |
| T4 Callout text | #333333 | #FFFFFF | 12.63:1 | Meets reference |
| T5 Sampling note | #656565 | #FFFFFF | 5.82:1 | Meets reference |
| T6 Arrows on white | #333333 | #FFFFFF | 12.63:1 | Meets reference |
| T7 Arrow over Romania | #333333 | #BCE59C | 8.92:1 | Meets reference |
| T8 Source and byline | #767676 | #FFFFFF | 4.60:1 | Meets reference |

#### Map fills against white borders and background (#FFFFFF)

| ID | Original | Revised | Before | After | Against 3:1 |
|---|---|---|---:|---:|---|
| M1 · C1 | #E3F7D0 | #BCE59C | 1.13:1 | 1.41:1 | Below |
| M2 · C2 | #B6E3BB | #9BC7A0 | 1.42:1 | 1.89:1 | Below |
| M3 · C3 | #75C8C5 | #75C8C5 | 1.94:1 | 1.94:1 | Below |
| M4 · C4 | #4BA8C9 | #4BA8C9 | 2.71:1 | 2.71:1 | Below |
| M5 · C5 | #2989BD | #2989BD | 3.88:1 | 3.88:1 | Meets |
| M6 · C6 | #0A6AAD | #0A6AAD | 5.70:1 | 5.70:1 | Meets |
| M7 · C7 | #254B8C | #254B8C | 8.52:1 | 8.52:1 | Meets |
| M8 · C8 | #F6F6F6 | #F6F6F6 | 1.08:1 | 1.08:1 | Below |

C1–C7 follow the legend from lowest to highest. C8 is the non-EU context. Unchanged pairs retain the original measurement.

#### Palette comparisons

These diagnostic comparisons all fall below 3:1. White borders separate neighbouring countries.

| ID | Pair | Before | After |
|---|---|---:|---:|
| P1 | C1 / C2 | 1.25:1 | 1.34:1 |
| P2 | C2 / C3 | 1.35:1 | 1.02:1 |
| P3 | C3 / C4 | 1.39:1 | 1.39:1 |
| P4 | C4 / C5 | 1.43:1 | 1.43:1 |
| P5 | C5 / C6 | 1.47:1 | 1.47:1 |
| P6 | C6 / C7 | 1.49:1 | 1.49:1 |
| P7 | C1 / C8 | 1.05:1 | 1.30:1 |

### Colour-blind safety

I used Datawrapper’s built-in simulations. The palette avoids red–green opposition. Arrows and percentages identify Denmark and Romania independently of colour. Other countries still rely on shading for their interval.

| Simulation | Original | Revised |
|---|---|---|
| Protanopia | The first two bands looked very similar. | Low-adoption countries stood out against white and grey. |
| Deuteranopia | Pale bands blended into non-EU grey. | I could distinguish the lowest band from non-EU territory. |
| Tritanopia | The darkest three bands were difficult to separate. | On reinspection I could distinguish all three. Their colours were unchanged. |
| Grayscale | The lowest band and non-EU grey looked almost identical. | Their separation improved, but the second and third bands looked nearly identical. |

### Alternative text

Choropleth map showing reported AI adoption among enterprises with 10 or more persons employed across the 27 EU member states in 2025. Denmark reported the highest adoption rate at 42.03%, while Romania reported the lowest at 5.21%. The EU-27 benchmark was 19.95%.

### Longer description

The map presents the percentage of enterprises with 10 or more persons employed in non-financial sectors that used at least one artificial intelligence technology in 2025. Seven colour intervals represent adoption rates, progressing from light green for lower adoption to dark blue for higher adoption. Non-EU countries appear in grey.

Denmark recorded the highest reported adoption rate (42.03%), while Romania recorded the lowest (5.21%). Both countries are identified through direct annotations and arrows. The published EU-27 benchmark is 19.95%. Small differences between countries may reflect survey sampling uncertainty.

### Changes and remaining limitations

The template I used offered no controls for the white borders or non-EU grey. I darkened the first two fills. At PDF size I could see the outlines of Romania, Bulgaria, Greece and Cyprus more clearly. I retained labels for Luxembourg, Malta and Cyprus.

I kept seven intervals to preserve geographical detail. With a maximum black-to-white contrast of 21:1, a strictly ordered seven-step luminance scale cannot achieve 3:1 at every step. The second and third intervals (10.5%–15.7% and 15.7%–21.0%) are especially difficult to distinguish in grayscale at 1.02:1. I will include the 27 country rates in a text table alongside the map. Adding every rate directly to the map would crowd the labels.


## 2 · Reported Enterprise AI Adoption by Company Size Across EU Member States (2025)

[Original chart](../../charts/RQ2/RQ2_DW_V4_before.png) · [Revised chart](../../charts/RQ2/RQ2_DW_V4_after.png)

![Connected dot plot comparing reported AI adoption rates among small, medium and large enterprises across the 27 EU member states and the EU-27 aggregate in 2025. In every row, small enterprises appear on the left, medium enterprises in the middle and large enterprises on the right.](../../charts/RQ2/RQ2_DW_V4_after.png)

### Contrast

The table below records the original chart. I used WebAIM Contrast Checker and reused measurements from the map for identical colour pairs. The markers have no outlines. I compared text with 4.5:1 and graphics with 3:1. Gridlines are secondary guides.

| Element | Foreground | Adjacent colour | Ratio | Reference | Result |
|---|---|---|---:|---:|---|
| T1 Title and subtitle | #181818 | #FFFFFF | 17.75:1 | 4.5:1 | Meets |
| T2 Country names | #333333 | #FFFFFF | 12.63:1 | 4.5:1 | Meets |
| T3 Legend | #333333 | #FFFFFF | 12.63:1 | 4.5:1 | Meets |
| T4 Axis percentages | #888888 | #FFFFFF | 3.54:1 | 4.5:1 | Below |
| T5 Note | #656565 | #FFFFFF | 5.82:1 | 4.5:1 | Meets |
| T6 Source | #767676 | #FFFFFF | 4.60:1 | 4.5:1 | Meets |
| D1 Small on white | #FCB229 | #FFFFFF | 1.81:1 | 3:1 | Below |
| D2 Medium on white | #B8542D | #FFFFFF | 4.83:1 | 3:1 | Meets |
| D3 Large on white | #842C00 | #FFFFFF | 8.96:1 | 3:1 | Meets |
| D4 Small on connector | #FCB229 | #CCCCCC | 1.13:1 | 3:1 | Below |
| D5 Medium on connector | #B8542D | #CCCCCC | 3.01:1 | 3:1 | Meets |
| D6 Large on connector | #842C00 | #CCCCCC | 5.58:1 | 3:1 | Meets |
| G1 Small on vertical grid | #FCB229 | #E6E6E6 | 1.45:1 | 3:1 | Below |
| G2 Medium on vertical grid | #B8542D | #E6E6E6 | 3.87:1 | 3:1 | Meets |
| G3 Large on vertical grid | #842C00 | #E6E6E6 | 7.18:1 | 3:1 | Meets |
| G4 Small on horizontal grid | #FCB229 | #EEEEEE | 1.56:1 | 3:1 | Below |
| G5 Medium on horizontal grid | #B8542D | #EEEEEE | 4.16:1 | 3:1 | Meets |
| G6 Large on horizontal grid | #842C00 | #EEEEEE | 7.73:1 | 3:1 | Meets |
| L1 Connector on white | #CCCCCC | #FFFFFF | 1.60:1 | 3:1 | Below |
| L2 Vertical grid on white | #E6E6E6 | #FFFFFF | 1.24:1 | 3:1 | Below |
| L3 Horizontal grid on white | #EEEEEE | #FFFFFF | 1.16:1 | 3:1 | Below |
| L4 Connector on vertical grid | #CCCCCC | #E6E6E6 | 1.28:1 | 3:1 | Below |
| L5 Connector on horizontal grid | #CCCCCC | #EEEEEE | 1.38:1 | 3:1 | Below |

#### Revised medium-enterprise markers

I changed the medium dots from #B8542D to #CF683F and rechecked the four affected pairs in WebAIM. All other marker colours stayed the same.

| Adjacent surface | Before | After | Against 3:1 |
|---|---:|---:|---|
| D2 White #FFFFFF | 4.83:1 | 3.67:1 | Meets |
| D5 Connector #CCCCCC | 3.01:1 | 2.29:1 | Below |
| G2 Vertical grid #E6E6E6 | 3.87:1 | 2.94:1 | Below |
| G5 Horizontal grid #EEEEEE | 4.16:1 | 3.16:1 | Meets |

The revised dots have less contrast against all four surfaces. They now fall below the reference against the connector and vertical gridlines.

### Colour-blind safety

I repeated the simulations after changing the medium dots. With both palettes, I could distinguish all three categories in Datawrapper’s protanopia, deuteranopia, tritanopia and grayscale simulations. The palette avoids red–green opposition. I checked all 27 countries and the EU-27 aggregate. The dots followed the same order in every row. At PDF size, Romania’s small and medium markers were close together but did not overlap.

### Alternative text

Connected dot plot comparing reported AI adoption rates among small, medium and large enterprises across the 27 EU member states and the EU-27 aggregate in 2025. In every row, small enterprises appear on the left, medium enterprises in the middle and large enterprises on the right.

### Longer description

The chart displays the percentage of enterprises using at least one AI technology in 2025 across 27 EU member states and the EU-27 aggregate.

Countries are arranged vertically in descending order of reported AI adoption among large enterprises. The horizontal axis represents adoption rates as percentages.

Each row contains three circular markers representing small enterprises (10–49 persons employed), medium enterprises (50–249 persons employed) and large enterprises (250 or more persons employed). The markers consistently follow this left-to-right order across all rows.

Horizontal grey lines connect the markers to illustrate the range of reported adoption rates within each country. The EU-27 aggregate is included as a separate reference row.

**Verified EU-27 values for the reference row** — Small 17.01%, medium 30.40%, large 55.03%.

### Decisions and remaining limitations

I added “In every row, dots represent small, medium and large enterprises from left to right.” The four sentences wrap cleanly at PDF size. The footer still uses #656565 on white (5.82:1).

I retained the small-enterprise colour because I could see the markers at PDF size in my tests. Their contrast remains below 3:1 against every tested background, particularly the connector (1.13:1). Position helps readers identify a visible marker, but some readers may still miss it.

I could read the percentage labels at PDF size. The Datawrapper settings available to me did not let me change the axis label or connector colours. The labels (3.54:1) and connectors (1.60:1 on white) remain below their references. Connectors help group each row and show the spread. The subtle gridlines help align countries and estimate values. I kept them light to avoid drawing attention away from the dots.

I retained #CF683F because I found the medium dots easier to distinguish from the dark brown large-enterprise dots (#842C00). I accepted the lower contrast against the connector and vertical gridlines. The footer explains the position of each size class independently of colour.

I restored the missing percentage symbols on the horizontal axis.


## 3 · Reported Enterprise AI Adoption over Time in the EU-27 (2021–2025)

![Line chart showing reported AI adoption among EU-27 enterprises between 2021 and 2025. Adoption increased from 6.1% to 17.0% among small enterprises, from 12.6% to 30.4% among medium enterprises, and from 28.4% to 55.0% among large enterprises. No 2022 observation is available.](../../charts/RQ3/RQ3_DW_V3.png)

### Contrast

I used WebAIM Contrast Checker and reused my previous measurements for identical pairs. I compared text with 4.5:1 and graphics with 3:1. These references guide the review. I grouped elements with identical colours and roles.

| Element | Foreground | Adjacent colour | Ratio | Reference | Result |
|---|---|---|---:|---:|---|
| Title and subtitle | #181818 | #FFFFFF | 17.75:1 | 4.5:1 | Meets |
| Year labels | #333333 | #FFFFFF | 12.63:1 | 4.5:1 | Meets |
| Y-axis labels | #888888 | #FFFFFF | 3.54:1 | 4.5:1 | Below |
| Small percentages and end label | #FCB229 | #FFFFFF | 1.81:1 | 4.5:1 | Below |
| Medium percentages and end label | #B8542D | #FFFFFF | 4.83:1 | 4.5:1 | Meets |
| Large percentages and end label | #842C00 | #FFFFFF | 8.96:1 | 4.5:1 | Meets |
| Footnote | #656565 | #FFFFFF | 5.82:1 | 4.5:1 | Meets |
| Credit line | #767676 | #FFFFFF | 4.60:1 | 4.5:1 | Meets |
| Small line and markers on white | #FCB229 | #FFFFFF | 1.81:1 | 3:1 | Below |
| Medium line and markers on white | #B8542D | #FFFFFF | 4.83:1 | 3:1 | Meets |
| Large line and markers on white | #842C00 | #FFFFFF | 8.96:1 | 3:1 | Meets |
| Small line on grid | #FCB229 | #E6E6E6 | 1.45:1 | 3:1 | Below |
| Medium line on grid | #B8542D | #E6E6E6 | 3.87:1 | 3:1 | Meets |
| Large line on grid | #842C00 | #E6E6E6 | 7.18:1 | 3:1 | Meets |
| Small line on hatching | #FCB229 | #CCCCCC | 1.13:1 | 3:1 | Below |
| Medium line on hatching | #B8542D | #CCCCCC | 3.01:1 | 3:1 | Meets |
| Large line on hatching | #842C00 | #CCCCCC | 5.58:1 | 3:1 | Meets |
| Small line on band | #FCB229 | #F5F5F5 | 1.66:1 | 3:1 | Below |
| Medium line on band | #B8542D | #F5F5F5 | 4.43:1 | 3:1 | Meets |
| Large line on band | #842C00 | #F5F5F5 | 8.22:1 | 3:1 | Meets |
| Horizontal grid | #E6E6E6 | #FFFFFF | 1.24:1 | 3:1 | Below |
| Baseline | #333333 | #FFFFFF | 12.63:1 | 3:1 | Meets |
| Band on white | #F5F5F5 | #FFFFFF | 1.09:1 | 3:1 | Below |
| Hatching on band | #CCCCCC | #F5F5F5 | 1.47:1 | 3:1 | Below |
| Horizontal grid on band | #E6E6E6 | #F5F5F5 | 1.14:1 | 3:1 | Below |
| Baseline on band | #333333 | #F5F5F5 | 11.58:1 | 3:1 | Meets |

### Colour-blind safety

In Datawrapper’s protanopia and deuteranopia simulations, I could distinguish all three series. Under tritanopia the small series appeared coral and the two reddish-brown series looked more alike. Marker shapes and direct labels still identified them. In grayscale I could distinguish the lines by brightness and read the percentage labels. At PDF size the shapes were distinct and the end labels did not overlap. Identification does not depend on a red–green distinction.

### Alternative text

Line chart showing reported AI adoption among EU-27 enterprises between 2021 and 2025. Adoption increased from 6.1% to 17.0% among small enterprises, from 12.6% to 30.4% among medium enterprises, and from 28.4% to 55.0% among large enterprises. No 2022 observation is available.

### Longer description

The chart shows the percentage of EU-27 enterprises using at least one AI technology. Circles represent small enterprises, squares represent medium enterprises and triangles represent large enterprises. Size is measured in persons employed. The shaded band marks 2022. The solid segments connect 2021 and 2023 directly without estimating a 2022 value.

| Year | Small (10–49) | Medium (50–249) | Large (250+) |
|---|---:|---:|---:|
| 2021 | 6.1% | 12.6% | 28.4% |
| 2022 | No observation | No observation | No observation |
| 2023 | 6.4% | 13.1% | 30.5% |
| 2024 | 11.2% | 21.0% | 41.2% |
| 2025 | 17.0% | 30.4% | 55.0% |

### Decisions and remaining limitations

I retained the gold series. I could follow it across the shaded band at PDF size, but the line and labels may be difficult for some readers to see. The template settings available to me limited changes to the labels and Y-axis text. I included all 12 verified percentages in the table so readers can look up each value independently of the chart.

I kept the shaded band despite its low contrast. The solid lines could suggest annual measurement. The 2022 tick is a calendar reference. There is no marker or percentage at that tick, the distance between observations spans two years, and the footnote states “No 2022 observation in this series.” I retained the subtle horizontal gridlines as secondary guides because each observed point has a value label.

## 4 · Reported barriers to AI adoption in the EU-27, 2025

![Heatmap of eight barriers to AI adoption reported in 2025 by EU-27 enterprises that had ever considered using AI. Lack of relevant expertise was reported by 70.87% of small, 69.18% of medium and 65.11% of large enterprises.](../../charts/RQ4/RQ4_MPL_V1.png)

### Contrast

I used WebAIM Contrast Checker. The text reference is 4.5:1. I used 3:1 for graphical elements and recorded secondary guides separately.

| Element on white (#FFFFFF) | Colour | Ratio | Result |
|---|---|---:|---|
| Title, subtitle, row and column headings, scale title and ticks, explanatory note | #142C40 | 14.34:1 | Meets |
| Source and author | #475E72 | 6.74:1 | Meets |
| Horizontal row rules | #DBE4EE | 1.28:1 | Below |

All 24 percentage labels meet the text reference. The last column compares the white (#FFFFFF) divider with each fill. For white text, the same measurement applies to both. Rows follow the chart from top to bottom.

| Barrier | Size | Fill | Text | Text ratio | Divider ratio |
|---|---|---|---|---:|---:|
| Expertise | Small | #08306B | #FFFFFF | 12.76:1 | 12.76:1 |
| Expertise | Medium | #083674 | #FFFFFF | 11.73:1 | 11.73:1 |
| Expertise | Large | #084489 | #FFFFFF | 9.55:1 | 9.55:1 |
| Legal consequences | Small | #1C6BB0 | #FFFFFF | 5.55:1 | 5.55:1 |
| Legal consequences | Medium | #2E7EBC | #000000 | 4.82:1 | 4.35:1 |
| Legal consequences | Large | #2777B8 | #FFFFFF | 4.75:1 | 4.75:1 |
| Privacy | Small | #2373B6 | #FFFFFF | 5.00:1 | 5.00:1 |
| Privacy | Medium | #2474B6 | #FFFFFF | 4.94:1 | 4.94:1 |
| Privacy | Large | #105CA4 | #FFFFFF | 6.79:1 | 6.79:1 |
| Data quality or availability | Small | #4594C7 | #000000 | 6.31:1 | 3.32:1 |
| Data quality or availability | Medium | #4896C8 | #000000 | 6.47:1 | 3.24:1 |
| Data quality or availability | Large | #4393C6 | #000000 | 6.22:1 | 3.37:1 |
| Compatibility | Small | #4E9ACA | #000000 | 6.79:1 | 3.08:1 |
| Compatibility | Medium | #4C99CA | #000000 | 6.71:1 | 3.12:1 |
| Compatibility | Large | #5EA5D1 | #000000 | 7.77:1 | 2.69:1 (below) |
| Costs | Small | #5AA3CF | #000000 | 7.57:1 | 2.77:1 (below) |
| Costs | Medium | #62A8D2 | #000000 | 8.05:1 | 2.60:1 (below) |
| Costs | Large | #6FB0D6 | #000000 | 8.85:1 | 2.37:1 (below) |
| Ethics | Small | #A3CCE3 | #000000 | 12.30:1 | 1.70:1 (below) |
| Ethics | Medium | #B0D1E7 | #000000 | 13.12:1 | 1.60:1 (below) |
| Ethics | Large | #B6D4E9 | #000000 | 13.58:1 | 1.54:1 (below) |
| Usefulness | Small | #BFD8EC | #000000 | 14.24:1 | 1.47:1 (below) |
| Usefulness | Medium | #D1E2F2 | #000000 | 15.87:1 | 1.32:1 (below) |
| Usefulness | Large | #DBE9F6 | #000000 | 16.99:1 | 1.23:1 (below) |

### Colour-blind safety and readability

I checked the heatmap selected for the project PDF in Coblis (Color Blindness Simulator). The final image filename is RQ4_MPL_V1.png.

The light-to-dark progression remained clear under protanopia and deuteranopia. Under tritanopia the blues shifted towards teal and cyan, while their brightness order remained readable. All 24 percentages were legible in grayscale. The single blue scale avoids red–green comparisons. Printed percentages distinguish even closely shaded cells.

At PDF size, the eight barrier labels wrapped without clipping. The three headings aligned with their columns. I could read the bold cell values, scale from 0% to 70.87%, and explanatory note.

### Alternative text

Heatmap of eight barriers to AI adoption reported in 2025 by EU-27 enterprises that had ever considered using AI. Lack of relevant expertise was reported by 70.87% of small, 69.18% of medium and 65.11% of large enterprises.

### Long description
Columns show small (10–49), medium (50–249) and large (250+) enterprises. Each percentage uses enterprises of that size that had ever considered AI as its base. Darker blue indicates higher percentages. Enterprises could report multiple barriers, so percentages need not sum to 100%. Reported reasons alone cannot establish causation. The table gives all 24 values in text.

| Barrier | Small | Medium | Large |
|---|---:|---:|---:|
| Expertise | 70.87% | 69.18% | 65.11% |
| Unclear legal consequences | 54.79% | 49.41% | 51.22% |
| Data protection and privacy | 52.49% | 52.32% | 58.76% |
| Data availability or quality | 43.66% | 42.83% | 43.81% |
| Incompatible equipment or systems | 41.69% | 41.98% | 37.99% |
| High costs | 38.82% | 37.32% | 34.78% |
| Ethical considerations | 25.31% | 22.70% | 21.20% |
| AI considered unhelpful | 19.22% | 13.76% | 9.77% |

### Design decision

I retained the white dividers and horizontal rules. They help readers scan rows and columns. Some boundaries fall below 3:1, but the aligned headings, row labels and printed percentages still identify each value without the rules or colour scale. The table above provides the same values as text.
