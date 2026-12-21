# Generative AI Usage

Data Visualization 2026/27 · The European AI Divide

| Phase and date | Tool and purpose | Prompt and iterations | Verification, outcome and reason | Full conversation |
| --- | --- | --- | --- | --- |
| 01 · Clean · 20–21 December 2026 | ChatGPT · Allowed · Guide the eight Exercise 4 checks and organize my findings into a draft cleaning plan. | [Opening prompt](#exercise-4-opening-prompt) · 18 prompts including 17 follow-ups. | **Modified.** I checked the suggestions in OpenRefine, including inspecting 15 random rows and checking a composite key for duplicates. I adapted the suggested steps to my observations and made the cleaning decisions. | [Cleaning Plan Guidance](./Cleaning%20Plan%20Guidance.md) |
| 02 · Present · 21 December 2026 | ChatGPT · Allowed · Structure the AI index and count prompts from exported chats. | “should we also have to add this in AI-Index ? AI helping me maintaining the AI-Index ?” · Ongoing, final count pending. | **Accepted.** I kept the structure because it matched the five fields in Module 2 (M2.06). I independently counted 1 initial prompt and 17 follow-ups in the Exercise 4 export, confirming 18 prompts in total. | Pending export of the index discussion. |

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
