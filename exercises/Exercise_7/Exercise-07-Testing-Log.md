# Exercise 7 · Tests with several tools and libraries

Syed Abdullah Hasan · The European AI Divide · 24–27 December 2026

I tested 18 chart versions and selected four for the project PDF. The result links open the original exports in the accompanying tests folder. The data come from Eurostat’s [isoc_eb_ai](https://ec.europa.eu/eurostat/databrowser/view/isoc_eb_ai/default/table?lang=en) dataset. I recorded tool names where I did not have version numbers.

## RQ1 · AI adoption across the EU member states

I mapped the share of enterprises with 10 or more persons employed using at least one AI technology in 2025. I used the published EU-27 rate of 19.95% as a benchmark. The two five-class exports have descriptive filenames here so they remain distinct from the seven-class tests.

| Date | Tool or library (version, if known) | What I tried (chart and data) | Result (file or link) | Kept or dropped, and why |
|---|---|---|---|---|
| 24 Dec 2026 | Datawrapper | Choropleth of 27 countries with five blue classes. | [RQ1_blue.webp](../../charts/RQ1/fig1_v1.png) | Dropped. The first three shades looked almost identical. |
| 24 Dec 2026 | Datawrapper | Five-class choropleth with a green-to-blue palette. | [RQ1_green_blue.webp](../../charts/RQ1/fig1_v2.png) | Dropped. The broad intervals grouped many countries together and the map lacked callouts for the extremes. |
| 24 Dec 2026 | Datawrapper | Seven equal intervals and a text block listing the highest and lowest rates. | [fig1_v2.webp](../../charts/RQ1/fig1_v3.png) | Dropped. I preferred arrows that connected the rates to the countries. |
| 24 Dec 2026 | Datawrapper | Seven intervals, selective labels and arrows for Denmark and Romania. | [fig1_v4.webp](../../charts/RQ1/fig1_v4.png) | **Kept.** I could identify both extremes and read the benchmark without overlapping country names. |
| 25 Dec 2026 | Python · Plotly | Interactive map of the same 27 rates with hover values. | [rq1.plotly.html](../../charts/RQ1/rq1.plotly.html) | Dropped. The static PDF lost the hover values. Fewer labels were visible and the footer was too far from the map. |

## RQ2 · Adoption by enterprise size and country

I compared three size classes (10–49, 50–249 and 250+ persons employed) in 2025. Each plot shows 81 country observations and three published EU-27 rates. The ranking follows the large-enterprise rate.

| Date | Tool or library (version, if known) | What I tried (chart and data) | Result (file or link) | Kept or dropped, and why |
|---|---|---|---|---|
| 26 Dec 2026 | Python · Matplotlib | Connected dot plot with three shapes and a separate EU-27 row. | [RQ2_MPL_V1.webp](../../charts/RQ2/RQ2_MPL_V1.png) | Dropped. The rows were compressed, the title lines overlapped and the axis label ran into the notes. |
| 26 Dec 2026 | Datawrapper | Connected dots in three orange shades. | [RQ2_DW_V1.webp](../../charts/RQ2/RQ2_DW_V1.png) | Dropped. The medium label read 50–240, the axis had unnecessary decimals and the notes omitted the range and aggregate. |
| 26 Dec 2026 | Datawrapper | Corrected size labels and highlighted the EU-27 row. | [RQ2_DW_V2.webp](../../charts/RQ2/RQ2_DW_V2.png) | Dropped. The highlight faded all 27 country rows and reduced contrast in grayscale. |
| 26 Dec 2026 | Datawrapper | Restored opacity and labelled the EU-27 aggregate explicitly. | [RQ2_DW_V3.webp](../../charts/RQ2/RQ2_DW_V3.png) | Dropped after refinement. I kept the layout and changed the legend order in V4. |
| 26 Dec 2026 | Datawrapper | Ordered the legend from small to medium to large. | [RQ2_DW_V4.webp](../../charts/RQ2/RQ2_DW_V4.png) | **Kept.** The legend follows the dots, all country rows remain visible and the footer explains the range and aggregate. |

## RQ3 · EU-27 adoption over time

I checked all 12 observations for the three size classes in 2021, 2023, 2024 and 2025. There is no 2022 observation in this series. I did not estimate one.

| Date | Tool or library (version, if known) | What I tried (chart and data) | Result (file or link) | Kept or dropped, and why |
|---|---|---|---|---|
| 26 Dec 2026 | Datawrapper | Line chart with a 0–100% axis and broad shading between 2021 and 2023. | [RQ3_DW_V1.webp](../../charts/RQ3/RQ3_DW_V1.png) | Dropped. The chart had excess space, pale lines and an inaccurate note about missing years. |
| 26 Dec 2026 | Datawrapper | Used a 0–60% axis, distinct markers, narrower shading and a top legend. | [RQ3_DW_V2.webp](../../charts/RQ3/RQ3_DW_V2.png) | Dropped. The legend repeated the direct labels. The note described dashed lines although the segments were solid. |
| 26 Dec 2026 | Datawrapper | Removed the top legend and explained the solid lines across the gap. | [RQ3_DW_V3.webp](../../charts/RQ3/RQ3_DW_V3.png) | **Kept.** The direct labels identify each series and the marker shapes remained clear in grayscale. |
| 26 Dec 2026 | RAWGraphs | Line chart with proportional year spacing and series labels. | [RQ3_RG_V1.webp](../../charts/RQ3/RQ3_RG_V1.png) | Dropped. The export needed additional editing to show the title, exact percentages and a note about 2022. |

## RQ4 · Reported barriers to AI adoption

Within each size class, the denominator is EU-27 enterprises that had ever considered using AI in 2025 (PC_ENT_AI_EC). I verified all 24 percentages. I checked the descending row order against the published 10+ aggregate for each barrier. Enterprises could report multiple reasons.

| Date | Tool or library (version, if known) | What I tried (chart and data) | Result (file or link) | Kept or dropped, and why |
|---|---|---|---|---|
| 27 Dec 2026 | Kanaries | Heatmap with eight barriers and three size columns. | [RQ4_KR_V1.webp](../../charts/RQ4/RQ4_KR_V1.png) | Dropped. The cramped layout truncated the barrier descriptions and made the cell labels difficult to format. |
| 27 Dec 2026 | ChartLoad | Imported the barrier data to build an 8 × 3 heatmap. | [RQ4_CL_V1.webp](../../charts/RQ4/RQ4_CL_V1.png) | Dropped. The export showed a single strip of eight values, so I could not compare the three size classes. |
| 27 Dec 2026 | Python · Matplotlib | Wrapped barrier labels and printed percentages on a shared blue scale from 0% to 70.87%. | [RQ4_MPL_V1_7.png](../../charts/RQ4/RQ4_MPL_V1.png) | **Kept.** All eight labels fit and the contrasting text made each percentage readable. This chart supplies the second tool alongside Datawrapper. |

## Paper sketches

- [RQ1 sketch](../../charts/Hand%20Sketches/Fig1.jpg)
- [RQ2 sketch](../../charts/Hand%20Sketches/Fig2.jpg)
- [RQ3 sketch](../../charts/Hand%20Sketches/Fig3.jpg)
- [RQ4 sketch](../../charts/Hand%20Sketches/Fig4.jpg)
