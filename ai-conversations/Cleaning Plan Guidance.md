**You:**

I am preparing the cleaning plan for Exercise 4 of my Data Visualization course.

My project is “The European AI Divide — Are Small Businesses Being Left Behind?” using Eurostat's Artificial intelligence by size class of enterprise dataset (isoc_eb_ai).

Read Project-lock-in.txt, Module 5, the Exercise 4 template and the Learning Agreement from the project sources.

I will independently inspect the original dataset in OpenRefine without changing it.

I will provide only column names, my own written observations and summaries of checks that I have personally performed. I will not provide dataset records.

Guide me through the eight cleaning checklist items in order:

1. Overall structure
2. Type and format
3. Measuring conventions
4. NULL values
5. Multiple values in the same cell
6. Spelling, wording and capitalisation
7. Disambiguation
8. Duplicates

Also remind me to perform random checks on entire rows and assess whether the dataset fits my research questions.

Work through one checklist item at a time.

For each item:

- Explain what I should investigate.
- Ask me what I observed.
- Challenge unsupported assumptions.
- Suggest possible checks where necessary.
- Explain how I can independently verify them.

Do not assume that a problem exists.
Do not invent observations, numbers or findings.
Do not decide which records should be removed or modified.
Do not assign priorities on my behalf.
Do not provide code unless I explicitly request it.

Once I have completed my inspection and made my own decisions, help me organise my findings using the official cleaning plan columns:

Problem | Task (checklist item) | Priority

Preserve my decisions and observations exactly.

Keep this interaction within Encouraged and Allowed AI usage.

* * *

**ChatGPT:**

I’ve reviewed your **Project-lock-in.txt**, Module 5 slides, official Exercise 4 template, example cleaning report and Learning Agreement.

We will follow these rules throughout this conversation:

- You independently inspect the dataset and make all decisions.
- I explain concepts, suggest checks and challenge unsupported assumptions.
- We complete one checklist item at a time.
- We make no changes during the inspection phase.
- We document only problems you actually identify.
- You determine the priorities.

Once all eight items are completed, we will organise your findings into the official cleaning plan.

| Problem | Task (checklist item) | Priority |
|---|---|---|

We will also assess the dataset's suitability for your four research questions and document your random row checks.

Our approach falls within **Encouraged and Allowed AI usage**. Remember to preserve this conversation for your AI Usage Appendix.

---

# 1/8 — Overall structure

**Reference — Module 5, M5.02 and M5.03**

## What should you investigate?

The professor specifies two fundamental conditions for a properly structured dataset.

- One column for each variable.
- One row for each observation.

You need to establish whether your dataset satisfies these conditions.

## How to inspect in OpenRefine

### A. Inspect the columns

Examine all column headers and consider the following questions.

- Does each column represent a distinct variable?
- Are the column names understandable?
- Are multiple variables combined into a single column?
- Are there any unnecessary header rows, introductory text or footnotes imported as observations?
- Does the imported structure match the original downloaded file?

### B. Understand what one row represents

Ask yourself:

- What exactly does a single row represent?
- Which combination of columns describes an observation?
- Does every row follow the same logical structure?
- Are values consistently positioned under their corresponding columns?

Be careful when interpreting observations. Your project uses aggregate statistics, so independently verify the unit of observation against Eurostat's metadata.

### C. Perform random checks on entire rows

This is explicitly requested in **M5.03 and the official Exercise 4 template**.

1. Select several rows randomly from different parts of the dataset.
2. Read each selected row horizontally, from the first column to the last.
3. Check whether the information forms a coherent observation.
4. Look for misplaced values, unexpected structural differences or alignment issues.
5. Record how many entire rows you inspected and what you observed.

The professor's example uses five rows, but the template does not prescribe a fixed sample size.

### D. Make a preliminary assessment of research suitability

Consider whether the structure contains the information necessary to investigate your research questions.

| Research question | Information to look for |
|---|---|
| RQ1 — Country comparison | Geography, year, overall AI adoption |
| RQ2 — Enterprise size gap | Enterprise size, geography, AI adoption |
| RQ3 — Change over time | Survey years, enterprise size, EU aggregate |
| RQ4 — Barriers to adoption | Reasons for non-adoption, enterprise size, appropriate denominator |

At this stage, establish whether the relevant variables are available. We will examine their actual coverage and suitability throughout the inspection.

## Your turn

Please independently inspect the dataset and respond using this structure.

**1. Dataset dimensions**

- Total rows:
- Total columns:

**2. Column names**

- List all column names exactly as displayed.

**3. Unit of observation**

- What does one row represent?
- Which columns together describe an observation?

**4. Structural observations**

- Does each column represent one variable?
- Does each row represent one observation?
- Did you identify any structural irregularities?

**5. Random row checks**

- Number of entire rows inspected:
- How you selected them:
- Your observations:

**6. Preliminary research suitability**

- Does the structure appear to support your four research questions?
- What evidence supports your assessment?
- Is anything unclear or still unverified?

**Do not share actual dataset records or make any transformations.** If you identify no structural problems, that is a valid outcome, provided you can explain how you checked.

I will review your observations and challenge anything that needs further verification before we proceed to **2/8 — Type and format**.

* * *

**You:**

isoc eb ai linear
**72,527 rows**  and 12 Columns
The statistical unit is the enterprise.
indicators (company using how much AI)
Columns are:
DATAFLOW: it just has only one value which is "id" of the study
LAST UPDATE: year + time of last info update of organization information
freq: it also has only one value which is "annual", which shows the data annually update
size_emp: 8 categories (10 persons employed or more, 250 persons employed or more1 ,From 0 to 1 person employed, From 0 to 9 persons employed ,From 10 to 249 persons employed, From 10 to 49 persons employed, From 2 to 9 persons employed, From 50 to 249 persons employed)
**nace_r2**  
**indic_is** 
**unit**  [Percentage of enterprises, Percentage of enterprises where persons employed have access to the internet, Percentage of the enterprises using at least one AI technologies, Percentage of the enterprises using no AI technologies, Percentage of the enterprises which ever considered to use any of the AI technologies, Percentage of the enterprises which process data on individuals using AI technologies]
**geo: Country name**
**TIME_PERIOD** : Year
**OBS_VALUE**
**OBS_FLAG**
**CONF_STATUS**

I've checked 15 random rows, i've selected it randomly, and each record is unique

structure appear to support the research questions
this database have alot of information like the number_of_employee and different units like Percentage of the enterprises using no AI technologie and Percentage of the enterprises using atleast one AI technologie

still there are alot of units to do analysis, have to choose 2 or 3 of them

* * *

**ChatGPT:**

Good start. You have completed a substantial part of the structural inspection. However, several observations need clarification before we can consider this checklist item complete.

# 1/8 — Overall structure (Review)

## 1. Dataset dimensions

| Property | Your observation |
|---|---|
| Dataset | isoc_eb_ai_linear |
| Rows | 72,527 |
| Columns | 12 |
| Random rows inspected | 15 |

These are your reported inspection results.

## 2. Understanding the columns

Some of your column descriptions need further investigation.

| Column | My feedback |
|---|---|
| DATAFLOW | Verify whether it identifies the dataset or the study. |
| LAST UPDATE | Does this represent the dataset's update timestamp or an individual organisation's information update? |
| freq | Does annual frequency describe the observation period or how frequently Eurostat updates the dataset? |
| size_emp | You have identified eight categories. Consider whether these categories overlap. |
| nace_r2 | Description missing. |
| indic_is | Description missing. |
| unit | You have identified different measurement denominators. We will investigate these in Item 3. |
| geo | Verify whether every geographical entity is an individual country. |
| TIME_PERIOD | Your description identifies the time dimension. |
| OBS_VALUE | Description missing. |
| OBS_FLAG | Description missing. |
| CONF_STATUS | Description missing. |

You can independently verify these meanings using Eurostat's dataset documentation, metadata and OpenRefine text facets.

## 3. Unit of observation — Important distinction

You wrote:

> The statistical unit is the enterprise.

This may correctly describe the statistical unit of the survey. However, it does not necessarily describe what a row in your downloaded dataset represents.

Consider this distinction:

- **Statistical unit:** The entity about which information is collected.
- **Unit of observation in the downloaded table:** The information represented by a single row.

Ask yourself:

- Does one row contain information about one identifiable enterprise?
- Does it represent an aggregated measurement concerning a group of enterprises?
- Which dimensions determine what that measurement refers to?

Try describing a single row in one sentence using your own words.

## 4. Random row checks

You wrote:

> I've checked 15 random rows, I've selected it randomly, and each record is unique.

There are two points to challenge here.

**First, uniqueness.** Inspecting 15 rows cannot establish that all 72,527 records are unique. We will properly investigate uniqueness in Item 8.

**Second, structural consistency.** The purpose of random row checks extends beyond identifying duplicates.

For those 15 rows, consider whether:

- Values appeared under the correct column headers.
- Every row followed the same logical structure.
- Each row represented one coherent observation.
- Anything appeared misplaced or structurally inconsistent.

Report only what you actually checked and observed.

## 5. Fitness for research questions

You have identified enterprise size and different measurement units as supporting evidence. However, that alone is insufficient to establish suitability for all four research questions.

Independently verify the following using text facets.

| Question | What you should verify |
|---|---|
| RQ1 | Are the required geographical entities, year and adoption indicator available? |
| RQ2 | Are the required enterprise size categories available? |
| RQ3 | Are the required survey years and EU aggregate available? |
| RQ4 | Are the relevant barrier indicators and measurement denominator available? |

You also mentioned choosing two or three units. Your Project-lock-in already specifies intended denominators for the research questions. Review those definitions before deciding whether additional units are necessary. We will examine this more closely in Item 3.

---

# Follow-up questions — Item 1

Please answer these remaining questions before we proceed.

1. What do `nace_r2`, `indic_is`, `OBS_VALUE`, `OBS_FLAG` and `CONF_STATUS` represent?
2. What does one row represent, in your own words?
3. Which columns together describe one observation?
4. Does each column represent a single variable?
5. Did your 15 random row checks reveal any structural inconsistencies?
6. Does `geo` contain only individual countries?
7. What did you independently verify regarding the availability of information for each research question?
8. Based on your inspection, have you identified any actual **overall structure problem** that requires cleaning? Explain your reasoning.

You do not need to find a problem simply because it is a checklist item. A verified absence of structural problems is also a meaningful inspection outcome.

**Current status: Item 1 — In progress. No cleaning decisions or priorities assigned.**

* * *

**You:**

nace_r2 = NACE Rev. 2 categories&#x20;

indic_is = These are the indicators that shows why organization don't use AI&#x20;

OBS_value = ratio of organization that are falling into that indicator

OBS_Flag = A break in series (b), low reliability (u), both (bu), or a differing definition (d) may affect interpretation

CONF_STATUS=confencially status



2. One row represent a organization ratio according to the goelogical place (country), year, indicator and size of organization
3. size_emp,indic_is, unit, geo, time period and OBS_VALUE
4. yes
5. No
6. yes for each year
7. for Q1 we have different countries with the obs_value, year and indicator, for Q2 we have organization_size with required information, for Q3 yes 4 years (21,23,24,25) available and for Q4 we have multiple indicators which shows why organization doesn't adopt AI
8. there is no such as structual problem, but there are 3 columns that has only one value throughout the dataset, we will remove them as they are not required and doesn't really giving any information. the columns are [**DATAFLOW**, **freq, nace_r2**]

* * *

**ChatGPT:**

Your understanding of the dataset is improving. Before completing Item 1, I want to challenge a few remaining assumptions, particularly your proposed removal of three columns.

# 1/8 — Overall structure (Second review)

## 1. Column understanding

| Column | Assessment | Feedback |
|---|---|---|
| `nace_r2` | Needs clarification | What does the single category represent in terms of economic activities covered? |
| `indic_is` | Incomplete | Are all indicators exclusively about reasons for non-adoption? Explore the complete text facet. |
| `OBS_VALUE` | Needs refinement | Consider whether its meaning depends on both `indic_is` and `unit`. Is it a ratio or a percentage? |
| `OBS_FLAG` | Satisfactory understanding | We will investigate its implications later. |
| `CONF_STATUS` | Satisfactory basic understanding | We will investigate confidentiality and missing observations in Item 4. |

## 2. Unit of observation

Your explanation is closer to describing the actual structure.

However, consider two questions:

- If two observations have the same country, year, indicator and enterprise size but different measurement denominators, would they represent the same observation?
- Is `OBS_VALUE` a dimension that identifies an observation, or the measurement associated with that observation?

Think about the distinction between **dimensions and measures**.

- Dimensions describe the context of a measurement.
- Measures contain the actual quantitative result.

Reconsider your answer to Question 3 using this distinction.

## 3. Random row inspection

You have reported that:

- You inspected 15 randomly selected entire rows.
- You observed no structural inconsistencies.
- Each column represents a single variable.

This is sufficient to document your random structural inspection. Dataset-wide uniqueness remains unverified until Item 8.

## 4. Geographical coverage

You stated that `geo` contains only individual countries.

I want you to verify this again because your project requires a published EU-27 aggregate for RQ3 and RQ4.

**Independent verification in OpenRefine**

1. Remove any active facet selections or filters.
2. Open the dropdown on `geo`.
3. Select **Facet → Text facet**.
4. Inspect the complete list of geographical entities.
5. Check whether any entries represent groups of countries or regional aggregates.

If only individual countries exist, consider how that would affect your research questions.

## 5. Research question suitability

| Research question | Your reported evidence | Remaining verification |
|---|---|---|
| RQ1 | Countries, year, indicator and observation values | Required adoption indicator and denominator |
| RQ2 | Enterprise size categories | Availability across the required countries |
| RQ3 | 2021, 2023, 2024 and 2025 | Availability of the EU-27 aggregate |
| RQ4 | Multiple non-adoption indicators | Appropriate denominator and EU-27 aggregate |

Your preliminary assessment is reasonable, although complete coverage has yet to be demonstrated.

## 6. Proposed removal of three columns

You proposed removing:

- `DATAFLOW`
- `freq`
- `nace_r2`

Your reasoning is that each contains only one distinct value throughout the dataset.

I want to challenge the assumption that **a constant column necessarily contains no useful information**.

A constant column can still provide contextual information about a dataset.

Before finalising your decision, consider:

| Column | Question to investigate |
|---|---|
| `DATAFLOW` | Does it provide information about dataset identity or provenance? |
| `freq` | Does it communicate the frequency of observations? |
| `nace_r2` | Does it communicate which economic activities are covered by the dataset? |

Also consider:

- Have you verified that each column has exactly one distinct value across the entire unfiltered dataset?
- Have you checked for blanks?
- Would removing these columns affect the interpretation or reproducibility of your analysis?
- If you remove them, where would you preserve any relevant contextual information?

Your proposed removal remains **your decision**. I am asking you to justify it before we record it in the cleaning plan.

Remember that removing a constant column may be a data preparation decision even when the original structure is valid.

**Do not remove anything yet.** We are still preparing the cleaning plan.

---

## Final follow-up for Item 1

Please answer these six questions.

1. Does `indic_is` contain only reasons for non-adoption, or other types of indicators as well?
2. Which columns are dimensions, and which column is the quantitative measure?
3. Does `geo` contain geographical aggregates alongside individual countries?
4. What information does the single value in `nace_r2` communicate?
5. Have you confirmed that the three proposed columns each contain exactly one distinct value and no blanks across the unfiltered dataset?
6. After considering their contextual importance, do you still intend to remove those three columns? Explain your reasoning and how you would preserve any relevant information.

Once these points are resolved, we can close **Item 1 — Overall structure** and proceed to **Item 2 — Type and format**.

* * *

**You:**

1. My bad, it also have those indicators which tell for what purpose company use AI, so in simple term (don't use any AI, use AI for one task, use AI for multiple tasks )
2. all are context and OBS_value is measure, according to my understandting

3) yes it has 27 countries
4) All activities (except agriculture, forestry and fishing, and mining and quarrying), without financial sector
5) yes
6) i intended to remove them, but i will mention in the report that these are the records from companies which doesn't work in agriculture, forestry and fishing, and mining and quarrying

* * *

**ChatGPT:**

We are almost ready to complete **Item 1 — Overall structure**. Your decision regarding the three constant columns is now supported by an independent check, although two points still need clarification.

## 1. Review of your observations

| Check | Status |
|---|---|
| Dataset dimensions | Confirmed by your inspection |
| One column per variable | Confirmed by your inspection |
| One row per observation | Supported by your inspection |
| Random inspection of 15 entire rows | Completed |
| Understanding of indicators | Improved |
| Identification of quantitative measure | Completed |
| Three constant columns with no blanks | Confirmed by your inspection |
| Geographical aggregates | Requires clarification |

Your distinction between contextual information and `OBS_VALUE` as the quantitative measure is reasonable. Remember that some contextual columns provide metadata, while others identify the observation itself.

## 2. Geographical aggregates — One remaining misunderstanding

You answered that there are 27 countries. However, I was asking whether there are **geographical aggregates**.

For example, there is a difference between:

- Germany — an individual country.
- Italy — an individual country.
- European Union (27 countries) — an aggregate representing multiple countries.

Please inspect the complete `geo` text facet again and distinguish individual countries from geographical aggregates.

This is especially important for RQ3 and RQ4.

## 3. Your decision to remove constant columns

I have recorded your proposed decision to remove `DATAFLOW`, `freq` and `nace_r2` because you verified that each contains one distinct value and no blanks.

However, your proposed documentation omits one exclusion.

Your description of `nace_r2` includes:

- Agriculture
- Forestry and fishing
- Mining and quarrying
- Financial sector

Your proposed report explanation omitted the financial sector. Please consider this when documenting the dataset's coverage.

Also remember to preserve the original dataset and document the dataset identity and observation frequency if you proceed with your decision.

## 4. Final questions before closing Item 1

1. Does `geo` contain geographical aggregates? If so, which ones did you identify?
2. Do you intend to document all the excluded economic activities, including the financial sector?
3. What priority would **you** assign to removing the three constant columns, and why? You may also defer prioritisation until you have completed all eight checklist items.

We will preserve your final decision exactly when preparing the cleaning plan.

**Progress — Item 1/8, awaiting final clarification. No transformations performed.**

* * *

**You:**

1. yes, there are 2 aggregates [**Euro area (EA11-1999, EA12-2001, EA13-2007, EA15-2008, EA16-2009, EA17-2011, EA18-2014, EA19-2015, EA20-2023, EA21-2026)**

&#x20;     European Union - 27 countries (from 2020)]&#x20;

2. yes
3. last i guess

* * *

**ChatGPT:**

# ✅ Item 1/8 — Overall structure completed

Based on your independent inspection, I have recorded the following observations and decisions.

### Inspection summary

| Property | Your findings |
|---|---|
| Total rows | 72,527 |
| Total columns | 12 |
| Random entire rows inspected | 15 |
| Structural inconsistencies observed | None in the inspected rows |
| Quantitative measure | `OBS_VALUE` |
| Geographical aggregates | Euro area and European Union (27 countries from 2020) |
| Constant columns without blanks | `DATAFLOW`, `freq`, `nace_r2` |
| Proposed action | Remove the three constant columns |
| Documentation | Preserve information about excluded economic activities, including the financial sector |
| Priority | Last (provisional) |

Your preliminary assessment is that the dataset supports your research questions. Detailed coverage and suitability checks remain outstanding.

I will retain these observations for the final cleaning plan. You can reconsider the priority after completing all eight items.

---

# 2/8 — Type and format

**Reference — Module 5, M5.02**

## What should you investigate?

Values belonging to the same variable should have a consistent data type and format.

For example, consider these hypothetical inconsistencies:

| Expected type | Potential inconsistency |
|---|---|
| Number | Some numbers stored as text |
| Year | `2025`, `25`, `2025.0` |
| Date | Different date conventions |
| Decimal | `12.5` and `12,5` |
| Text | Unexpected leading or trailing spaces |
| Code | Inconsistent formatting |

These are examples only. You must determine whether any occur in your dataset.

## How to inspect in OpenRefine

### A. Check `OBS_VALUE`

1. Open the column dropdown.
2. Select **Facet → Numeric facet**.
3. Examine the available categories and counts.

Investigate how many values OpenRefine recognises as:

- Numeric
- Non-numeric
- Blank
- Error

If non-numeric values exist, inspect them independently to understand why.

Remember that a value looking like a number does not necessarily mean OpenRefine stores it as a number.

### B. Check `TIME_PERIOD`

Use a numeric facet and a text facet separately.

Investigate:

- Are years stored consistently?
- Are they recognised as numbers or text?
- Are all years represented using the same format?
- Are there any unexpected formats?

Consider whether the existing type is suitable for your intended analysis.

### C. Check `LAST UPDATE`

Use a text facet and inspect the displayed timestamp format.

Investigate:

- Are timestamps represented consistently?
- Are different date or time formats present?
- How does OpenRefine recognise the values?
- Does your intended analysis require date operations on this column?

### D. Check the remaining columns

Inspect the categorical and metadata columns using text facets.

- `DATAFLOW`
- `freq`
- `size_emp`
- `nace_r2`
- `indic_is`
- `unit`
- `geo`
- `OBS_FLAG`
- `CONF_STATUS`

Look for unexpected data types or inconsistent formatting.

We will investigate spelling and capitalisation separately in Item 6.

**Important:** After inspecting each column, clear active facet selections before inspecting the next one so that you are checking the complete dataset.

Do not convert or transform any values yet.

---

## Your turn

Provide your observations using the following structure.

**1. OBS_VALUE**

- Numeric count:
- Non-numeric count:
- Blank count:
- Error count:
- Formatting observations:

**2. TIME_PERIOD**

- Data type:
- Format consistency:
- Unexpected observations:

**3. LAST UPDATE**

- Data type:
- Format consistency:
- Unexpected observations:

**4. Remaining categorical columns**

- Are their data types consistent?
- Did you observe any unexpected formatting?

**5. Your assessment**

- Did you identify any type or format problems?
- How did you independently verify them?
- What action, if any, would you propose?
- What priority would you assign, if applicable?

You can defer prioritisation until the end.

**Remember:** A column being stored as text is not automatically a cleaning problem. Consider the meaning of the variable and how you intend to use it before deciding whether a transformation is necessary.

* * *

**You:**

1. &#x20;there are 1771 blanks in OBS_VALUE, otherwise all is text not numeric, so we have to also convert it to numeric
2. TIME_PERIOD is in text, not numeric
3. LAST_UPDATE, only have 1 value (15/06/26 11:00:00), which is also in text, can think to remove this column as well, it's just giving the info of last time dataset updated
4. otherwise, everything looking great, OBS_FLAG (b= 861, bu=27, d=29, u=1062, (blank)|70548) and CONF_STATUS(C = 682,(blank) = 71845)

* * *

**ChatGPT:**

# 2/8 — Type and format (Review)

You have identified a potential type issue in `OBS_VALUE` and another constant column. Let's evaluate your observations before finalising your decisions.

## 1. Review of your findings

| Column | Your observation | Your proposed action |
|---|---|---|
| `OBS_VALUE` | Stored as text, 1,771 blanks | Convert to numeric |
| `TIME_PERIOD` | Stored as text | Not decided |
| `LAST UPDATE` | One distinct timestamp, stored as text | Considering removal |
| `OBS_FLAG` | Categorical flags and blanks | Not decided |
| `CONF_STATUS` | Categorical codes and blanks | Not decided |

## 2. OBS_VALUE — Further verification needed

Your proposed conversion is understandable given your intended quantitative analysis. However, before confirming it, investigate whether all non-blank values can safely be converted.

### Independent checks

- Inspect the column using **Facet → Text facet**, or browse the values if there are too many distinct entries.
- Check whether decimal separators are consistent.
- Look for unexpected symbols, percentage signs, spaces or textual placeholders.
- Check whether the numeric facet reports any errors.

**Important distinction:** Knowing that all non-blank values are stored as text does not establish that every value is convertible to a number.

We will investigate the 1,771 blanks separately in Item 4.

## 3. TIME_PERIOD — Does it require conversion?

You identified that years are stored as text.

Consider your research questions, particularly RQ3, which involves changes over time.

Ask yourself:

- Are all years represented consistently using four digits?
- Will storing years as text interfere with your intended analysis or visualisation?
- Do you intend to treat years as chronological numerical values or categorical labels?

You should decide whether a conversion is necessary and justify that decision.

## 4. LAST UPDATE — Another constant column

You identified one distinct timestamp.

Before deciding whether to remove it, consider:

- Have you confirmed that there are no blanks?
- Does the timestamp provide useful information for reproducibility?
- If removed, where would you preserve this information?
- Does the two-digit year introduce any ambiguity that you should verify against Eurostat's metadata?

If you decide to remove it because it is constant, that decision could be documented alongside your previous structural decision. Its text representation is a separate consideration.

## 5. OBS_FLAG and CONF_STATUS

I have recorded your reported counts.

| OBS_FLAG | Count |
|---|---:|
| b | 861 |
| bu | 27 |
| d | 29 |
| u | 1,062 |
| Blank | 70,548 |

| CONF_STATUS | Count |
|---|---:|
| C | 682 |
| Blank | 71,845 |

Keep these observations for Item 4.

At this stage, avoid assuming that blank flags represent missing information or that confidential observations account for all missing measurements. You will need to investigate those relationships independently.

---

## Follow-up questions — Item 2

1. **OBS_VALUE:** Did you verify that non-blank values have consistent decimal formatting and contain no unexpected symbols? How?
2. **OBS_VALUE:** What counts does the numeric facet display for numeric, non-numeric and error values?
3. **TIME_PERIOD:** Are all years consistently formatted? Do you intend to convert them to numeric? Why?
4. **LAST UPDATE:** Have you confirmed there are no blanks? Do you intend to remove the column and preserve its timestamp in your report?
5. **Priority:** What priority would you assign to your proposed type conversions? You may defer this decision.

**Do not perform any conversions yet.** We are still inspecting the original dataset and preparing the cleaning plan.

**Progress**

- ✅ 1. Overall structure
- 🔄 2. Type and format
- ⬜ 3. Measuring conventions
- ⬜ 4. NULL values
- ⬜ 5. Multiple values in the same cell
- ⬜ 6. Spelling, wording and capitalisation
- ⬜ 7. Disambiguation
- ⬜ 8. Duplicates

* * *

**You:**

1. yes, i've verified all the non-blank values have consistent decimal formatting, i made a text facet and saw all the values

3) All the year consistently formatted, i am thinking to convert them into numerical column as well
4) remove the column, and in report say that this dataset last updated on timestamp
5) first

* * *

**ChatGPT:**

# 2/8 — Type and format (Final review)

Your inspection has clarified most of the outstanding points.

## 1. Decisions recorded so far

| Column | Your observation | Your decision | Priority |
|---|---|---|---|
| `OBS_VALUE` | Stored as text, consistent decimal formatting | Convert to numeric | First |
| `TIME_PERIOD` | Stored as text, consistently formatted years | Considering numeric conversion | First, if confirmed |
| `LAST UPDATE` | One distinct timestamp | Remove and document timestamp in report | Pending |
| Remaining columns | No formatting issues observed | — | — |

## 2. Two points requiring clarification

### OBS_VALUE

You verified decimal consistency through a text facet. However, you skipped the numeric facet counts in the previous questions.

Please check **Facet → Numeric facet** and report:

- Numeric:
- Non-numeric:
- Blank:
- Error:

This will document the original data type distribution and provide a baseline for verifying your eventual conversion.

### TIME_PERIOD

You are considering converting years to numeric. Your RQ3 involves chronological comparisons across years with unequal intervals.

Consider whether numeric representation would help you preserve those intervals in your intended visualisation.

Your decision should be based on the requirements of your analysis.

### LAST UPDATE

Your decision to remove this column and preserve the timestamp in your report is recorded.

However, please confirm that the column contains no blanks and whether you want to group its removal with the other three constant columns under your previously proposed **Last** priority.

---

## Final confirmation for Item 2

1. What are the four numeric facet counts for `OBS_VALUE`?
2. Do you confirm converting `TIME_PERIOD` to numeric? What is your justification?
3. Does `LAST UPDATE` contain zero blanks?
4. Should removing `LAST UPDATE` share the same priority as removing `DATAFLOW`, `freq` and `nace_r2`?

Once confirmed, we will proceed to **Item 3 — Measuring conventions**, which is particularly important for your project because your dataset contains multiple percentage denominators.

**No transformations should be performed yet.**

* * *

**You:**

1. No numeric value present, non-numeric = 8048 choices, error = 0, blanks = 1771
2. yes, because using numeric value, we can show the unequal time interval&#x20;
3. No
4. yes

* * *

**ChatGPT:**

# 2/8 — Type and format (Final review)

Your justification for converting `TIME_PERIOD` to numeric is reasonable. A continuous numerical axis can preserve the unequal time intervals between survey years.

However, I noticed two points requiring clarification.

## 1. OBS_VALUE — Choices versus rows

You reported:

| Category | Your observation |
|---|---:|
| Numeric | 0 |
| Non-numeric | 8,048 choices |
| Error | 0 |
| Blank | 1,771 |

Be careful with the word **choices** in OpenRefine.

- **Choices** represent distinct values in a text facet.
- **Rows** represent individual observations, including repeated values.

Therefore, 8,048 choices may represent the number of distinct textual values rather than the number of non-numeric rows.

Please independently verify this distinction. You can also determine the non-blank row count by subtracting the blank count from the total row count, provided no filters are active.

## 2. LAST UPDATE — Clarification

I previously asked whether `LAST UPDATE` contains zero blanks, and you answered **No**.

Do you mean:

- **A.** There are no blank cells.
- **B.** There are some blank cells.

This matters because one distinct timestamp does not necessarily mean every row contains that timestamp.

## 3. Your confirmed cleaning decisions

| Proposed action | Your justification | Your priority |
|---|---|---|
| Convert `OBS_VALUE` to numeric | Required for quantitative analysis | First |
| Convert `TIME_PERIOD` to numeric | Preserve unequal time intervals in visualisation | First |
| Remove `LAST UPDATE` | Preserve the dataset update timestamp in the report instead | Last |

These remain planned actions. No transformations have been performed.

---

**Please confirm only these two things:**

1. Is 8,048 the number of distinct choices or the number of non-numeric rows?
2. Does `LAST UPDATE` have no blanks (A) or some blanks (B)?

Then we will proceed to **Item 3 — Measuring conventions**.

* * *

**You:**

1. Number of distinct choices, we also have to convert this column into numerical
2. There are no blanks

* * *

**ChatGPT:**

# ✅ Item 2/8 — Type and format completed

Your observations and decisions are now recorded.

| Column | Observation | Planned action | Priority |
|---|---|---|---|
| `OBS_VALUE` | Stored as text, 8,048 distinct choices, 1,771 blanks, consistent decimal formatting | Convert to numeric | First |
| `TIME_PERIOD` | Consistently formatted years stored as text | Convert to numeric to preserve unequal time intervals | First |
| `LAST UPDATE` | One distinct timestamp, no blanks | Remove and document timestamp in report | Last |

Remember to verify the conversion results independently during the actual cleaning phase.

---

# 3/8 — Measuring conventions

## What should you investigate?

Measuring conventions concern how values are measured, expressed and interpreted.

Two values can both be percentages while representing completely different populations.

For example, consider these hypothetical measurements:

- 40% of all enterprises use AI.
- 40% of enterprises using AI use it for marketing.

Both values are percentages, but their denominators are different.

This distinction is particularly important for your project.

## How to inspect in OpenRefine

### A. Investigate measurement units

1. Open the `unit` column dropdown.
2. Select **Facet → Text facet**.
3. Examine every distinct measurement unit.

For each unit, consider:

- What population does the percentage refer to?
- What is its denominator?
- Is it directly comparable with the other units?

### B. Investigate the relationship between indicators and units

Create text facets on both `indic_is` and `unit`.

Select individual indicators and observe which measurement units remain available.

Investigate:

- Can the same indicator appear under multiple measurement units?
- Does changing the unit change the meaning of the observation?
- Could comparing observations with different denominators produce misleading conclusions?

Clear your facet selections between checks.

### C. Investigate percentage scales

Determine whether measurements are expressed consistently.

- Are percentages represented on a 0–100 scale or a 0–1 scale?
- Are different scales present?
- Are there any values outside the expected range?

Since `OBS_VALUE` is currently stored as text, you can inspect its formatting and consult Eurostat's metadata now. Leave a comprehensive numerical range check for after conversion if necessary.

### D. Assess suitability for your research questions

Review your Project-lock-in and independently identify the appropriate measurement unit for each question.

| Research question | Measurement unit selected by you | Justification |
|---|---|---|
| RQ1 — Country comparison | | |
| RQ2 — Enterprise size gap | | |
| RQ3 — Change over time | | |
| RQ4 — Barriers to adoption | | |

Consider whether the presence of multiple measurement units constitutes a data quality problem or simply reflects different legitimate measurements in the dataset.

---

## Your turn

Please answer the following:

1. How many distinct measurement units are present, and what does each represent?
2. Can the same indicator appear with different measurement units? How did you verify this?
3. Are all measurements directly comparable? Why or why not?
4. What percentage scale does the dataset use? How did you verify it?
5. Which measurement unit will you use for each of your four research questions, and why?
6. Have you identified any measuring convention problems?
7. What action, if any, do you propose, and what priority would you assign?

**Do not filter out, remove or transform any records permanently.** Temporary facet selections for inspection are fine.

### Progress

- ✅ 1. Overall structure
- ✅ 2. Type and format
- 🔄 3. Measuring conventions
- ⬜ 4. NULL values
- ⬜ 5. Multiple values in the same cell
- ⬜ 6. Spelling, wording and capitalisation
- ⬜ 7. Disambiguation
- ⬜ 8. Duplicates

* * *

**You:**

1. there are 6 distinct units are present:

&#x20;     \- percentage of enterprises(28062 rows): measure out of all surveyed buisness

&#x20;     \-  Percentage of enterprises where persons employed have access to the internet (26,185 rows):  buisnesses where worker have internet

&#x20;    \-  Percentage of the enterprises using at least one AI technologies (9,464 rows): businesses that already use AI.&#x20;

&#x20;    \-   Percentage of the enterprises using no AI technologies (4,454 rows): businesses that do not use any AI. &#x20;

&#x20;    \- Percentage of the enterprises which ever considered to use any of the AI technologies (3,945 rows): businesses that have thought about using AI. &#x20;

**&#x20;    -** Percentage of the enterprises which process data on individuals using AI technologies (417 rows): businesses that use AI to handle personal data. &#x20;



Q2: Yes, i verified it using Openrefine, when i select one indic_is, more than one unit remain active in unit facet



Q3: No. measurements from different units are not directly compareable because they are calculated from different population. for e.g: 70% if all enterprises(\~28000 rows) represent much larger number of buisness than the 40% of enterprises using atleast one AI (9500 rows), mixing them will create misleading conclusion



Q4: reference metadata confirms it's ratio(percentage)



Q5: for RQ1, RQ2 and RQ3 i'll will use percentage of enterprises, because we want to compare all the organizations which adopts AI from whole europe countries, then will measure the unit according to the sizes of organizations and then how they change with the time. For RQ4, because we need barriers of adoption, we will use Percentage of the enterprises using no AI technologies



Q6: There is no data quality problem, but i guess there is a risk of misleading results if by mistake I combine or average the records with different unit labels



Q7: Keep special attention to seperate the data by unit before aggragating or visualizing, becuase wrong seperation can produce false results of research questions

* * *

**ChatGPT:**

# 3/8 — Measuring conventions (Review)

You have correctly identified the importance of measurement denominators and independently verified that the same indicator can appear under multiple measurement units.

However, there are **two important conceptual issues** that you should reconsider.

## 1. Review of your observations

| Measurement unit | Your reported row count |
|---|---:|
| Percentage of enterprises | 28,062 |
| Enterprises where employees have internet access | 26,185 |
| Enterprises using at least one AI technology | 9,464 |
| Enterprises using no AI technologies | 4,454 |
| Enterprises that considered using AI | 3,945 |
| Enterprises processing personal data using AI | 417 |

Your explanation of the six different denominators demonstrates an understanding of their general purpose.

## 2. Important correction — Rows versus enterprises

You wrote that 70% of all enterprises (~28,000 rows) represents a much larger number of businesses than 40% of enterprises using AI (~9,500 rows).

Your concern about misleading comparisons is valid. However, the reasoning involving row counts is incorrect.

Remember our discussion in Item 1.

- **28,062 rows** represent statistical observations associated with a measurement unit.
- **9,464 rows** represent statistical observations associated with another measurement unit.
- Neither count tells you how many enterprises participated in the survey.

You cannot establish the underlying population size from these facet counts.

**Question:** Can you explain why different denominators may produce misleading comparisons without using dataset row counts as evidence?

## 3. Measurement units for research questions

| Research question | Your selection | Assessment |
|---|---|---|
| RQ1 — Country comparison | Percentage of enterprises | Consistent with your project scope |
| RQ2 — Enterprise size gap | Percentage of enterprises | Consistent with your project scope |
| RQ3 — Change over time | Percentage of enterprises | Consistent with your project scope |
| RQ4 — Barriers to adoption | Percentage of enterprises using no AI technologies | Requires reconsideration |

### RQ4 — Challenge your denominator selection

Your Project-lock-in specifies:

> Percentage of enterprises which ever considered to use any of the AI technologies (`PC_ENT_AI_EC`).

You have proposed a different denominator.

Consider these two populations:

- **Population A:** Enterprises that do not use AI.
- **Population B:** Enterprises that have considered using AI.

Ask yourself:

- Have all enterprises that do not use AI necessarily considered adopting it?
- Would enterprises that never considered AI be included in both populations?
- Which population corresponds to your original research question?
- Would changing the denominator change the interpretation of your findings?

### How to verify independently

In OpenRefine:

1. Create text facets for `indic_is` and `unit`.
2. Select a barrier indicator, such as high costs.
3. Observe which measurement units are available.
4. Repeat this for the other barrier indicators relevant to RQ4.
5. Check Eurostat's metadata for the definitions of the available denominators.
6. Compare your findings with your locked research question.

You should make the final selection and justify it.

## 4. Percentage scale

You stated that the reference metadata confirms the measurements are percentages.

That establishes the measurement convention. However, the following checks remain distinct.

- **Expected scale:** What does Eurostat's documentation specify?
- **Observed scale:** Do the actual numerical values follow that convention?

You can perform the comprehensive range validation after your planned numeric conversion. Until then, keep it documented as a pending verification.

## 5. Your proposed cleaning action

You identified a risk of misleading results when combining observations with different denominators.

Your proposed action is to separate observations by measurement unit before aggregation or visualisation.

There is an important distinction here between a data quality defect and an analytical precaution. Multiple legitimate measurement units can coexist in a correctly structured dataset.

You should decide whether this precaution belongs in your cleaning plan or in your documented data preparation methodology.

---

## Final follow-up questions — Item 3

1. Why are percentages with different denominators potentially misleading to compare, independently of their row counts?
2. After checking the available units and your Project-lock-in, which denominator will you select for RQ4, and why?
3. Does your metadata confirm that percentages are expressed on a 0–100 scale?
4. Will you include measurement-unit separation in your cleaning plan or document it as a data preparation precaution?
5. If you include it in your cleaning plan, what priority will you assign?

**Progress**

- ✅ 1. Overall structure
- ✅ 2. Type and format
- 🔄 3. Measuring conventions
- ⬜ 4. NULL values
- ⬜ 5. Multiple values in the same cell
- ⬜ 6. Spelling, wording and capitalisation
- ⬜ 7. Disambiguation
- ⬜ 8. Duplicates

No transformations are required at this stage.

* * *

**You:**

Q1: because their percentages are calculated from different base population
Q2: i would go with the Percentage of the enterprises which ever considered to use any of the AI technologies unit, because it will correctly tell me what are the real obtacles that these organizations are facing
Q3: yes in the reference metadata "Eurostat computes ratios (percentages)."
Q4: Document it as a data preparation precaustion.
Q5: no cleaning action so no priority needed

* * *

**ChatGPT:**

# ✅ Item 3/8 — Measuring conventions completed

Your measurement-unit decisions are now recorded.

| Research question | Selected measurement unit |
|---|---|
| RQ1 — Country comparison | Percentage of enterprises |
| RQ2 — Enterprise size gap | Percentage of enterprises |
| RQ3 — Change over time | Percentage of enterprises |
| RQ4 — Barriers to adoption | Percentage of enterprises which ever considered to use any of the AI technologies |

Two qualifications to remember:

- **RQ4:** Your selected denominator aligns with your project scope. The responses describe reported obstacles among enterprises that considered AI. They cannot establish the actual causes of non-adoption.
- **Percentage scale:** Your metadata confirms that Eurostat computes percentages. Verification that all observed values fall within 0–100 remains pending until numeric conversion.

**Your decision:** Document measurement-unit separation as a data preparation precaution. No cleaning action or priority assigned.

---

# 4/8 — NULL values

## What should you investigate?

Module 5 requires you to investigate whether missing values are represented consistently and determine how they should be handled.

A missing value can have several possible explanations:

- Information was unavailable.
- Information was confidential.
- A measurement was not applicable.
- Information was not collected.
- A value was genuinely missing.

These are possibilities to investigate, not findings about your dataset.

## Your existing observations

You previously reported the following counts.

| Column | Blank cells |
|---|---:|
| `OBS_VALUE` | 1,771 |
| `OBS_FLAG` | 70,548 |
| `CONF_STATUS` | 71,845 |

You also reported 682 observations marked `C` in `CONF_STATUS`.

We now need to investigate the relationship between these columns.

## A. Investigate missing measurements

In OpenRefine:

1. Clear all existing filters and facet selections.
2. Open `OBS_VALUE` → **Facet → Customized facets → Facet by blank**.
3. Select `true`.
4. Create text facets for `CONF_STATUS` and `OBS_FLAG`.
5. Examine their distributions within the selected blank observations.

Investigate:

- How many blank measurements have a confidentiality status?
- How many have no confidentiality status?
- Are any observation flags associated with blank measurements?

Do not assume that confidentiality explains every missing measurement.

## B. Perform the reverse check

1. Clear all selections.
2. Select `C` in the `CONF_STATUS` facet.
3. Examine the blank facet for `OBS_VALUE`.

Determine whether every confidential observation has a blank measurement.

This independently checks the relationship from the opposite direction.

## C. Investigate blank metadata fields

Consult Eurostat's documentation to establish what blank values mean in:

- `OBS_FLAG`
- `CONF_STATUS`

Consider whether an empty metadata field necessarily represents missing information.

A blank measurement and a blank status field may have completely different meanings.

## D. Investigate alternative missing-value representations

Inspect your columns for possible alternative representations of missing information, such as:

- `N/A`
- `NA`
- `:`
- `-`
- `NULL`
- Whitespace-only cells

These are examples of possible representations. Verify whether any actually exist.

Also distinguish genuine numerical zero from missing information.

## E. Assess the impact on your research questions

Using temporary facets, investigate whether blank measurements occur within the combinations of indicators, units, years, geographical entities and enterprise sizes required by your four research questions.

A dataset-wide missing-value count alone cannot establish the impact on your analysis.

| Research question | Blank measurements within required scope | Potential impact |
|---|---|---|
| RQ1 | Your inspection | Your assessment |
| RQ2 | Your inspection | Your assessment |
| RQ3 | Your inspection | Your assessment |
| RQ4 | Your inspection | Your assessment |

Also remember that an entirely absent observation will not appear in a blank-cell facet. Coverage requires a separate check against the combinations you expect.

---

## Your turn

Please answer the following questions after your inspection.

1. How many of the 1,771 blank `OBS_VALUE` cells have `CONF_STATUS = C`?
2. How many have a blank `CONF_STATUS`?
3. Which `OBS_FLAG` values occur alongside blank measurements, and in what counts?
4. Are all confidential observations associated with blank measurements?
5. What do blank `OBS_FLAG` and `CONF_STATUS` fields mean according to the documentation?
6. Did you identify alternative representations of missing values or blanks in other columns?
7. Do missing measurements affect any of your four research questions?
8. How do you propose handling the different types of missing values, and why?
9. What priority would you assign to any necessary cleaning action?

You may answer in parts if needed.

**Do not replace, delete or impute any values during this inspection.** Your Project-lock-in also explicitly requires that confidential observations must never be reconstructed.

### Progress

- ✅ 1. Overall structure
- ✅ 2. Type and format
- ✅ 3. Measuring conventions
- 🔄 4. NULL values
- ⬜ 5. Multiple values in the same cell
- ⬜ 6. Spelling, wording and capitalisation
- ⬜ 7. Disambiguation
- ⬜ 8. Duplicates

* * *

**You:**

Q1: CONF_STATUS = c (682 have c) 
Q2: (blanks 1089)
Q3: (bu 27) , (tu 1062), (blank 682)
Q4: yes, all are blanks
Q5: it means that "confidentiality restriction applies"
Q6: there is a zero problem on OBS_VALUE, because it's in text, so there are seperate value 0 and 0.00, but it will be fixed once we convert this into numeric
Q7:**from total 72,527 rows, only 1,771 have missing values across 14 countries and all four years (2021–2025).** These missing values are of  Montenegro, Bosnia and Herzegovina, and Germany, leaving certain country-year and enterprise-size combinations incomplete for **RQ1–RQ3**.  all 8 barrier indicators have missing rows  meaning those specific countries and years must be excluded or noted during analysis.
Q8: keep them blank as they are now, no need to guess OBS_VALUE of rows with CONF_STATUS = C rows, filter out blank OBS_VALUE rows .
Q9: Priority is high to clean this datasets

* * *

**ChatGPT:**

# 4/8 — NULL values (Review)

You have investigated the relationship between missing measurements and confidentiality. However, several observations need clarification before we complete this checklist item, particularly the impact on your research questions.

## 1. Missing measurement distribution

Based on your independent inspection:

| Condition | Your reported count |
|---|---:|
| Total blank `OBS_VALUE` | 1,771 |
| Blank `OBS_VALUE` with `CONF_STATUS = C` | 682 |
| Blank `OBS_VALUE` with blank `CONF_STATUS` | 1,089 |

You also independently verified that every observation marked confidential has a blank measurement.

This is useful evidence for your cleaning report.

## 2. OBS_FLAG — Inconsistency requiring verification

You previously reported `u`, but your latest observation mentions `tu`.

| Flag | Earlier observation | Latest observation |
|---|---:|---:|
| `bu` | 27 | 27 |
| `u` | 1,062 | — |
| `tu` | — | 1,062 |
| Blank | 70,548 | 682 |

Please verify whether `tu` is a typing mistake or an actual flag in the dataset.

Also, investigate whether the 682 blank observation flags correspond to the same 682 confidential observations. Matching counts alone cannot establish that relationship.

## 3. Meaning of blank metadata fields

Your answer to Q5 was:

> Confidentiality restriction applies.

This appears to explain the meaning of `C`. However, my question concerned the meaning of **blank** metadata fields.

Please independently investigate:

- What does a blank `CONF_STATUS` mean?
- What does a blank `OBS_FLAG` mean?
- Does Eurostat explicitly document these meanings?

If you cannot find an explicit definition, acknowledge that limitation rather than assuming one.

## 4. Zero versus missing values

You identified two textual representations:

- `0`
- `0.00`

This is a relevant observation.

Consider whether these represent different numerical measurements or different textual formats of the same measurement.

Since you already intend to convert `OBS_VALUE` to numeric, you can verify the result during the cleaning phase.

Also consider which checklist item this observation belongs to:

- Type and format
- NULL values

Keep genuine zero measurements distinct from missing observations.

## 5. Impact on research questions — Important challenge

Your current conclusion about research-question coverage is insufficiently supported.

You reported missing measurements across 14 countries and all four survey years. However, you specifically mentioned only Montenegro, Bosnia and Herzegovina, and Germany.

There are three issues to investigate.

### A. Geographical scope

Your project focuses on EU member states and the published EU-27 aggregate.

Check whether every country containing missing values belongs to your intended analytical scope.

### B. Research-question-specific missingness

A missing measurement somewhere in an indicator does not automatically mean that your research question is affected.

Temporarily apply the exact selections from your Project-lock-in.

| Selection | RQ1 | RQ2 | RQ3 | RQ4 |
|---|---|---|---|---|
| Geography | EU member states | EU member states | EU-27 aggregate | EU-27 aggregate |
| Year | 2025 | 2025 | 2021, 2023, 2024, 2025 | 2025 |
| Size | 10+ | Small, medium, large | Small, medium, large | Small, medium, large |
| Indicator | Overall AI adoption | Overall AI adoption | Overall AI adoption | Eight selected barriers |
| Unit | Percentage of enterprises | Percentage of enterprises | Percentage of enterprises | Percentage of enterprises that considered AI |

For each selection, independently check the total observations and blank measurements.

These are the **expected combinations from your Project-lock-in**, not verified results.

| Research question | Expected combinations | Actual rows | Blank measurements |
|---|---:|---:|---:|
| RQ1 | 27 | To verify | To verify |
| RQ2 | 81 | To verify | To verify |
| RQ3 | 12 | To verify | To verify |
| RQ4 | 24 | To verify | To verify |

Matching the expected count alone does not establish complete coverage. You will also need to check missing combinations and repeated keys.

### C. Eight barrier indicators

You stated that all eight barrier indicators contain missing observations.

Consider whether those missing measurements occur specifically within your selected EU-27 aggregate, year, size classes and denominator.

Until you verify this, the conclusion that countries or years must be excluded is premature.

## 6. Your proposed cleaning decision

I have recorded your current proposal.

| Decision | Your proposal |
|---|---|
| Missing measurements | Preserve blank values |
| Confidential measurements | Do not estimate or reconstruct |
| Analytical treatment | Filter out blank measurements |
| Priority | High |

One clarification is necessary. Do you intend to retain these observations in the cleaned master dataset and temporarily exclude them from specific calculations, or permanently remove them from the cleaned dataset?

These approaches have different implications for reproducibility and documenting missingness. The decision remains yours.

---

# Follow-up questions — Item 4

1. Is the correct flag `u` or `tu`?
2. Do all 682 confidential observations have blank `OBS_FLAG` values?
3. What do blank `OBS_FLAG` and blank `CONF_STATUS` mean according to the documentation?
4. Would you classify `0` and `0.00` as a type and format issue or a missing-value issue?
5. What are the actual row counts and blank measurement counts for each of the four research-question selections in the table above?
6. Will you retain missing observations in the cleaned master dataset or permanently remove them? Why?

Your **High** priority is recorded. You do not need to assign it again.

**Progress**

- ✅ 1. Overall structure
- ✅ 2. Type and format
- ✅ 3. Measuring conventions
- 🔄 4. NULL values — verification pending
- ⬜ 5. Multiple values in the same cell
- ⬜ 6. Spelling, wording and capitalisation
- ⬜ 7. Disambiguation
- ⬜ 8. Duplicates

* * *

**You:**

Q1 and Q3: it's a typo, in Eurostat SDMX, u means "low reliability" and b means "break in time series", so bu is break + low reliability &#x20;

Q2: yes

Q4: Type-format issue

Q5: there are no blanks in the data we needed for visualization



Q6: we will keep them in master dataset, but we will remove them from the data we will use for  visualization

|   |
| - |

* * *

**ChatGPT:**

# ✅ Item 4/8 — NULL values completed

Your follow-up inspection has clarified the relationship between missing measurements and confidentiality, as well as your intended treatment of missing values.

## 1. Verified observations

Based on your independent checks:

| Observation | Count |
|---|---:|
| Total blank `OBS_VALUE` | 1,771 |
| Confidential observations (`C`) | 682 |
| Blank measurements without `CONF_STATUS` | 1,089 |
| Blank measurements with `u` | 1,062 |
| Blank measurements with `bu` | 27 |
| Blank measurements with blank `OBS_FLAG` | 682 |

You also confirmed that all 682 confidential observations have blank measurements and blank observation flags.

## 2. Impact on research questions

You reported that there are **no blank measurements within the data required for your visualisations**.

This addresses your earlier concern about missing measurements affecting your research questions.

However, keep two limitations in mind:

- An entirely absent country–year–size combination cannot be detected through a blank facet.
- The exact row counts for each research question remain undocumented.

We will revisit coverage and uniqueness during Item 8.

The explicit meanings of blank `OBS_FLAG` and `CONF_STATUS` also remain unverified. Avoid assigning them a meaning in your report without supporting documentation.

## 3. Your cleaning decisions

| Aspect | Your decision |
|---|---|
| Master dataset | Retain missing observations |
| Visualisation datasets | Filter out blank measurements |
| Confidential observations | Preserve confidentiality and avoid reconstruction |
| `0` and `0.00` | Address through Type and format |
| Priority | High |

These decisions are recorded for your final cleaning plan.

---

# 5/8 — Multiple values in the same cell

## What should you investigate?

Each cell should contain a single meaningful value for its variable.

Consider these hypothetical examples.

| Cell content | Possible interpretation |
|---|---|
| `Italy, France, Germany` | Multiple geographical values |
| `2021; 2023; 2024` | Multiple years |
| `10–49 persons employed` | One enterprise-size category |
| `Research and development` | One descriptive category |

**The presence of punctuation or multiple words does not automatically indicate a cleaning problem.**

You need to investigate the meaning of the cell.

## A. Inspect categorical columns

Use **Facet → Text facet** to inspect the distinct values of:

- `size_emp`
- `nace_r2`
- `indic_is`
- `unit`
- `geo`
- `OBS_FLAG`
- `CONF_STATUS`

Look for possible separators such as commas, semicolons, slashes, vertical bars and line breaks.

You can also use **Text filter** to search for particular separators without modifying the dataset.

## B. Investigate complex category labels

Pay particular attention to:

- Enterprise-size ranges.
- Geographical aggregate labels.
- Economic activity descriptions.
- Indicators describing several AI technologies or purposes.

For each potentially complex value, ask yourself:

- Does it represent one officially defined category?
- Does it contain multiple independent observations?
- Would separating it preserve or change its original meaning?

Verify uncertain cases against Eurostat's category definitions.

## C. Investigate combined observation flags

You previously identified `bu`, which represents two conditions.

Consider the following:

- Does Eurostat recognise this combination as a valid flag representation?
- Does your intended analysis require the two conditions to be examined independently?
- Would separating them introduce any risk of losing information or duplicating observations?

You should determine whether any transformation is necessary.

## D. Inspect measurement and time columns

Review your existing observations for:

- `OBS_VALUE`
- `TIME_PERIOD`
- `LAST UPDATE`

Consider whether any cell contains multiple independent measurements, years or timestamps.

A timestamp containing both a date and a time can still represent one meaningful timestamp.

---

## Your turn

Please answer the following questions.

1. Did you identify cells containing multiple independent values? Which columns did you inspect?
2. Did you find commas, semicolons or other separators? What do they represent?
3. Do the enterprise-size ranges represent single categories or multiple independent values?
4. How would you classify the geographical aggregate labels?
5. How would you handle the combined `bu` flag, and why?
6. Did you identify multiple measurements or years within individual cells?
7. Do you consider any cleaning action necessary for this checklist item? If yes, what action and priority would you propose?

There is no requirement to identify a problem if your inspection does not reveal one.

### Progress

- ✅ 1. Overall structure
- ✅ 2. Type and format
- ✅ 3. Measuring conventions
- ✅ 4. NULL values
- 🔄 5. Multiple values in the same cell
- ⬜ 6. Spelling, wording and capitalisation
- ⬜ 7. Disambiguation
- ⬜ 8. Duplicates

**Continue inspecting without modifying the original dataset.**

* * *

**You:**

Q1: every cell represent single category, 
I checked `size_emp`, `nace_r2`, `indic_is`, `unit`, `geo`, `OBS_FLAG`, `CONF_STATUS`, `OBS_VALUE`, `TIME_PERIOD`, and `LAST UPDATE`.
Q2: commas, colons, hyphens, slashes, and parentheses appear, but none separate multiple independent values.
Q3: Each range in this dataset is official Eurostat enterprise size class (small, medium and large enterprises), it's showing category
Q4:  Labels such as European Union - 27 countries (from 2020) represent one official Eurostat statistical aggregate calculated across the 27 member state, not a list of separate country records stored in one cell.
Q5: Eurostat officially recognizes bu as a valid combined SDMX observation status code (break in time series + low reliability). Research questions not require analyzing observation flags separately  
Q6: no OBS_VALUE contains only single numeric value
Q7: no cleaning needed

* * *

**ChatGPT:**

# ✅ Item 5/8 — Multiple values in the same cell completed

Your inspection addresses the purpose of this checklist item.

| Check | Your observation |
|---|---|
| Columns inspected | 10 columns |
| Separators identified | Commas, colons, hyphens, slashes and parentheses |
| Enterprise-size ranges | Single official statistical categories |
| Geographical aggregates | Single statistical aggregates |
| Combined `bu` flag | Recognised combined status, no separate analysis required |
| Multiple independent measurements | None identified |
| Cleaning action | None |
| Priority | Not applicable |

Two minor qualifications for your documentation:

- Your dataset contains additional enterprise-size categories beyond small, medium and large, including overlapping totals.
- Since `OBS_VALUE` is currently stored as text and contains blanks, describe your finding as **each non-blank cell represents a single numerical measurement**.

Your decision that no cleaning is necessary for this checklist item is recorded.

---

# 6/8 — Spelling, wording and capitalisation

## What should you investigate?

Investigate whether the same category or concept appears under different textual representations.

For example, consider these hypothetical inconsistencies.

| Value A | Value B | Potential issue |
|---|---|---|
| Germany | germany | Capitalisation |
| Enterprises | Enterprizes | Spelling |
| Artificial intelligence | Artificial Intelligence | Capitalisation |
| Italy | `Italy ` | Trailing whitespace |
| Small enterprises | Small businesses | Wording |

Different wording does not automatically establish that two categories have the same meaning.

## A. Inspect distinct textual values

Use **Facet → Text facet** on the following columns:

- `size_emp`
- `nace_r2`
- `indic_is`
- `unit`
- `geo`
- `OBS_FLAG`
- `CONF_STATUS`

Sort the facet choices alphabetically where practical.

Look for:

- Inconsistent capitalisation.
- Spelling variations.
- Different abbreviations for the same concept.
- Leading or trailing whitespace.
- Inconsistent punctuation.
- Repeated or unnecessary spaces.

## B. Use OpenRefine clustering for inspection

OpenRefine's clustering functionality can help identify similar textual values that are difficult to spot manually.

For example, investigate `geo`, `indic_is` and `unit`.

1. Open the column dropdown.
2. Select **Edit cells → Cluster and edit**.
3. Choose **Key collision**.
4. Select **Fingerprint** as the keying function.
5. Inspect any suggested clusters.
6. Close the window without merging anything.

You may also investigate other clustering methods if necessary.

**Do not click Merge.** We are still preparing the cleaning plan.

Remember that clustering identifies textual similarity. It cannot establish semantic equivalence independently.

## C. Verify suspicious variations

If you identify similar labels, compare them against Eurostat's official definitions.

Pay particular attention to indicators and measurement units because a small wording difference could represent a different statistical concept or denominator.

Also consider whether long official labels are genuinely inconsistent or simply inconvenient for visualisation. Shortening a label for presentation is a separate decision from correcting a spelling error.

## Your turn

Please answer the following questions:

1. Which columns did you inspect for spelling, wording and capitalisation inconsistencies?
2. Did you identify any spelling mistakes or inconsistent capitalisation?
3. Did you identify leading, trailing or unnecessary whitespace?
4. Did you identify different textual representations of the same category?
5. Did OpenRefine clustering suggest any potential matches? If so, how did you verify whether they represent the same concept?
6. Do you consider any cleaning action necessary? If yes, what action and priority would you propose?

You only need to provide your observations and summaries of checks.

### Progress

- ✅ 1. Overall structure
- ✅ 2. Type and format
- ✅ 3. Measuring conventions
- ✅ 4. NULL values
- ✅ 5. Multiple values in the same cell
- 🔄 6. Spelling, wording and capitalisation
- ⬜ 7. Disambiguation
- ⬜ 8. Duplicates

**Continue inspecting without modifying the dataset.**

* * *

**You:**

Q1: all the columns
Q2: No spelling mistakes
Q3: no leading and trailing and no unnecessary whitespace
Q4: No
Q5: 0 clusters, there are some categories which are looking same but they are very different
Q6: no cleaning seem necessary

* * *

**ChatGPT:**

# ✅ Item 6/8 — Spelling, wording and capitalisation completed

Based on your independent inspection:

| Check | Your observation |
|---|---|
| Columns inspected | All columns |
| Spelling mistakes | None identified |
| Unnecessary whitespace | None identified |
| Alternative representations of the same category | None identified |
| OpenRefine clustering | 0 clusters |
| Similar-looking categories | Distinct meanings |
| Cleaning action | None |
| Priority | Not applicable |

One small qualification for your report. Zero suggested clusters means that the clustering method you used detected no matches. Your manual inspection provides additional evidence supporting your decision.

You did not explicitly confirm whether capitalisation was consistent. Please confirm this alongside your next answers.

---

# 7/8 — Disambiguation

## What should you investigate?

Disambiguation involves determining whether similar or identical labels refer to the same entity or to different entities.

Consider these hypothetical examples.

| Value A | Value B | Question |
|---|---|---|
| UK | United Kingdom | Do they represent the same country? |
| Georgia | Georgia | Does the label refer to a country or a US state? |
| AI adoption | AI consideration | Do they measure the same concept? |

The objective is to ensure that you understand what each category represents before making comparisons.

## A. Investigate geographical entities

Using a text facet on `geo`, investigate:

- Are any geographical entities represented under multiple names?
- Could any country names be confused with other entities?
- Are individual countries distinguishable from statistical aggregates?
- Could geographical aggregates overlap with individual countries in your analysis?

## B. Investigate enterprise-size categories

You previously identified eight enterprise-size categories.

Examine them carefully, particularly:

- 10 persons employed or more
- From 10 to 249 persons employed
- From 10 to 49 persons employed
- From 50 to 249 persons employed
- 250 persons employed or more

Consider:

- Are these mutually exclusive categories?
- Do some categories contain enterprises already represented in other categories?
- Could combining them introduce double counting?
- Are overlapping categories necessarily a data quality problem?

Verify their definitions against your project scope and Eurostat's documentation.

## C. Investigate similar indicators

You previously mentioned that some categories look similar but have different meanings.

This is particularly relevant to disambiguation.

Use the `indic_is` text facet and investigate whether similar indicators distinguish between:

- Using AI and considering AI.
- AI technologies and business purposes.
- Different reasons for non-adoption.
- Individual technologies and overall AI adoption.

Determine whether their meanings are sufficiently distinguishable.

## D. Investigate measurement units

Revisit your findings from Item 3.

Consider whether an indicator's meaning can be fully understood without knowing its measurement denominator.

Use simultaneous text facets on `indic_is` and `unit` to independently verify your understanding.

## E. Assess whether cleaning is necessary

Distinguish between two possibilities:

- An ambiguous label that requires clarification or correction.
- A legitimate statistical category that requires careful selection during analysis.

You should determine which, if either, applies to your dataset.

---

## Your turn

1. **Previous item:** Did you identify any inconsistent capitalisation?
2. Did you identify any ambiguous geographical names or multiple names referring to the same geographical entity?
3. Which enterprise-size categories overlap, and how could that affect your analysis?
4. Which similar-looking indicators have different meanings? How did you verify the distinction?
5. Does an indicator's interpretation depend on its measurement unit?
6. Did you identify any genuinely ambiguous values requiring clarification or modification?
7. Do you propose any cleaning action or analytical precaution? What priority would you assign if cleaning is necessary?

### Progress

- ✅ 1. Overall structure
- ✅ 2. Type and format
- ✅ 3. Measuring conventions
- ✅ 4. NULL values
- ✅ 5. Multiple values in the same cell
- ✅ 6. Spelling, wording and capitalisation
- 🔄 7. Disambiguation
- ⬜ 8. Duplicates

After completing disambiguation and duplicates, we will organise your verified findings and decisions into the official cleaning plan template.

* * *

**You:**

Q1: no
Q2: no
Q3: there are some categories like, 10 persons employed or more contain all three sizes (From 10 to 49, 50 to 249 and 250 +). This is eurostat reporting hierarchy, not a data error. Summing overlaping categories would cause double counting so during visualization  have to be careful
Q4: at least one, at least 2, at least 3, some indicators look structurally identical except for the final clause. i verified it by comparing full text strings
Q5: Yes, completely An indicator in indic_is describes what is being measured,  while unit defines *who* the percentage applies to.   
Q6: No all labels in all columns are clearly defined
Q7: no data-cleaning modification is necessary

* * *

**ChatGPT:**

# ✅ Item 7/8 — Disambiguation completed

Your inspection demonstrates a clear distinction between overlapping statistical categories and genuine ambiguity.

| Check | Your observation |
|---|---|
| Inconsistent capitalisation (Item 6) | None identified |
| Ambiguous geographical names | None identified |
| Enterprise-size categories | Overlapping categories exist because of Eurostat's reporting hierarchy |
| Similar indicators | Different meanings verified by comparing full text strings |
| Measurement units | Define the population to which the percentage applies |
| Ambiguous labels | None identified |
| Cleaning action | None |
| Priority | Not applicable |

**Analytical precaution:** Avoid combining overlapping enterprise-size categories in ways that introduce double counting.

One additional consideration is that percentages generally cannot be summed or averaged across enterprise-size categories to reconstruct an overall percentage without appropriate denominators or weights.

---

# 8/8 — Duplicates

## What should you investigate?

This is the final checklist item.

Your objective is to determine whether multiple records represent the same statistical observation unnecessarily.

There are two types of potential duplication worth investigating.

| Type | Meaning |
|---|---|
| Exact duplicates | Every column contains identical values across two or more rows. |
| Duplicate observation keys | Multiple rows share the same identifying dimensions, potentially with different measurements or flags. |

A repeated percentage, country, year or indicator alone does not establish duplication.

## A. Identify the observation key

An observation key is a combination of columns that should uniquely identify a statistical observation.

Your Project-lock-in specifies the following dimensions for uniqueness verification.

| Column | Dimension |
|---|---|
| `freq` | Frequency |
| `size_emp` | Enterprise size |
| `nace_r2` | Economic activity |
| `indic_is` | Indicator |
| `unit` | Measurement unit |
| `geo` | Geographical entity |
| `TIME_PERIOD` | Reference year |

Before proceeding, independently consider why `OBS_VALUE`, `OBS_FLAG` and `CONF_STATUS` are excluded from this proposed key.

## B. Check for duplicate observation keys

OpenRefine's duplicate facet on an individual column is insufficient for this particular check because your observation key consists of multiple columns.

Since you requested no code and want to preserve the original dataset, one possible verification method is to use a spreadsheet pivot table on a separate copy of the original file.

### Code-free verification method

1. Open a separate copy of the original dataset in Excel or LibreOffice Calc.
2. Select the complete dataset.
3. Create a pivot table.
4. Add all seven identifying dimensions to the **Rows** section.
5. Add `freq` to the **Values** section and select **Count**.
6. Disable subtotals and grand totals to avoid confusing group totals with repeated observations.
7. Investigate whether any complete seven-dimension combination has a count greater than one.

You previously confirmed that `freq` contains no blanks, making it suitable for counting records.

Alternatively, you can perform this check entirely within OpenRefine using a temporary composite key on a separate project copy. That approach requires an expression, which I will only provide if you explicitly request it.

## C. Investigate potential duplicates

If you identify repeated observation keys, compare their remaining columns.

Ask yourself:

- Are their measurement values identical?
- Are their observation flags identical?
- Are their confidentiality statuses identical?
- Is there another dimension that explains the repetition?
- Could the repetition represent a legitimate distinction?

Do not remove anything simply because a key appears more than once.

If every complete observation key is unique, that also rules out exact full-row duplicates.

## D. Verify research-question coverage

This is also an opportunity to complete the outstanding coverage verification from Item 4.

Apply temporary filters corresponding to your Project-lock-in.

| Research question | Expected combinations | Actual rows | Unique keys | Missing combinations |
|---|---:|---:|---:|---:|
| RQ1 — Country comparison | 27 | — | — | — |
| RQ2 — Enterprise size gap | 81 | — | — | — |
| RQ3 — Change over time | 12 | — | — | — |
| RQ4 — Adoption barriers | 24 | — | — | — |

These expected counts come from your project design.

Remember that matching row counts alone cannot establish complete coverage. A duplicate observation could compensate numerically for an absent observation. Compare the actual combinations against the expected countries, years, sizes and indicators.

You have already reported that these selections contain no blank measurements.

---

## Your turn — Final checklist item

1. Which columns do you consider necessary to uniquely identify an observation, and why?
2. Why should `OBS_VALUE` and the status columns be excluded from the observation key?
3. Which method did you use to investigate duplicates?
4. How many unique observation keys did you identify across the original 72,527 rows?
5. Did you identify any repeated observation keys or exact duplicates?
6. What are the actual coverage results for each of your four research questions?
7. Do you consider any duplicate-related cleaning action necessary? If yes, what action and priority would you propose?

You may answer in parts if necessary.

### Progress

- ✅ 1. Overall structure
- ✅ 2. Type and format
- ✅ 3. Measuring conventions
- ✅ 4. NULL values
- ✅ 5. Multiple values in the same cell
- ✅ 6. Spelling, wording and capitalisation
- ✅ 7. Disambiguation
- 🔄 8. Duplicates

Once you complete this inspection, we will organise your findings into the official **Exercise 4 cleaning plan**, preserving your observations, proposed actions and priorities.

| Problem | Task (checklist item) | Priority |
|---|---|---|
| Your verified findings | Official checklist terminology | Your assigned priorities |

We will also separately document your inspection methodology, 15 random entire-row checks, research-question suitability and analytical precautions, without inventing additional cleaning problems.

* * *

**You:**

Q1: The 7 structural dimension columns: freq, size_emo, nace_r2, indic_is, unit, geo, and TIME_PERIOD.  
Q2: OBS_VALUE, OBS_FLAGE, and CONF_STATUS  are measured attributes/outcomes of an observation, not its identifying dimensions.  

Q3: I made temp_composite_key using the 7 main dimensions, then delete it after checking it using duplicate facet

Q4:all unique records

Q5: no

Q6: because all are unique records so the actual coverage is same as before

Q7: no duplicate cleaning needed

* * *

**ChatGPT:**

# ✅ Item 8/8 — Duplicates completed

Your approach to identifying duplicates is appropriate for a multidimensional statistical dataset.

| Check | Your observation |
|---|---|
| Observation key | `freq`, `size_emp`, `nace_r2`, `indic_is`, `unit`, `geo`, `TIME_PERIOD` |
| Verification method | Temporary composite key and OpenRefine duplicate facet |
| Total records | 72,527 |
| Unique observation keys | All 72,527 records reported as unique |
| Duplicate observations | None identified |
| Cleaning action | None |
| Priority | Not applicable |

I have corrected the column-name typos `size_emo` and `OBS_FLAGE` in the documentation.

Since you created and subsequently deleted a temporary column, remember to document that verification procedure in your cleaning log.

## One remaining issue — Research-question coverage

Your answer to Q6 needs reconsideration.

**Uniqueness does not guarantee completeness.**

For example, suppose a dataset should contain observations for 27 countries but contains only 26. Every observation could still be unique.

You have independently verified two things:

- No duplicate observation keys.
- No blank measurements in your intended visualisation selections.

You still need to verify that every expected combination exists.

---

# Exercise 4 — Cleaning plan

All eight checklist items have now been inspected. Based on your reported observations and decisions, we can organise your preliminary cleaning plan using the official template.

## 1. Cleaning plan (before changing anything)

### What I looked at

I inspected Eurostat's *Artificial intelligence by size class of enterprise* dataset (`isoc_eb_ai`) using OpenRefine. The original dataset contained 72,527 rows and 12 columns. I examined the column structure, data types, measurement units, missing values, categorical labels and potential duplicates. I also randomly inspected 15 entire rows and observed no structural inconsistencies.

Each row represents a statistical observation identified by frequency, enterprise size, economic activity, indicator, measurement unit, geographical entity and reference year. I verified uniqueness using a temporary composite key and OpenRefine's duplicate facet.

The dataset contains the variables required for my four research questions. I identified no blank measurements within the selections intended for visualisation. Verification of complete coverage across all required combinations remains pending.

### Official cleaning plan table

| Problem | Task (checklist item) | Priority |
|---|---|---|
| `OBS_VALUE` is stored as text instead of numeric values. Different textual representations of zero (`0` and `0.00`) are present. Convert non-blank measurements to numeric values. | Type and format | First |
| `TIME_PERIOD` is stored as text. Convert it to numeric values to support chronological visualisation with unequal time intervals. | Type and format | First |
| `OBS_VALUE` contains 1,771 blank measurements, including 682 confidential observations. Preserve missing measurements in the master dataset, avoid reconstructing confidential values and filter blank measurements from visualisation datasets. | NULL values | High |
| `DATAFLOW`, `freq`, `nace_r2` and `LAST UPDATE` each contain one distinct value without blanks. Remove these constant columns while documenting the dataset identity, frequency, economic activity coverage and update timestamp. | Overall structure | Last |

The priorities above are the ones you assigned.

## 2. Checklist items requiring no cleaning action

These findings can be included in your inspection description without creating unnecessary problems in the cleaning plan.

| Checklist item | Your finding |
|---|---|
| Measuring conventions | Six legitimate measurement units exist. Separate observations by the appropriate denominator during data preparation. |
| Multiple values in the same cell | No independent multiple values requiring separation were identified. |
| Spelling, wording and capitalisation | No inconsistencies were identified through manual inspection and clustering. |
| Disambiguation | Labels were sufficiently distinguishable. Overlapping enterprise-size categories require careful analytical selection. |
| Duplicates | No duplicate observation keys were identified. |

## 3. Outstanding verification

Before finalising your cleaning plan, independently complete this table.

| Research question | Expected combinations | Actual rows | Blank measurements |
|---|---:|---:|---:|
| RQ1 — Country comparison | 27 | Pending | 0 reported |
| RQ2 — Enterprise size gap | 81 | Pending | 0 reported |
| RQ3 — Change over time | 12 | Pending | 0 reported |
| RQ4 — Adoption barriers | 24 | Pending | 0 reported |

Also confirm that the actual combinations match the intended categories, countries and years.

Your numerical range validation remains scheduled for after numeric conversion.

---

## Final progress

| Checklist item | Inspection status |
|---|---|
| 1. Overall structure | ✅ Completed |
| 2. Type and format | ✅ Completed |
| 3. Measuring conventions | ✅ Completed |
| 4. NULL values | ✅ Completed |
| 5. Multiple values in the same cell | ✅ Completed |
| 6. Spelling, wording and capitalisation | ✅ Completed |
| 7. Disambiguation | ✅ Completed |
| 8. Duplicates | ✅ Completed |

**Eight out of eight checklist items inspected. Four proposed cleaning actions recorded.**

Please provide the actual row counts for RQ1–RQ4 after independently checking them. Once those are verified, we can finalise the cleaning plan before you begin the actual cleaning phase.

* * *

**You:**

27
81
12
24

these are actual row counts for RQ1 to RQ4 respectively

* * *

**ChatGPT:**

# ✅ Exercise 4 — Cleaning plan finalised

Your actual row counts match the expected counts for all four research questions.

## 1. Research-question coverage

| Research question | Expected rows | Actual rows | Blank measurements | Count check |
|---|---:|---:|---:|---|
| RQ1 — Country comparison | 27 | 27 | 0 | ✅ Passed |
| RQ2 — Enterprise size gap | 81 | 81 | 0 | ✅ Passed |
| RQ3 — Change over time | 12 | 12 | 0 | ✅ Passed |
| RQ4 — Adoption barriers | 24 | 24 | 0 | ✅ Passed |

Together with your duplicate inspection, these results support your assessment that the dataset fits your research questions, provided your selections contain the intended geographical entities, years, indicators and size classes.

---

# 2. Final cleaning plan

The following is organised according to the official Exercise 4 template, using your observations, decisions and priorities.

## 1. Cleaning plan (before changing anything)

### What I looked at

I inspected Eurostat's *Artificial intelligence by size class of enterprise* dataset (`isoc_eb_ai`) using OpenRefine. The original dataset contained 72,527 rows and 12 columns. I performed random checks on 15 entire rows and examined all eight cleaning checklist items. I found no structural inconsistencies in the sampled rows.

I verified the uniqueness of observations using a temporary composite key consisting of seven dimensions (`freq`, `size_emp`, `nace_r2`, `indic_is`, `unit`, `geo` and `TIME_PERIOD`) and OpenRefine's duplicate facet. No duplicate observation keys were identified.

I also checked whether the dataset supported my four research questions. The selected subsets contained 27, 81, 12 and 24 observations respectively, matching the expected counts. No blank measurements were identified within these selections.

### Cleaning plan

| Problem | Task (checklist item) | Priority |
|---|---|---|
| `OBS_VALUE` is stored as text, with different textual representations of zero (`0` and `0.00`). Convert non-blank values to numeric values for quantitative analysis. | Type and format | First |
| `TIME_PERIOD` is stored as text. Convert it to numeric values to support chronological visualisation with unequal time intervals. | Type and format | First |
| `OBS_VALUE` contains 1,771 blank measurements, including 682 confidential observations. Preserve missing values in the master dataset and filter blank measurements from visualisation datasets without estimating confidential values. | NULL values | High |
| `DATAFLOW`, `freq`, `nace_r2` and `LAST UPDATE` contain one distinct value each, without blanks. Remove these constant columns while documenting the dataset identity, frequency, economic activity coverage and update timestamp. | Overall structure | Last |

### Additional inspection findings

I identified six different measurement units. Their denominators represent different populations, so I will select the appropriate measurement unit for each research question before visualisation.

I found no multiple independent values within cells, spelling or capitalisation inconsistencies, ambiguous labels or duplicate observations requiring cleaning. OpenRefine clustering returned no suggested clusters. Some enterprise-size categories overlap because of Eurostat's reporting hierarchy, so I will account for this during data preparation to avoid double counting.

---

## 3. Final checklist status

| Checklist item | Inspection | Cleaning action planned |
|---|---|---|
| Overall structure | ✅ Completed | Yes |
| Type and format | ✅ Completed | Yes |
| Measuring conventions | ✅ Completed | No |
| NULL values | ✅ Completed | Yes |
| Multiple values in the same cell | ✅ Completed | No |
| Spelling, wording and capitalisation | ✅ Completed | No |
| Disambiguation | ✅ Completed | No |
| Duplicates | ✅ Completed | No |

## 4. What remains for Exercise 4

| Phase | Status |
|---|---|
| Dataset inspection | ✅ Completed |
| Random entire-row checks | ✅ Completed |
| Eight-item checklist | ✅ Completed |
| Research-question count checks | ✅ Completed |
| Cleaning plan | ✅ Completed |
| Actual cleaning and numerical range validation | ⬜ Pending |
| Cleaning log | ⬜ Pending |
| Before-and-after verification | ⬜ Pending |
| Limits of the dataset | ⬜ Pending |
| Final cleaning report | ⬜ Pending |

**The cleaning plan phase is complete.** Review the drafted wording against your original observations before including it in your report.

Remember to preserve this conversation for your AI Usage Appendix and document the temporary composite-key verification procedure in your cleaning log.