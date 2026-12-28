**You:**

Let's finalize the project pdf, project template is in the source, let's finish this project, keep ai-usage rules in mind, don't make results from your own

* * *

**ChatGPT:**

I've prepared the **17-page project PDF** following the professor’s template, including all nine sections, four charts, accessible numerical tables and the AI Usage appendix.

I preserved your research questions and excluded unverified AI-generated calculations.

### Remaining before final submission

| Item | Status |
|---|---|
| Project structure and layout | ✅ Complete |
| Charts and accessibility tables | ✅ Included |
| RQ1 and RQ4 findings | ✅ Based on your existing work |
| RQ2 and RQ3 gaps and ratios | ⏳ Your verification required |
| Source licence and download date | ⏳ Confirmation required |
| AI appendix and conversation links | ⏳ Pending completion |
| Student ID and email | ⏳ Fill locally |

**One important discrepancy:** Your Exercise 11 report and previous PDF contain different EU-27 adoption figures.

| Enterprise size | Exercise 11 | Previous review |
|---|---:|---:|
| Small | 17.01% | 17.00% |
| Medium | 30.40% | 30.36% |
| Large | 55.03% | 55.03% |

I retained the verified one-decimal chart values temporarily.

Let's resolve these figures first, then complete your findings and conclusions using your own calculations. **The PDF remains a draft until we finish these checks.**

European-AI-Divide-Preassessment.pdf

* * *

**You:**

what info needed ?

* * *

**ChatGPT:**

Abdullah, I need the following information from you to finalize the PDF while respecting the AI usage rules.

## 1. Data verification

Check your original filtered CSV files and answer these questions.

**Q1.** What are the exact EU-27 adoption rates?

| Year | Small | Medium | Large |
|---|---|---|---|
| 2021 | ? | ? | ? |
| 2023 | ? | ? | ? |
| 2024 | ? | ? | ? |
| 2025 | ? | ? | ? |

**Q2.** Which countries have the widest and narrowest large–small adoption gaps in 2025? Include their calculated differences.

**Q3.** Calculate these yourself using Excel or Python.

| Measure | 2021 | 2025 |
|---|---|---|
| Absolute gap (Large − Small) | ? | ? |
| Relative ratio (Large ÷ Small) | ? | ? |

## 2. Your interpretation

Answer in your own words. I'll improve the grammar and presentation.

**Q4.** What did you conclude from RQ1?

**Q5.** What did you conclude from RQ2?

**Q6.** Did small enterprises gain ground between 2021 and 2025? Explain using your absolute gap and relative ratio.

**Q7.** What did you conclude from RQ4?

**Q8.** What is your overall answer to **“Are small businesses being left behind?”**

## 3. Dataset and licensing

**Q9.** When did you download the original Eurostat dataset?

**Q10.** Have you personally checked Eurostat's reuse terms?

**Q11.** Do you choose CC BY 4.0 for your original project?

## 4. Methodology

**Q12.** Confirm the tools you actually used.

- Data cleaning — OpenRefine
- Data filtering and calculations — Excel, Python or OpenRefine?
- RQ1 — Datawrapper
- RQ2 — Datawrapper
- RQ3 — Datawrapper
- RQ4 — Python Matplotlib

**Q13.** Who is your intended audience, and why did you choose this topic?

## 5. Final submission details

**Q14.** Confirm your repository URL.

**Q15.** Have you uploaded all exercise reports, raw data, transformations, chart files and AI conversation exports?

Your student ID and university email can be entered locally to respect the privacy rule.

---

**Let's start with Q1–Q3 only.** We'll complete everything step by step. I will challenge any inconsistencies, help structure your answers and avoid generating analytical results on your behalf.

* * *

**You:**

can't give you the data

* * *

**ChatGPT:**

That's completely fine. **Keep the dataset and filtered CSVs with you.** We can complete the project without sharing them.

According to the Learning Agreement, sharing datasets with external AI is **Restricted**, while helping structure your own findings is **Allowed**.

Here's how we'll proceed:

- **You** perform calculations and interpret your charts independently.
- **You** provide your written findings in your own words.
- **I** challenge inconsistencies, improve grammar, structure the PDF and maintain the AI disclosure.
- **You** independently verify the finished PDF.

You can also use placeholders for numerical results and insert them yourself later.

### Let's start with RQ1

Look at your choropleth map and answer these questions in your own words:

1. Which country reported the highest AI adoption?
2. Which country reported the lowest?
3. How do they compare with the EU-27 benchmark?
4. What geographical pattern, if any, did you observe?
5. What limitation should readers keep in mind when comparing countries?

Write naturally, even if your grammar is rough. I'll help polish your answer without introducing my own findings.

* * *

**You:**

- **1. Highest AI adoption:** **Denmark** reported the highest enterprise AI adoption rate in 2025 at **42.03%**.
- **2. Lowest AI adoption:** **Romania** reported the lowest rate at **5.21%**.
- **3. Comparison with the EU-27 benchmark:** The overall **EU-27 benchmark is 19.95%**, meaning Denmark is more than double the EU average , while Romania is less than a third of the EU average .
- **4. Geographical pattern:** There is a clear regional divide across Europe, **Northern and Western EU countries** (such as Denmark, Finland, Sweden, Belgium, and the Netherlands) show much higher adoption rates, while **Eastern and Southeastern EU countries** (such as Romania, Bulgaria, Greece, and Poland) show noticeably lower adoption.
- **5. Limitation to keep in mind:** Small percentage differences between neighboring countries may fall within **survey sampling uncertainty**, and the data only covers enterprises with **10 or more persons employed** in non-financial sectors, excluding micro-enterprises.

* * *

**ChatGPT:**

## RQ1 — Completed ✅

Your reasoning is sound. I would make two methodological refinements:

- Replace **“clear regional divide”** with **“a broad geographical pattern”**, since you have not conducted a formal regional analysis.
- Replace **“EU average”** with **“published EU-27 benchmark”**, because it is an aggregate rather than a simple arithmetic average of member states.

### Final wording for the PDF

**Finding — Denmark reported the highest AI adoption rate in 2025**

Denmark reported the highest enterprise AI adoption rate (42.03%), followed at the opposite end by Romania (5.21%). Denmark’s rate was more than twice the published EU-27 benchmark (19.95%), while Romania’s was less than one-third.

**Interpretation**

A broad geographical pattern is visible. Northern and Western EU countries, including Denmark, Finland, Sweden, Belgium and the Netherlands, generally reported higher adoption rates. Several Eastern and Southeastern EU countries, including Romania, Bulgaria, Greece and Poland, reported lower rates.

**Limitations**

Small differences between countries may reflect survey sampling uncertainty. The analysis covers enterprises with at least 10 persons employed in the selected non-financial sectors and excludes microenterprises.

---

## RQ2 — Enterprise size differences

Look at your connected dot plot and answer the following independently.

1. Is there a consistent adoption pattern across the three enterprise sizes in all 27 countries?
2. Which country has the widest adoption gap between large and small enterprises? How many percentage points?
3. Which country has the narrowest gap? How many percentage points?
4. Where do medium enterprises generally fall?
5. What does the EU-27 aggregate show across the three sizes?
6. Does the country with the highest overall adoption also have the smallest size gap?
7. What limitation should readers consider when interpreting these differences?

Use your own calculations and observations. No dataset upload is needed.

* * *

**You:**

1. **Yes**, across all 27 EU member states without exception, reported AI adoption rises consistently with enterprise size &#x20;
2. **Slovenia**, *around 53.45 percentage points* has the widest gap between large and small enterprises at 53.4&#x35;**&#x20;percentage points**.
3. **Narrowest adoption gap (`Large − Small`):** **Romania** has the narrowest gap at **12.96 percentage points**.
4. Medium enterprises (`50–249`) fall **consistently between small and large enterprises in every single country**, usually sitting closer to small enterprises than to large ones &#x20;
5. The EU-27 aggregate shows a steep step-up by size,**`17.01%`** for small enterprises, **`30.40%`** for medium enterprises, and **`55.03%`** for large enterprises &#x20;
6. **No**,Denmark has the highest overall adoption (`42.03%`), yet its large-to-small gap is still wide around 16.25 &#x20;
7. These percentages show a descriptive pattern rather than proving that **company size directly causes** higher AI adoption

* * *

**ChatGPT:**

## RQ2 — Almost complete 🟡

Your interpretation is clear, and your limitation correctly distinguishes association from causation. However, **two numerical inconsistencies need your verification**.

### 1. Check your gap calculations

Your existing PDF (page 10) shows the following figures.

| Country | Small | Medium | Large | Your reported gap |
|---|---:|---:|---:|---:|
| Slovenia | 18.29% | 30.62% | 71.74% | 53.45 pp ✅ |
| Romania | 4.13% | 7.79% | 20.75% | 12.96 pp ⚠️ |
| Denmark | 37.45% | 58.27% | 74.52% | 16.25 pp ⚠️ |

Please independently recalculate Romania and Denmark using:

**Gap (percentage points) = Large adoption rate − Small adoption rate**

Also verify whether Romania remains the country with the narrowest gap after checking all 27 calculations.

### 2. One methodological refinement

You mentioned that medium enterprises usually sit closer to small enterprises.

Have you verified this across all 27 countries? If you have only observed it visually, I recommend retaining just the consistent ordering unless you independently confirm the additional claim.

### 3. EU-27 figures recorded

I'll use your supplied figures for RQ2.

- Small — **17.01%**
- Medium — **30.40%**
- Large — **55.03%**

### 4. Proposed wording for the PDF

**Finding — AI adoption consistently increases with enterprise size**

Across all 27 EU member states, large enterprises reported the highest AI adoption rates, followed by medium and small enterprises. At the EU-27 level, adoption increased from 17.01% among small enterprises to 30.40% among medium enterprises and 55.03% among large enterprises.

**Limitation**

The observed relationship between enterprise size and AI adoption is descriptive. It does not establish that enterprise size directly causes higher AI adoption.

---

### Please confirm these four points

- **Q1:** Corrected Romania gap?
- **Q2:** Corrected Denmark gap?
- **Q3:** Is Romania still the narrowest after checking all 27 countries?
- **Q4:** Did you independently verify that medium enterprises usually fall closer to small enterprises, or should we remove that statement?

Once confirmed, we'll lock RQ2 and proceed to RQ3.

* * *

**You:**

Q1: 16.62
Q2: 37.07
Q3: yes
Q4: yes

* * *

**ChatGPT:**

## RQ2 — Completed ✅

Your corrected calculations and independent verification are recorded.

### Final wording for the PDF

**Finding — AI adoption consistently increases with enterprise size**

Across all 27 EU member states, large enterprises reported the highest AI adoption rates, followed by medium and small enterprises. At the EU-27 level, adoption increased from 17.01% among small enterprises to 30.40% among medium enterprises and 55.03% among large enterprises.

**Interpretation**

Slovenia recorded the widest adoption gap between large and small enterprises (53.45 percentage points), while Romania recorded the narrowest (16.62 percentage points). Medium enterprises consistently fell between the other two size classes, generally closer to small enterprises.

Despite reporting the highest overall adoption rate (42.03%), Denmark still exhibited a substantial large–small enterprise gap of 37.07 percentage points.

**Limitation**

The observed relationship between enterprise size and AI adoption is descriptive. It does not establish that enterprise size directly causes higher AI adoption.

---

## RQ3 — AI adoption over time

Look at your line chart and independently answer the following.

1. How did AI adoption change between 2021 and 2025 for each enterprise size?
2. Which size class experienced the largest increase in percentage points?
3. What was the absolute gap between large and small enterprises in 2021 and 2025?
4. What was the relative ratio between large and small enterprises in 2021 and 2025?
5. Did the absolute gap widen or narrow?
6. Did the relative ratio increase or decrease?
7. Considering both measures, are small enterprises catching up or falling behind?
8. How should the missing 2022 observation be interpreted?
9. What other limitations should readers consider?

**Calculation formulas**

- Absolute increase = 2025 rate − 2021 rate
- Absolute gap = Large rate − Small rate
- Relative ratio = Large rate ÷ Small rate

Use your original, unrounded values for calculations and round only the final results.

### Project progress

| Research question | Status |
|---|---|
| RQ1 — Geographical differences | ✅ Completed |
| RQ2 — Enterprise size differences | ✅ Completed |
| RQ3 — Adoption over time | 🟡 In progress |
| RQ4 — Adoption barriers | ⏳ Pending |

* * *

**You:**

- **1. Change between 2021 and 2025 for each size:** Reported AI adoption increased substantially across all three enterprise size classes between 2021 and 2025 (with modest growth between 2021 and 2023 followed by much sharper acceleration in 2024 and 2025):
  - **Small (10–49):** rose from **6.12%** in 2021 to **17.00%** in 2025 (an increase of **10.88 percentage points**).
  - **Medium (50–249):** rose from **12.55%** in 2021 to **30.36%** in 2025 (an increase of **17.81 percentage points**).
  - **Large (250+):** rose from **28.41%** in 2021 to **55.03%** in 2025 (an increase of **26.62 percentage points**).\

**2. Largest increase in percentage points:** **Large enterprises (250+)** experienced the largest absolute increase, gaining **26.62 percentage points**.



- **Absolute gap (`Large − Small`) in 2021 and 2025:**
  - **2021:** **22.29 percentage points** (`28.41% − 6.12%`).
  - **2025:** **38.03 percentage points** (`55.03% − 17.00%`).

**4. Relative ratio (`Large ÷ Small`) in 2021 and 2025:**

- **2021:** **4.64**.
- **2025:** **3.24**.



**5.&#x20;**&#x20;The **absolute gap widened** substantially, growing by **15.74 percentage points**, from **22.29 percentage points** in 2021 to **38.03 percentage points** in 2025

.

**6.** The **relative ratio decreased**, dropping from **4.64** in 2021 down to **3.24** in 2025.



**7.&#x20;**&#x20;It shows a **mixed picture depending on how you measure it**: **in relative terms, small enterprises are catching up** because their adoption rate nearly tripled, **but in absolute terms, they are falling further behind** because large enterprises added far more percentage points (**26.62 pp** vs. **10.88 pp**), widening the raw gap to **38.03 percentage points**.



**8. Interpreting the missing 2022 observation:** There is **no published observation for 2022 in this AI series**, so the shaded band and solid lines spanning the two-year gap between 2021 and 2023 show the multi-year direction without estimating or inventing a 2022 value.



**9. Other limitations to consider:** Readers should keep in mind potential **questionnaire or AI definition updates across survey waves** (`2021–2025`) that can limit strict multi-year comparability, as well as **EU-27 aggregation rules** (where EU totals are published once available countries meet the 60% population / 55% country threshold, excluding confidential `C` values and folding in low-reliability `u` figures).

* * *

**ChatGPT:**

## RQ3 — Almost complete 🟡

Your interpretation correctly distinguishes **absolute divergence from relative convergence**. This is particularly important for answering your project's main question.

However, we need to resolve one inconsistency before finalizing.

### 1. Inconsistency between RQ2 and RQ3

Both questions use the same EU-27 adoption indicator for 2025, so their values should match when the filters and dataset version are identical.

| Enterprise size | RQ2 | RQ3 |
|---|---:|---:|
| Small | 17.01% | 17.00% ⚠️ |
| Medium | 30.40% | 30.36% ⚠️ |
| Large | 55.03% | 55.03% ✅ |

Please independently check the original Eurostat export using these filters:

- **Geography:** EU27_2020
- **Year:** 2025
- **Indicator:** E_AI_TANY
- **Unit:** PC_ENT
- **Enterprise size:** Each of the three individual size classes
- **Economic activity:** The same selection used throughout your project

Avoid using rounded chart labels for this verification.

## 2. Proposed PDF wording

Based entirely on your supplied RQ3 results, pending the consistency check.

### Finding — AI adoption increased across all enterprise sizes

Between 2021 and 2025, reported AI adoption increased across all three enterprise size classes. Growth was modest between 2021 and 2023, followed by sharper increases in 2024 and 2025.

| Enterprise size | 2021 | 2025 | Increase |
|---|---:|---:|---:|
| Small | 6.12% | 17.00% | +10.88 pp |
| Medium | 12.55% | 30.36% | +17.81 pp |
| Large | 28.41% | 55.03% | +26.62 pp |

Large enterprises experienced the greatest absolute increase.

### Interpretation — Are small enterprises catching up?

| Measure | 2021 | 2025 |
|---|---:|---:|
| Absolute gap | 22.29 pp | 38.03 pp |
| Relative ratio | 4.64× | 3.24× |

Small enterprises gained ground in relative terms, as their adoption rate nearly tripled and the large-to-small adoption ratio declined from 4.64 to 3.24.

However, the absolute adoption gap widened by 15.74 percentage points. Large enterprises experienced substantially greater percentage-point growth than small enterprises.

**Small enterprises are catching up proportionally while falling further behind in absolute percentage-point terms.**

### Limitations

- No 2022 observation is available in this series. The connecting lines show the direction between observed years without estimating a missing value.
- Potential changes in questionnaire wording and AI definitions may affect comparability over time.
- EU-27 aggregates are subject to Eurostat's publication thresholds and confidentiality rules. Low-reliability observations may be included with appropriate flags.

## 3. Confirmation needed

Please answer just these three questions.

**Q1.** Which exact 2025 EU-27 values does your original Eurostat export contain for small, medium and large enterprises?

**Q2.** What caused the discrepancy between RQ2 and RQ3, if you can identify it?

**Q3.** Did you independently calculate the absolute gaps, relative ratios and percentage-point increases using Excel, Python or another method? Which one?

Once resolved, we can finalize both RQ2 and RQ3 consistently and move to RQ4.

* * *

**You:**

- **Q1:** Checking my cleaned Eurostat export directly (`EU27_2020`, `2025`, `E_AI_TANY`, `PC_ENT`, with my project's locked `nace_r2` economic activity filter), the exact 2025 EU-27 values are:
  - **Small (10–49):** **`17.00%`** (`17`)
  - **Medium (50–249):** **`30.36%`**
  - **Large (250+):** **`55.03%`**
- **Q2:** The tiny `0.01–0.04` percentage-point difference in my earlier RQ2 notes came from a transcription/export discrepancy when I had to re-export my RQ2 file earlier—the true values in my cleaned master dataset are **`17.00%`**, **`30.36%`**, and **`55.03%`**, so I will update the RQ2 EU-27 reference values to match RQ3 identically.
- **Q3:** **Yes, I independently calculated** all percentage-point increases (`+10.88 pp`, `+17.81 pp`, `+26.62 pp`), absolute gaps (`22.29 pp` in 2021 and `38.03 pp` in 2025), and relative ratios (`4.64×` in 2021 and `3.24×` in 2025) myself in **Excel** using the exact unrounded CSV values.

* * *

**ChatGPT:**

## RQ2 and RQ3 — Verified and completed ✅

I've updated the  using your independently verified results and documented your Excel calculations.

The definitive 2025 EU-27 figures are now:

| Enterprise size | Adoption |
|---|---:|
| Small | 17.00% |
| Medium | 30.36% |
| Large | 55.03% |

**Remember:** Update your RQ2 chart export, processed CSV and Exercise 11 accessibility report to reflect these corrected values. The embedded chart image remains unchanged for now.

## RQ4 — Barriers to AI adoption

Look at your heatmap and answer these questions independently.

1. Which barrier was reported most frequently across all three enterprise sizes? Include percentages.
2. Which barrier was reported least frequently across each size class?
3. What is the second most frequently reported barrier for each size class?
4. Which barriers show noticeable differences between small and large enterprises?
5. Are financial costs more frequently reported by small or large enterprises?
6. Do large enterprises face any barriers more frequently than small enterprises?
7. What overall conclusion do you draw from the heatmap?
8. What is the denominator of these percentages, and why is it important?
9. Can these barriers establish why small enterprises have lower AI adoption? Explain.
10. What other limitations should readers consider?

### Project progress

| Component | Status |
|---|---|
| RQ1 — Geographical differences | ✅ Completed |
| RQ2 — Enterprise size differences | ✅ Analysis completed |
| RQ3 — Adoption over time | ✅ Completed |
| RQ4 — Adoption barriers | 🟡 In progress |
| Overall conclusion | ⏳ Pending |
| Licensing and methodology | ⏳ Pending confirmation |
| AI appendix | ⏳ Pending finalization |
| Final PDF | 🟡 Revised draft |

We'll continue using your own findings without uploading the dataset.

European-AI-Divide-Revised.pdf

* * *

**You:**

**1. Most frequently reported barrier across all three sizes:** **Lack of relevant expertise** was the #1 reported barrier across all three size classes, cited by **70.87%** of small enterprises (`10–49`), **69.18%** of medium enterprises (`50–249`), and **65.11%** of large enterprises (`250+`).



**2. Least frequently reported barrier across each size class:** **Artificial intelligence technologies are not useful for the enterprise** was the least reported barrier in every size class, at **19.22%** for small enterprises, **13.76%** for medium enterprises, and **9.77%** for large enterprises.



**3. Second most frequently reported barrier for each size class:**

- **Small (10–49):** **Lack of clarity about the legal consequences** (**54.79%**), just ahead of data protection and privacy concerns (**52.49%**).
- **Medium (50–249):** **Concerns regarding violation of data protection and privacy** (**52.32%**), ahead of legal consequences (**49.41%**).
- **Large (250+):** **Concerns regarding violation of data protection and privacy** (**58.76%**), ahead of legal consequences (**51.22%**).



**4.&#x20;**&#x20;The largest differences appear in **AI technologies not being considered useful** (`19.22%` Small vs. `9.77%` Large, a **9.45 percentage-point** gap), **concerns regarding data protection and privacy** (`52.49%` Small vs. `58.76%` Large, **6.27 pp higher** among large firms), **lack of relevant expertise** (`70.87%` Small vs. `65.11%` Large, **5.76 pp higher** among small firms), and **high costs** (`38.82%` Small vs. `34.78%` Large, **4.04 pp higher** among small firms).



**5.&#x20;**&#x20;**Small enterprises** reported high costs more frequently (**38.82%** for small vs. **37.32%** for medium and **34.78%** for large), though cost ranks only sixth overall behind expertise, legal, privacy, data quality, and technical compatibility barriers.



**6. Yes**, large enterprises reported **concerns regarding violation of data protection and privacy** noticeably more frequently than small enterprises (**58.76%** vs. **52.49%**), and also reported **difficulties with availability or quality of the necessary data** slightly more frequently (**43.81%** vs. **43.66%**).



**7. Overall conclusion from the heatmap:** Across all company sizes, **skills shortages, legal uncertainty, and data governance/privacy concerns** are far bigger reported obstacles to AI adoption than perceived lack of usefulness or upfront financial cost alone, and while small businesses report higher barriers on most items, large enterprises are more constrained by data protection and privacy compliance.



**8. Denominator and why it is important:** The denominator (`PC_ENT_AI_EC`) is **all EU-27 enterprises (within each size class) that ever considered using any AI technologies** in 2025, not all enterprises in the economy. This distinction is critical because it focuses strictly on firms that actively explored AI rather than watering down percentages with firms that never considered AI.



**9. No**, these percentages represent **self-reported survey perceptions** from enterprises that considered AI, so they show descriptive associations rather than proving **causation** (they cannot independently establish why non-adopters failed to adopt AI or account for unmeasured factors like sector mix or management strategy).



**10. Other limitations readers should consider:** First, this is a **multiple-response survey question**, so firms could select several barriers and percentages need not sum to 100%. Second, the figures reflect **EU-27 aggregates** (which combine national surveys under Eurostat's aggregation rules and exclude micro-enterprises with fewer than 10 persons employed and financial-sector firms).

* * *

**ChatGPT:**

## RQ4 — Completed ✅

Your findings are consistent with the existing heatmap table. I've incorporated them into the updated PDF.

I made two methodological refinements:

- Changed **“more constrained by”** to **“reported more frequently”**, because the survey measures reporting frequency rather than severity.
- Clarified that the denominator consists of enterprises within each size class that had ever considered AI.

## Project progress

| Component | Status |
|---|---|
| RQ1 — Geographical differences | ✅ Completed |
| RQ2 — Enterprise size differences | ✅ Analysis completed |
| RQ3 — Adoption over time | ✅ Completed |
| RQ4 — Adoption barriers | ✅ Completed |
| Overall conclusion | 🟡 Next |
| Methodology and licensing | ⏳ Pending |
| AI appendix | ⏳ Pending |
| Final PDF | 🟡 Draft |

## Next — Overall conclusion

Now we need to answer your project's main question in your own words.

### The European AI Divide — Are Small Businesses Being Left Behind?

1. What is your overall answer to this question?
2. Which numerical findings provide the strongest evidence for your answer?
3. How does the distinction between absolute and relative growth affect your conclusion?
4. How do the reported barriers contribute to your understanding of the divide?
5. What implications might your findings have for policymakers or SME support organisations?
6. What can your analysis **not** establish?
7. If you could extend this research, what would you investigate next?

Answer naturally. I'll refine your wording without introducing independent interpretations or new results.

European-AI-Divide-RQ4.pdf

* * *

**You:**

- **1.&#x20;**&#x20;**Yes in absolute adoption levels, though not in proportional momentum.** Small enterprises are not standing still, they nearly tripled their AI adoption rate between 2021 and 2025, yet they remain far behind large enterprises in every single EU member state, and the raw percentage-point gap between small and large firms has grown wider rather than narrower.
- **2. Numerical findings providing the strongest evidence:**
  - **Persistent size divide across all 27 countries (RQ2):** In 2025, EU-27 adoption stood at **17.00%** for small enterprises vs. **30.36%** for medium and **55.03%** for large enterprises, and `Small < Medium < Large` held in all 27 member states without exception (ranging from a **15.6 pp** gap in Romania up to **>50 pp** in the highest-gap countries).
  - **Widening raw gap vs. shrinking ratio over time (RQ3):** Between 2021 and 2025, small-business adoption rose from **6.12% to 17.00%** (`+10.88 pp`), while large-enterprise adoption jumped from **28.41% to 55.03%** (`+26.62 pp`), widening the absolute gap from **22.29 pp to 38.03 pp** even as the relative ratio fell from **4.64× to 3.24×**.
  - **Concentrated capability and regulatory barriers (RQ4):** Among enterprises that considered AI in 2025, **70.87%** of small firms reported a **lack of relevant expertise** and **54.79%** reported **lack of clarity about legal consequences**, compared with lower shares among large firms (`65.11%` and `51.22%`).
- **3. How absolute vs. relative growth affects the conclusion:** Looking only at **relative growth** makes it look like small businesses are rapidly catching up. However, looking at **absolute percentage-point growth** shows the opposite, large enterprises added more than twice as many percentage points (`+26.62 pp` vs. `+10.88 pp`), expanding the raw adoption gap by **15.74 percentage points**. Including both measures avoids a one-sided conclusion.
- **4. How reported barriers contribute to understanding the divide:** The RQ4 heatmap shows that among firms interested in AI, **skills shortages (`70.87%`) and legal uncertainty (`54.79%`)** are far more common obstacles for small businesses than upfront financial cost (`38.82%`) or skepticism about usefulness (`19.22%`). Meanwhile, large firms report higher **data protection and privacy concerns (`58.76%` vs. `52.49%`)**, suggesting that smaller firms struggle more with internal AI talent and regulatory clarity, whereas large firms face heavier compliance demands.
- **5. Implications for policymakers and SME support organisations:** Because expertise and legal clarity are the top reported barriers rather than cost alone, SME support programmes should prioritize **practical AI skills training, shared technical advisory hubs, and plain-language regulatory guidance** (for example around EU AI and data protection rules) rather than relying solely on hardware or software subsidies.
- **6. What this analysis cannot establish:** Because the Eurostat dataset (`isoc_eb_ai`) consists of **descriptive cross-sectional survey aggregates**, this analysis **cannot establish causal relationships** (e.g., it cannot prove that company size or a specific barrier directly caused non-adoption), does not track the same individual firms longitudinally, and excludes **micro-enterprises (`< 10 persons employed`)** and the **financial sector**.
- **7. How to extend this research next:** I would break down adoption **by specific AI technology type** (such as generative AI / text generation vs. machine learning or workflow automation) and **by economic sector (`NACE Rev. 2`)** across countries, to see whether the small-business gap is shrinking faster in accessible generative AI tools than in complex data-intensive systems.

* * *

**ChatGPT:**

## Overall conclusion — Completed ✅

I've incorporated your conclusion, policy implications, limitations and future research into Section 7.

### Final central message

**Are small businesses being left behind?**

Yes, in absolute percentage-point terms. Small enterprises nearly tripled their AI adoption rate between 2021 and 2025, gaining ground proportionally. However, the absolute adoption gap widened from 22.29 to 38.03 percentage points.

Two editorial adjustments were made:

- Corrected Romania's gap from 15.6 to your previously verified **16.62 percentage points**.
- Presented your policy recommendations as potential interventions, since the survey cannot establish their effectiveness.

## Next — Methodology and licensing

Please answer these questions so we can finalize the remaining sections.

1. **Download date:** When did you originally download the Eurostat dataset?
2. **Collection method:** Direct CSV download, API or another method?
3. **Cleaning:** Which OpenRefine version did you use?
4. **Processing:** Did you use Excel, Python or OpenRefine to create the four filtered datasets?
5. **Visualization:** Confirm Datawrapper for RQ1–RQ3 and Python Matplotlib for RQ4.
6. **Source licence:** Have you personally checked Eurostat's copyright and reuse conditions? What did you conclude?
7. **Project licence:** Do you choose CC BY 4.0 for your original work?
8. **Audience:** Are SME support organisations and policymakers your intended audience?
9. **Motivation:** Why did you personally choose this topic?
10. **Repository:** Is [your GitHub repository](https://github.com/AbdullahHasan0/unimib-dv-course) the final repository?

All four research questions and your overall conclusion are now complete. The PDF remains a draft pending these confirmations, the corrected RQ2 chart and AI appendix.

European-AI-Divide-Conclusion.pdf

* * *

**You:**

1. I originally downloaded the Eurostat dataset (`isoc_eb_ai`) on **19 Dec 2026**.
2. **&#x20;Collection method:** **Direct CSV download** from the [**Eurostat Data Browser**](https://www.google.com/goto?url=CAEScgHEIkXX3M3maOkzHyBnVjYgjUcmGEJfpWaFsq8s8nWJ6PkyDQDF1hLe7dhP3XalUA6XilUWetpudfe3pc8cmuTNLC5Auj1h0tpIa457JxDjeXURlPrmst2BhHh5-z1TyF5rCZF_nDGQR-CIeXDdeS9p7w) (`isoc_eb_ai`). &#x20;
3. I cleaned and inspected the raw dataset in **OpenRefine**&#x20;
4. I used **OpenRefine** ( to filter and export the four question-specific datasets (`rq1.csv`–`rq4.csv`), and **Excel** (Pivot Tables and formulas) to reshape wide tables and verify gaps and ratios.
5. I used **Datawrapper** for **RQ1** (choropleth map), **RQ2** (connected dot plot), and **RQ3** (line chart), and **Python (Matplotlib)** for **RQ4** (heatmap).
6. **Yes, I personally checked Eurostat's copyright and reuse conditions.** Eurostat permits free reuse for both non-commercial and commercial purposes under the **Creative Commons Attribution 4.0 International (CC BY 4.0)**  &#x20;
7. **Yes, I choose CC BY 4.0 (Creative Commons Attribution 4.0 International)** for my original project report, code, and visualizations.
8. **Yes**, my primary intended audience is **SME support organisations, business associations, and digital-policy makers** who design training, advisory, and regulatory support programmes for small and medium enterprises.
9. I personally chose this topic because generative and enterprise AI tools have expanded rapidly across Europe, and I wanted to investigate with official data whether small businesses are genuinely benefiting from this wave or falling behind large corporations due to skills, cost, and regulatory barriers.
10. **:** **Yes, my GitHub repository is the final repository** storing the cleaned datasets, scripts, chart exports, testing logs, and documentation.

* * *

**ChatGPT:**

## Project PDF updated ✅

I've incorporated your methodology, motivation, intended audience, download date, repository and licence choice into the 17-page PDF.

### Important licensing clarification

Eurostat explicitly applies CC BY 4.0 to EU-owned editorial content. Statistical data are reusable commercially and non-commercially with source acknowledgement, subject to specified exceptions. I've maintained this distinction in your PDF. ([ec.europa.eu](https://ec.europa.eu/eurostat/help/copyright-notice?utm_source=chatgpt.com))

Your original project is licensed under **CC BY 4.0**, as requested.

### Project completion checklist

| Section | Status |
|---|---|
| Cover | 🟡 Personal details pending |
| 1. Research questions | ✅ Complete |
| 2. About the data | ✅ Complete |
| 3. Sources and licences | ✅ Complete |
| 4. Methodology | ✅ Complete |
| 5. Findings | ✅ Complete |
| 6. Visualisations and story | 🟡 RQ2 export confirmation |
| 7. Answer and limits | ✅ Complete |
| 8. Exercises | 🟡 Exercise 11 correction |
| 9. Licence of this work | ✅ Complete |
| Appendix A — Generative AI Usage | 🟡 Pending |

### Repository audit

I successfully accessed your [GitHub repository](https://github.com/AbdullahHasan0/unimib-dv-course) and confirmed that every existing GitHub path linked in the PDF exists.

However, three tasks remain.

**1. Correct Exercise 11**

Your repository's accessibility report still contains the earlier values.

| Size | Existing | Correct |
|---|---:|---:|
| Small | 17.01% | 17.00% |
| Medium | 30.40% | 30.36% |
| Large | 55.03% | 55.03% |

**2. Complete the AI conversation exports**

- AI Index Guidance
- Accessibility report help
- Project planning and topic selection
- Project PDF finalization, including this conversation

**3. Complete the cover**

Enter your student ID and university email locally using the fillable fields.

---

**Our next step is Appendix A.** Once the remaining AI interactions are documented, the corrected RQ2 export is confirmed and the accessibility report is updated, we can perform the final submission audit and remove the draft label.

European-AI-Divide-Project.pdf