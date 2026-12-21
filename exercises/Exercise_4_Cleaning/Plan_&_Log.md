## My Questions ##
- Which EU member state had the highest enterprise AI adoption rate in 2025?

- How does enterprise AI adoption vary across company size classes (10–49, 50–249, and 250+ employees) across EU member states in 2025?

- How has overall AI adoption changed over time (2021, 2023, 2024, 2025) across enterprise size classes in the EU-27?

- What are the main barriers preventing EU-27 enterprises that considered AI from adopting it in 2025, across size classes?

## My Dataset ##
The Eurostat Artificial intelligence by size class of enterprise dataset (isoc_eb_ai), covering 2021, 2023, 2024, and 2025: 72,527 rows, 12 columns (DATAFLOW, LAST UPDATE, freq, size_emp, nace_r2, indic_is, unit, geo, TIME_PERIOD, OBS_VALUE, OBS_FLAG, CONF_STATUS) — reduced to 8 columns after removing the 4 single-value constant columns (DATAFLOW, LAST UPDATE, freq, nace_r2).


## 1. Cleaning plan (before changing anything)
## What I looked at ##
I inspected Eurostat's Artificial intelligence by size class of enterprise dataset (isoc_eb_ai) using OpenRefine. The original dataset contained 72,527 rows and 12 columns. I performed random checks on 15 entire rows and examined all eight cleaning checklist items. I found no structural inconsistencies in the sampled rows.

I verified the uniqueness of observations using a temporary composite key consisting of seven dimensions (freq, size_emp, nace_r2, indic_is, unit, geo and TIME_PERIOD) and OpenRefine's duplicate facet. No duplicate observation keys were identified.

I also checked whether the dataset supported my four research questions. The selected subsets contained 27, 81, 12 and 24 observations respectively, matching the expected counts. No blank measurements were identified within these selections.


| Problem  | Task (checklist item)|      Priority     |              
| ------------- | ------------- |  ------------ |
| OBS_VALUE is stored as text, with different textual representations of zero (0 and 0.00). Convert non-blank values to numeric values for quantitative analysis.   | Type and format     |      1         |
| TIME_PERIOD is stored as text. Convert it to numeric values to support chronological visualisation with unequal time intervals.     | Type and format     |    1           |
| OBS_VALUE contains 1,771 blank measurements, including 682 confidential observations. Preserve missing values in the master dataset and filter blank measurements from visualisation datasets without estimating confidential values.     | NULL values    |     2          |
DATAFLOW, freq, nace_r2 and LAST UPDATE contain one distinct value each, without blanks. Remove these constant columns while documenting the dataset identity, frequency, economic activity coverage and update timestamp. | Overall Structure | 3 |


## 2. Cleaning log (one line for each step)

| Step  | What Changed | Rows or cells effected |   File Version (before -> after)|              
| ------------- | ------------- |  ------------ | ----------------|
| 1     | OBS_VALUE text converted into numerical data   |            70,756 cells    |     v1 --> v2|
| 2      | TIME_PERIOD text converted into numerical data    | 72,527 cells              |    v2 --> v3             |
| 3      | Removed null values from OBS_VALUE column (preserved in orignal dataset, if ever needed in future)    |    1771 rows removed           |   v3 --> v4              |
| 4| Removed unuseful columns from dataset  |4 columns removed | v4 --> v5 |


## 3. Before & After
Files in my repository: data/raw/isoc_eb_ai_linear.csv (the original); data/processed/isoc-eb-ai-linear-csv.openrefine-v2.tar to
isoc-eb-ai-linear-csv.openrefine-v5.tar (one for each step); the plan and the log in `exercises/Exercise_4_Cleaning/`.

|Metric|Before `v1` |After `v5`|
| ---  | ---  |---   |
|Rows| 72527 | 70756
|Columns| 12 | 8
|OBS_VALUE as numbers| 0 | 70756
|TIME_PERIOD as numbers| 0 | 70756
|OBS_VALUE null values| 1771 blanks (incl. 682 C) | 0

Before the cleaning process, OBS_VALUE and TIME_PERIOD were stored as text, which was stopping me to do numerical calculations. After v5 all the values of OBS_VALUE and TIME_PERIOD are in numeric form and all 1,771 missing and confidential observations remain preserved in the master dataset (v1) while excluded from v5 and the four research questions have zero blanks. 

## 4. Limits Of My Dataset
---
- Leaves out some industries, it doesn't include farming, mining, forestry, fishing, quarrying and banking/finance, so it doesn't cover all of the industries

- Missing the year 2022, Data available for 2021 and then 2023, leaving a gap of 2 years between 2021 and 2023

- 1771 rows have blank values (including 682 kept secret for privacy)

- Dataset have some overlapping Size groups like (10+ and 10-49) and many different units, so mixing or adding them together will double-count values and causes misleading visuals.