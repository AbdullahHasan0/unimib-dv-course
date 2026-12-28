# Generative AI Usage

Data Visualization 2026/27 · The European AI Divide

| Phase and date | Tool and purpose | Prompt and iterations | Verification, outcome and reason | Full conversation |
| --- | --- | --- | --- | --- |
| 01 · Clean · 20–21 December 2026 | ChatGPT · Allowed · Guide the eight Exercise 4 checks and organize my findings into a draft cleaning plan. | [Opening prompt](#exercise-4-opening-prompt) · 18 prompts including 17 follow-ups. | **Modified.** I checked the suggestions in OpenRefine, including inspecting 15 random rows and checking a composite key for duplicates. I adapted the suggested steps to my observations and made the cleaning decisions. | [Cleaning Plan Guidance](./Cleaning%20Plan%20Guidance.md) |
| 02 · Present · 21–28 December 2026 | ChatGPT · Allowed · Structure and maintain the AI index, count prompts and link conversation exports. | “i am really confused in how many indexes should be there ? one for each exercise or only for all, please help me in this, ask any question before and read resource for more info” · 19 user turns through “finish the Entry 02 now” (15 written prompts and 4 upload-only turns). | **Accepted.** I checked the five fields against Module 2 (M2.06) and kept the structure. I independently checked the prompt counts in the Exercise 4, 7 and 11 exports and the project PDF discussion. | [AI Index Guidance](./AI%20Index%20Guidance.md) |
| 03 · Find · 21 December 2026 | ChatGPT · Allowed · Locate and check quality documentation for Exercise 5 on Eurostat’s isoc_eb_ai dataset. | [Opening prompt](#exercise-5-opening-prompt) · 6 prompts including 5 follow-ups. | **Modified.** I reviewed Eurostat’s survey metadata and the Czech Statistical Office’s 2025 national report. I clarified that the threshold triggers additional reporting and that a risk of bias does not establish actual bias. | [Find Quality Sources](./Find%20Quality%20Sources.md) |
| 04 · Analyze / Present · 21–22 December 2026 | ChatGPT · Allowed · Compare Eurostat and Czech quality documents for Exercise 5, then draft and format the PDF from my responses. | [Opening prompt](#exercise-5-comparison-prompt) · 14 prompts including 13 follow-ups. Final request “yes please generate me the final comparison report” | **Modified.** I checked claims against the source documents and chose Eurostat for its EU coverage. I removed the unsupported 1–2 percentage point threshold and limited the 2022 statement to this series. I independently verified the 14 prompts and reviewed the final PDF. | [Compare Data Quality Documents](./Compare%20Data%20Quality%20Documents.md) |
| 05 · Visualize / Present · 22–27 December 2026 | ChatGPT · Encouraged for chart alternatives and critique. Allowed for Python chart code, layout and structuring the Exercise 7 testing log. | [Opening prompt](#exercise-7-opening-prompt) · I counted 49 user messages, including the opening prompt and 48 follow-ups with uploads counted. | **Modified.** I verified all four retained charts against my filtered datasets and reviewed the testing log, then edited it to link the graphs. I chose selective map labels to avoid overlap and selected Matplotlib for the 8 × 3 heatmap. I checked the order of all eight barriers against Eurostat’s 2025 EU-27 aggregate for enterprises with 10+ persons employed. | [Chart Alternatives](./Chart%20Alternatives.md) |
| 06 · Visualize / Present · 27–28 December 2026 | ChatGPT · Encouraged for critique of four charts. Allowed for drafting alt text, longer descriptions and the Exercise 11 report. I shared chart images showing values, without uploading the original dataset. | After the exercise brief, “help me complete this exercise, according to the AI-usage rules, don't do something that is restricted by teacher” · I independently counted 22 prompts including 21 follow-ups. | **Modified.** I rechecked contrast in WebAIM and adjusted colours for readability. I reviewed the report and verified the alt text and numerical descriptions against all four charts, including all 12 RQ3 percentages. I chose a 24-cell table so screen-reader users could access every RQ4 value. | [Accessibility report help](./Accessibility%20report%20help.md) |
| 07 · Present · 28 December 2026 | ChatGPT · Allowed · Structure my findings and methodology in the project template, draft the PDF and flag inconsistent figures. | “Let's finalize the project pdf, project template is in the source, let's finish this project, keep ai-usage rules in mind, don't make results from your own” · I independently counted 11 prompts including 10 follow-ups. | **Modified.** I shared only my calculated findings and checked the draft PDF against them. I recalculated the large–small adoption gaps for Romania (16.62 pp) and Denmark (37.07 pp). I checked my cleaned Eurostat export and corrected the 2025 EU-27 figures for small and medium enterprises to 17.00% and 30.36% to resolve a transcription discrepancy. | [Finalize Project PDF](./Finalize%20Project%20PDF.md) |

## Exercise 4 opening prompt

```text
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
```

## Exercise 5 opening prompt

```text
I am completing Exercise 5 – How the publishers of your data judge its quality, for my project of Data Visualization \
\
Please follow the Learning Agreement on the use of AI, the project lock-in document and the Exercise 5 example report available in the project sources.\
\
My project:\
\
Title: The European AI Divide — Are Small Businesses Being Left Behind?\
\
Dataset: Eurostat – Artificial intelligence by size class of enterprise (isoc_eb_ai).\
\
Research questions:\


- Which EU member state had the highest enterprise AI adoption rate in 2025?



- How does enterprise AI adoption vary across company size classes (10–49, 50–249, and 250+ employees) across EU member states in 2025?



- How has overall AI adoption changed over time (2021, 2023, 2024, 2025) across enterprise size classes in the EU-27?



- What are the main barriers preventing EU-27 enterprises that considered AI from adopting it in 2025, across size classes?

\
\
My dataset covers EU member states and EU-27 aggregates, with observations from 2021, 2023, 2024 and 2025.\
\
The exercise requires at least two published sets of quality criteria or methods, either from two publishers of my data or from one publisher and another source that judges the same data.\
\
Your task:\
\
1\. Search for official quality reports, methodological documents, reference metadata, survey documentation and other relevant quality assessments directly related to my dataset.\
\
2\. Prioritize primary and authoritative sources.\
\
3\. Identify potential sources that satisfy the professor's requirement for two published sets of quality criteria or methods.\
\
4\. For each candidate, provide:\
&#x20;  \- Exact document title\
&#x20;  \- Publisher\
&#x20;  \- Direct working URL\
&#x20;  \- Publication or reference year, if available\
&#x20;  \- Relationship to my specific dataset\
&#x20;  \- Relevant sections or page numbers\
&#x20;  \- Brief explanation of why it might qualify\
&#x20;  \- Any uncertainty about its eligibility\
\
5\. Distinguish between documents that directly assess my data and general statistical quality frameworks.\
\
6\. Explain whether two documents from the same organization genuinely represent separate quality assessments or simply repeat the same methodology.\
\
7\. Give me a manual verification checklist for each candidate.\
\
Important constraints:\
\
\- Do not invent documents, URLs, quotations or publication dates.\
\- Do not treat general quality frameworks as sufficient without evidence of their application to my data.\
\- Do not choose the final two documents on my behalf.\
\- Do not compare the documents in detail yet.\
\- Do not write my report.\
\- Do not assume I have verified anything.\
\
I will personally open the sources, inspect their contents and decide which documents to use.\
\
Work with me interactively and challenge me if I select an unsuitable source.
```

## Exercise 5 comparison prompt

```text
I am completing Exercise 5 – How the publishers of your data judge its quality, for my  course in Data Visualization.\
\
Please follow the Learning Agreement on the use of AI, the project lock-in document and the professor's Exercise 5 example report available in the project sources.\
\
My project is The European AI Divide — Are Small Businesses Being Left Behind?\
\
My dataset is Eurostat's Artificial intelligence by size class of enterprise (isoc_eb_ai).\
\
My four research questions concern:\
\


- Which EU member state had the highest enterprise AI adoption rate in 2025?
- How does enterprise AI adoption vary across company size classes (10–49, 50–249, and 250+ employees) across EU member states in 2025?
- How has overall AI adoption changed over time (2021, 2023, 2024, 2025) across enterprise size classes in the EU-27?
- What are the main barriers preventing EU-27 enterprises that considered AI from adopting it in 2025, across size classes?

\
I will provide two published quality or methodology documents that I have personally located and inspected, together with my Exercise 4 cleaning report.\
\
Your role is to help me understand and compare these documents while leaving the final judgement to me.\
\
Phase 1 – Understand each document\
\
For each document, identify:\
\
\- Who published it.\
\- Which data it covers.\
\- What aspects of data quality it checks.\
\- How those checks are performed.\
\- What limitations it explicitly acknowledges.\
\- What it explicitly says it does not check.\
\- Which relevant information is not stated.\
\
Explain technical terminology in simple English.\
\
Phase 2 – Compare the documents\
\
Create a comparison table following the professor's example:\
\
\- What it checks.\
\- How it checks it.\
\- What it says it does not check.\
\
Where supported by the documents, also help me understand issues concerning accuracy, coverage, sampling, non-response, comparability, reliability, confidentiality, definitions and changes over time.\
\
Do not force these categories into the comparison if the documents do not discuss them.\
\
For every factual claim, provide the corresponding document name and exact section, page number or identifiable heading so that I can independently verify it.\
\
Clearly distinguish between:\
\
\- Explicit statements in the documents.\
\- Your interpretation.\
\- Information that is not available.\
\
Do not interpret the absence of information as proof that a check was not performed.\
\
Phase 3 – Independent verification\
\
Give me a checklist of the important claims I should verify manually.\
\
Wait for me to provide my verification results before proceeding to Phase 4.\
\
Phase 4 – My judgement and Exercise 4 comparison\
\
Ask me questions that help me independently determine:\
\
\- Which set fits my dataset and research questions better.\
\- Why I prefer that set.\
\- Which limitations I identified in Exercise 4.\
\- Which limitations are confirmed, challenged or newly revealed by the published documents.\
\- How these limitations might affect my four research questions.\
\
Challenge weak reasoning, unsupported assumptions and misunderstandings in my answers.\
\
Important constraints:\
\
\- Do not make the final choice for me.\
\- Do not invent quality criteria or limitations.\
\- Do not introduce external factual claims without consulting me.\
\- Do not change any values from my Exercise 4 report.\
\- Do not write the final comparison report yet.\
\- Do not claim that I verified something unless I explicitly confirm it.\
\- Use only the documents I provide as evidence for the comparison.\
\
Work through the phases interactively, one phase at a time.
```

## Exercise 7 opening prompt

> Suggest alternative chart types for each of my four research questions. Explain their strengths and weaknesses. Do not make the final selection or justify my choices for me.
