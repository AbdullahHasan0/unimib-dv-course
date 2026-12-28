**You:**

**Mandatory.**



**What it is for.** You check that every reader can read your charts, and you fix what does not work.



**What you produce.** An accessibility report, in your repository.



**Steps.** For each chart of your project work:

1. **Contrast.** List the pairs of colours: text, lines and shapes, each against the colour next to it. Check each pair with a contrast checker, and compare the result with the thresholds of the Web Content Accessibility Guidelines (WCAG): at least 4.5:1 for text; 3:1 for large text and for the parts of the chart you need to understand it. In this course the thresholds are a reference, not a rule.
2. **Colour-blind safety.** Check that colour is never the only way to tell things apart (add a shape or a label), that you do not use red against green, and that your palette is colour-blind safe. If your tool has a colour-blindness check, use it.
3. **Alternative text.** Write an alternative text for the chart, and a longer description if the chart is complex.
4. **Fix.** Change what does not pass, or say why you did not.

**What the report contains** (one block for each chart).

1. The chart (image or link) and its title.
2. Contrast: each pair of colours, the ratio, and the tool you used.
3. Colour-blind safety: what you checked, and the result.
4. The alternative text, and the description if there is one.
5. What you changed after the check, or why you did not.

**Link with your project work.** The checked charts, with their alternative texts, are the ones in your PDF. Keep your report in your repository; in the PDF of your project work you show that you have done this exercise.



**Related videos.** [Module 7](https://elearning.unimib.it/course/section.php?id=395633): M7.11 Colour with a purpose. [Module 8](https://elearning.unimib.it/course/section.php?id=395634): M8.06 Accessibility in practice.



**Use of AI** ([Learning Agreement](https://elearning.unimib.it/mod/page/view.php?id=1722584)). Asking AI to critique your finished charts is **Encouraged** (Visualize): its confirmation is not, by itself, a verification, so measure the contrast yourself with a checker. Asking AI to write the alternative text of a chart is **Allowed**: read it again, it must say what your chart shows, with your numbers.



**Example.** example-ex11-accessibility reportt.pdf is in source, on the chart of the two imaginary towns of M8.06 (invented data), before and after the fixes (PDF, section 03).



help me complete this exercise, according to the AI-usage rules, don't do something that is restricted by teacher

* * *

**ChatGPT:**

Let's complete **Exercise 11 — Accessibility Check** step by step, following your professor's AI Learning Agreement.

I've reviewed the professor's example report, the AI usage rules and all four charts you selected in Exercise 7.

## 1. What we can do together

| Task | AI usage | Responsibility |
|---|---|---|
| Critique finished charts | 🟢 Encouraged | Me |
| Explain accessibility checks | 🟢 Encouraged | Me |
| Measure contrast ratios | Manual verification | You |
| Test colour-blind accessibility | Manual verification | You |
| Suggest possible improvements | 🟢 Encouraged | Me |
| Decide which fixes to implement | Your decision | You |
| Write alternative text | 🟡 Allowed | Me, verified by you |
| Prepare the report | 🟡 Allowed | Me, using your verified findings |

We will avoid restricted AI usage throughout.

## 2. Your selected charts

I've retrieved and visually reviewed your actual Exercise 7 exports.

| RQ | Selected chart | Initial accessibility concern |
|---|---|---|
| RQ1 | Datawrapper choropleth | Lightest country colours and grey background |
| RQ2 | Datawrapper connected dot plot | All three enterprise sizes use circular markers |
| RQ3 | Datawrapper line chart | Light orange line and text contrast |
| RQ4 | Matplotlib heatmap | Text contrast against individual cell backgrounds |

These are preliminary observations. Actual measurements are still required.

## 3. Accessibility report draft

I've prepared a working report following your professor's example, containing all four chart sections, contrast checklists, draft alternative texts, longer descriptions and verification fields.

The image links assume the existing Exercise 7 `tests` folder is alongside the report. We'll finalize the report after your checks.

## 4. Let's start with RQ1 — Choropleth map

We will complete one chart at a time.

### Step A — Identify colours

Open your selected RQ1 chart (`fig1_v4.webp`) in the Datawrapper editor.

Find the following original HEX colour codes.

| ID | Element | HEX code |
|---|---|---|
| C1 | Lowest adoption interval | ? |
| C2 | Second interval | ? |
| C3 | Third interval | ? |
| C4 | Fourth interval | ? |
| C5 | Fifth interval | ? |
| C6 | Sixth interval | ? |
| C7 | Highest adoption interval | ? |
| C8 | Non-EU countries | ? |
| C9 | Chart background | ? |
| C10 | Title and subtitle | ? |
| C11 | Country labels (dark) | ? |
| C12 | Country labels (light) | ? |
| C13 | Annotation text and arrows | ? |
| C14 | Footer and source text | ? |
| C15 | Country borders | ? |

Use the original Datawrapper settings wherever possible.

### Step B — Contrast checker

We will use the tool mentioned in your professor's example.

**[WebAIM Contrast Checker](https://webaim.org/resources/contrastchecker/)**

You will enter the foreground and background colours yourself and record the displayed ratios.

| Element | WCAG reference |
|---|---:|
| Normal text | 4.5:1 |
| Large text | 3:1 |
| Essential graphical elements | 3:1 |

Remember that your professor treats these thresholds as references. A result below the threshold requires consideration and justification.

### Step C — Colour-blind safety

After contrast testing, we will check:

- Protanopia
- Deuteranopia
- Tritanopia
- Grayscale readability
- Whether information depends exclusively on colour

### Step D — Alternative text and fixes

I will critique your findings, challenge any unsupported conclusions and help you document your decisions.

## 5. Your first task

**Open RQ1 in Datawrapper and send me the colour palette settings screenshot or the HEX codes for C1–C15.**

If you cannot find some colours, simply mark them as unknown.

We'll then identify exactly which colour combinations you need to test. We will also record this conversation in your AI-INDEX once the exercise is complete.

Exercise-11-Accessibility-Draft.md

* * *

**You:**

- **C1 (Lowest adoption interval):** `#E3F7D0` (Datawrapper settings)
- **C2 (Second interval):** `#B6E3BB` (Datawrapper settings)
- **C3 (Third interval):** `#75C8C5` (Datawrapper settings)
- **C4 (Fourth interval):** `#4BA8C9` (Datawrapper settings)
- **C5 (Fifth interval):** `#2989BD` (Datawrapper settings)
- **C6 (Sixth interval):** `#0A6AAD` (Datawrapper settings)
- **C7 (Highest adoption interval):** `#254B8C` (Datawrapper settings)
- **C8 (Non-EU countries):** `#F6F6F6` (Datawrapper settings)
- **C9 (Chart background):** `#FFFFFF` (Datawrapper settings)
- **C10 (Title and subtitle):** `#181818` (sampled from PNG; Datawrapper default theme)
- **C11 (Country labels - dark):** `#1B1B1B` with `#FFFFFF` halo (sampled from PNG; Datawrapper default theme)
- **C12 (Country labels - light):** `#FFFFFF` with dark halo (sampled from PNG; Datawrapper default theme)
- **C13 (Annotation text and arrows):** `#333333` (sampled from PNG)
- **C14 (Footer and source text):** `#656565` (sampled from PNG)
- **C15 (Country borders):** `#FFFFFF` (sampled from PNG)

* * *

**ChatGPT:**

Great. We have identified the RQ1 palette. Now let's proceed with **Exercise 11 — RQ1, Step 1: Contrast verification.**

One additional colour is needed: the dark halo surrounding white country labels (C12). Try to identify its HEX code as well.

## 1. Contrast testing

Open the [WebAIM Contrast Checker](https://webaim.org/resources/contrastchecker/).

Enter each foreground and background combination below and record the displayed contrast ratio.

### A. Text and annotations

| ID | Element | Foreground | Background | Reference | Ratio |
|---|---|---|---|---|---|
| T1 | Title and subtitle | `#181818` | `#FFFFFF` | 4.5:1 | ? |
| T2 | Dark labels against white halo | `#1B1B1B` | `#FFFFFF` | 4.5:1 | ? |
| T3 | Light labels against dark halo | `#FFFFFF` | Pending | 4.5:1 | ? |
| T4 | Annotation text | `#333333` | `#FFFFFF` | 4.5:1 | ? |
| T5 | Footer and source | `#656565` | `#FFFFFF` | 4.5:1 | ? |
| T6 | Annotation arrows on white | `#333333` | `#FFFFFF` | 3:1 | Same as T4 |

Also check the legend text if its colour differs from the title or subtitle.

### B. Map colours against white borders and background

Since the country borders and chart background are both white, you can reuse the same measurements.

| ID | Element | Foreground | Background | Reference | Ratio |
|---|---|---|---|---|---|
| M1 | Lowest interval | `#E3F7D0` | `#FFFFFF` | 3:1 | ? |
| M2 | Second interval | `#B6E3BB` | `#FFFFFF` | 3:1 | ? |
| M3 | Third interval | `#75C8C5` | `#FFFFFF` | 3:1 | ? |
| M4 | Fourth interval | `#4BA8C9` | `#FFFFFF` | 3:1 | ? |
| M5 | Fifth interval | `#2989BD` | `#FFFFFF` | 3:1 | ? |
| M6 | Sixth interval | `#0A6AAD` | `#FFFFFF` | 3:1 | ? |
| M7 | Highest interval | `#254B8C` | `#FFFFFF` | 3:1 | ? |
| M8 | Non-EU countries | `#F6F6F6` | `#FFFFFF` | 3:1* | ? |

\* Assess whether distinguishing non-EU countries from the background is essential to understanding the chart.

### C. Distinguishability between consecutive intervals

These are additional diagnostic comparisons to evaluate how easily readers can distinguish successive shades.

| ID | First colour | Second colour | Reference | Ratio |
|---|---|---|---|---|
| P1 | `#E3F7D0` | `#B6E3BB` | 3:1 | ? |
| P2 | `#B6E3BB` | `#75C8C5` | 3:1 | ? |
| P3 | `#75C8C5` | `#4BA8C9` | 3:1 | ? |
| P4 | `#4BA8C9` | `#2989BD` | 3:1 | ? |
| P5 | `#2989BD` | `#0A6AAD` | 3:1 | ? |
| P6 | `#0A6AAD` | `#254B8C` | 3:1 | ? |
| P7 | `#E3F7D0` | `#F6F6F6` | 3:1 | ? |

These comparisons do not automatically constitute WCAG failures, especially where white borders separate countries. We will assess their relevance after testing.

## 2. Important considerations

- Record the actual ratios without rounding them up.
- Do not change any colours yet.
- Keep the original chart as evidence of the before-check version.
- Distinguish sampled colours from colours obtained directly from Datawrapper.
- We will check any remaining local combinations, including halos and arrow endpoints, after these measurements.

**A failed contrast reference does not automatically mean you must redesign the chart.** Your professor explicitly allows justified exceptions.

## 3. Send me your results

You can simply reply using this format:

```text
Tool: WebAIM Contrast Checker

T1:
T2:
T3:
T4:
T5:

M1:
M2:
M3:
M4:
M5:
M6:
M7:
M8:

P1:
P2:
P3:
P4:
P5:
P6:
P7:
```

Once you've measured these, I will review your findings, challenge any questionable results and guide you through possible fixes while leaving the final design decisions to you.

Then we'll proceed to **Step 2 — Colour-blind safety**.

* * *

**You:**

T1: 17.75:1
T2: 17.22:1
T3: 20.62:1
T4: 12.63:1
T5: 5.82:1
T6: 12.63:1

M1: 1.13:1
M2: 1.42:1
M3: 1.94:1
M4: 2.71:1
M5: 3.88:1
M6: 5.7:1
M7: 8.52:1
M8: 1.08:1

P1:1.25:1
P2: 1.35:1
P3: 1.39:1
P4: 1.43:1
P5: 1.47:1
P6: 1.49:1
P7: 1.05:1

* * *

**ChatGPT:**

## RQ1 — Step 1: Contrast review

Based on your manually measured results, here is the accessibility assessment.

### A. Text and annotations

| ID | Element | Measured ratio | Reference | Result |
|---|---|---:|---:|---|
| T1 | Title and subtitle | 17.75:1 | 4.5:1 | ✅ Pass |
| T2 | Dark country labels | 17.22:1 | 4.5:1 | ✅ Pass |
| T3 | Light country labels | 20.62:1 | 4.5:1 | ✅ Pass |
| T4 | Annotation text | 12.63:1 | 4.5:1 | ✅ Pass |
| T5 | Footer and source | 5.82:1 | 4.5:1 | ✅ Pass |
| T6 | Annotation arrows on white | 12.63:1 | 3:1 | ✅ Pass |

All tested text and annotation combinations meet their respective references.

**One clarification:** What exact dark halo HEX code did you use for T3? We need it for reproducibility.

### B. Map colours against white borders and background

| ID | Element | Measured ratio | Reference | Result |
|---|---|---:|---:|---|
| M1 | Lowest interval | 1.13:1 | 3:1 | ❌ Below |
| M2 | Second interval | 1.42:1 | 3:1 | ❌ Below |
| M3 | Third interval | 1.94:1 | 3:1 | ❌ Below |
| M4 | Fourth interval | 2.71:1 | 3:1 | ❌ Below |
| M5 | Fifth interval | 3.88:1 | 3:1 | ✅ Pass |
| M6 | Sixth interval | 5.70:1 | 3:1 | ✅ Pass |
| M7 | Highest interval | 8.52:1 | 3:1 | ✅ Pass |
| M8 | Non-EU countries | 1.08:1 | 3:1 | ❌ Below |

**My critique:** The lightest intervals deserve particular attention. Small countries and coastlines may become difficult to distinguish against white, especially when the chart is reduced to fit the project PDF.

### C. Consecutive palette comparisons

| ID | Comparison | Measured ratio | Reference | Result |
|---|---|---:|---:|---|
| P1 | C1–C2 | 1.25:1 | 3:1 | ⚠️ Below |
| P2 | C2–C3 | 1.35:1 | 3:1 | ⚠️ Below |
| P3 | C3–C4 | 1.39:1 | 3:1 | ⚠️ Below |
| P4 | C4–C5 | 1.43:1 | 3:1 | ⚠️ Below |
| P5 | C5–C6 | 1.47:1 | 3:1 | ⚠️ Below |
| P6 | C6–C7 | 1.49:1 | 3:1 | ⚠️ Below |
| P7 | Lowest interval–Non-EU | 1.05:1 | 3:1 | ⚠️ Below |

These are diagnostic comparisons. We should avoid describing every consecutive palette comparison as a formal WCAG failure.

**P7 is particularly concerning.** Readers might confuse countries with the lowest reported AI adoption with countries outside the study scope.

---

## RQ1 — Step 2: Colour-blind safety

Now open your chart in Datawrapper and use its colour-blindness checking feature if available.

You can also use [Coblis — Color Blindness Simulator](https://www.color-blindness.com/coblis-color-blindness-simulator/) with your exported chart.

Test the following four views.

| Test | What to examine |
|---|---|
| Protanopia | Whether the seven intervals remain distinguishable |
| Deuteranopia | Whether green and blue shades remain distinguishable |
| Tritanopia | Whether blue and green intervals become confusing |
| Grayscale | Whether the progression remains understandable without hue |

### Questions for you

Please perform the checks yourself and answer these questions based on what you actually observe.

**Q1.** Which HEX code did you use for the dark halo in T3?

**Q2.** Did you use WebAIM for all the contrast measurements?

**Q3.** Which colour-blindness simulation tool did you use?

**Q4.** Under protanopia, can you distinguish all seven intervals? If not, which ones are difficult?

**Q5.** Under deuteranopia, can you distinguish all seven intervals?

**Q6.** Under tritanopia, can you distinguish all seven intervals?

**Q7.** In grayscale, can you distinguish the lowest adoption interval from non-EU countries?

**Q8.** Can you still identify Denmark and Romania as the highest and lowest countries without relying on colour?

**Q9.** Can you identify the adoption interval of every other EU country without relying exclusively on colour?

**Q10.** Are country borders and small countries such as Malta, Luxembourg and Cyprus sufficiently visible at the intended PDF display size?

You can also share screenshots of the simulations for additional critique.

Once you answer these questions, we'll move to **Step 3 — Alternative text** and **Step 4 — Fixes and justification**.

Don't modify the chart yet. Let's finish documenting the original version first.

* * *

**You:**

Q1: I used `#050505` as the dark halo HEX code behind the white (`#FFFFFF`) country labels in T3 (giving `20.62:1`).

Q2: Yes, I used the WebAIM Contrast Checker manually for all contrast measurements (`T1–T6`, `M1–M8`, and `P1–P7`).

Q3: I used Datawrapper's built-in colorblindness and grayscale simulator &#x20;

Q4: The overall progression from light to dark remains clear, though the lowest two intervals become very similar pale yellow-beige shades and are difficult to tell apart.

Q5:  Similar to protanopia, the upper blue intervals remain distinguishable, but the lightest green-yellow intervals blend closely together and look very close to the non-EU grey.

Q6: Under tritanopia, the blue hues shift toward teal/cyan and the darker upper intervals (`C5`, `C6`, `C7`) become much harder to separate from one another, while the lightest green-teal intervals (`C1`, `C2`) stay very pale. &#x20;

Q7: in grayscale the lowest adoption interval (`#E3F7D0`) and non-EU countries (`#F6F6F6`) look almost identical &#x20;

Q8: Yes, Denmark and Romania are still clearly identifiable without relying on color because they have direct text callouts and pointer arrows  &#x20;

Q9: **No**, for all other EU countries, readers must rely on color shading to determine which of the seven percentage intervals a country belongs to

Q10:&#x20;

- &#x20;At a reduced PDF page size, the **thin white country borders (`#FFFFFF`) and light-colored coastlines (especially Greece, Cyprus, and Romania) are faint against the white background**, and tiny countries like **Malta and Luxembourg** are small and harder to spot quickly.

* * *

**ChatGPT:**

## RQ1 — Step 2: Colour-blind safety completed

Your observations provide concrete evidence of accessibility limitations. We can now document the original chart's weaknesses and consider potential improvements.

### 2.1 Colour-blind safety assessment

**Tool:** Datawrapper's built-in colour-blindness and grayscale simulator.

| Simulation | Your observations | Assessment |
|---|---|---|
| Protanopia | The lowest two intervals appear very similar, although the overall progression remains visible. | ⚠️ Partial |
| Deuteranopia | The lightest intervals blend together and resemble non-EU countries. | ⚠️ Partial |
| Tritanopia | The three darkest intervals become difficult to distinguish. | ⚠️ Partial |
| Grayscale | The lowest interval and non-EU countries appear almost identical. | ❌ Issue identified |

### 2.2 Additional accessibility checks

| Check | Result |
|---|---|
| Avoids red–green opposition | ✅ Yes |
| Highest and lowest countries identifiable without colour | ✅ Yes |
| All countries' adoption intervals identifiable without colour | ❌ No |
| Country borders sufficiently visible | ❌ No |
| Small countries easily identifiable at PDF size | ❌ No |
| Overall light-to-dark progression preserved | ✅ Yes, with limitations |

**One correction before proceeding:** Please recheck T3 using `#FFFFFF` against `#050505` in WebAIM. The reported 20.62:1 appears inconsistent with that HEX combination. Keep your original measurement until you verify it.

---

## RQ1 — Step 3: Alternative text

Writing alternative text is explicitly **Allowed** under your professor's AI usage rules, provided you independently verify it.

### Short alternative text — Draft

> Choropleth map showing reported AI adoption among enterprises with 10 or more persons employed across the 27 EU member states in 2025. Denmark reported the highest adoption rate at 42.03%, while Romania reported the lowest at 5.21%. The EU-27 benchmark was 19.95%.

### Longer description — Draft

> The map presents the percentage of enterprises with 10 or more persons employed in non-financial sectors that used at least one artificial intelligence technology in 2025. Seven colour intervals represent adoption rates, progressing from light green for lower adoption to dark blue for higher adoption. Non-EU countries appear in grey.
>
> Denmark recorded the highest reported adoption rate (42.03%), while Romania recorded the lowest (5.21%). Both countries are identified through direct annotations and arrows. The published EU-27 benchmark is 19.95%. Small differences between countries may reflect survey sampling uncertainty.

These descriptions are based on your selected chart. A companion table containing all 27 country rates would additionally provide access to the information currently communicated through colour.

---

## RQ1 — Step 4: Potential fixes

Your professor requires you to fix accessibility problems or explain why you retained them.

I can suggest alternatives for comparison. **You must make and justify the final design decisions.**

### Issue 1 — Weak country borders

| Option | Potential benefit | Trade-off |
|---|---|---|
| A. Darker grey borders | Improved separation of light countries | May reduce separation against dark fills |
| B. Increase border thickness | Improved visibility at smaller sizes | May visually dominate small countries |
| C. Retain existing borders | Preserves current appearance | Accessibility limitation remains |

### Issue 2 — Similar colour intervals

| Option | Potential benefit | Trade-off |
|---|---|---|
| A. Reduce seven intervals to five | Greater potential separation | Less granular classification |
| B. Adjust the existing palette | Preserves seven intervals | Requires renewed testing |
| C. Retain seven intervals with supplementary information | Preserves existing classification | Requires additional space |

### Issue 3 — Reliance on colour

| Option | Potential benefit | Trade-off |
|---|---|---|
| A. Add percentages directly to countries | Direct access to values | Possible label overlap |
| B. Add an accompanying table of 27 countries | Accessible numerical alternative | Additional PDF space |
| C. Add country codes and a numbered classification key | Provides another identification method if class numbers appear on the map | Potential visual clutter |

Remember that during Exercise 7, you already rejected a version with overlapping country labels. That experience is relevant when evaluating these alternatives.

### Issue 4 — Small countries

- Add inset circles or markers.
- Add external labels with leader lines.
- Provide their values in an accompanying accessible table.

### Issue 5 — Non-EU countries resemble low-adoption countries

- Change the non-EU background colour.
- Use a pattern if supported.
- Remove the non-EU geographical context if it is unnecessary.
- Retain the existing context with an explicit supplementary identification method.

---

## Your decisions

Answer the following questions before making changes.

**Q11.** After rechecking T3, what ratio does WebAIM display?

**Q12.** Have you verified the short alternative text and longer description against your chart? Would you accept, modify or reject them?

**Q13.** How would you address the weak country borders, and why?

**Q14.** Would you retain seven intervals, reduce their number or change the palette? Why?

**Q15.** How would you ensure readers can access country-level information without relying exclusively on colour?

**Q16.** How would you address the visibility of Malta, Luxembourg and Cyprus?

**Q17.** How would you distinguish non-EU countries from countries in the lowest adoption interval?

You can propose your own solutions beyond the options above.

## Exercise 11 progress

| Requirement | RQ1 | RQ2 | RQ3 | RQ4 |
|---|---|---|---|---|
| Original chart identified | ✅ | ✅ | ✅ | ✅ |
| Contrast measurements | 🟡 | ⬜ | ⬜ | ⬜ |
| Colour-blind safety | ✅ | ⬜ | ⬜ | ⬜ |
| Alternative text verified | 🟡 | ⬜ | ⬜ | ⬜ |
| Fixes and justification | 🟡 | ⬜ | ⬜ | ⬜ |
| Final verification | ⬜ | ⬜ | ⬜ | ⬜ |

Once you answer Q11–Q17, we'll proceed with implementing and verifying your chosen RQ1 fixes.

* * *

**You:**

Q11:  it displays **`20.36:1`**, so I updated `T3` to **`20.36:1`**.
Q12: **Yes, I verified both the short alternative text and longer description against my chart and accept them**  
Q13:  **Datawrapper'**&#x73; choropleth template locks country borders to white (without a border-colour setting. However, by **darkening the lowest green palette stops**, the white borders around low-adoption countries  are now clearly visible against their darker fills, and I will document the locked white border setting as a known tool limitation.
Q14: keeping all 7 intervals while darkening the lightest green stops
Q15: **adding an accompanying 27-country reference table** alongside the map in the final report. Adding 27 numbers or arrows directly onto the map would cause severe visual clutter and label overlaps .
Q16: ll three small countries already have visible text labels (`Luxembourg`, `Malta`, `Cyprus`) on the map, and **darkening the lowest green shade** made `Cyprus` much more visible on the map  
Q17:Datawrapper's standard choropleth template does not let me change the default grey colour of non-EU countries. Instead, **darkening the lowest green interval** creates clear brightness contrast so low-adoption EU states no longer blend into non-EU neighbors, even in Grayscale

* * *

**ChatGPT:**

## RQ1 — Step 4: Fixes and justification

Your decisions are well justified, particularly the accompanying reference table, which addresses the reliance on colour without reintroducing the label-overlap problem you encountered during Exercise 7.

### 4.1 Decisions recorded

| Accessibility issue | Your decision | Status |
|---|---|---|
| Incorrect T3 measurement | Corrected to 20.36:1 | ✅ Verified |
| Alternative text | Reviewed and accepted | ✅ Completed |
| Weak white borders | Darkened the lightest green palette stops | 🔄 Retest required |
| Similar colour intervals | Retained seven intervals and adjusted the palette | 🔄 Retest required |
| Exclusive reliance on colour | Add a 27-country reference table | 🟡 Planned |
| Small-country visibility | Retain labels and improve fill visibility | 🔄 Retest required |
| Non-EU grey similarity | Darkened the lowest interval | 🔄 Retest required |

### 4.2 Draft report — Changes and justification

Based exclusively on your answers, this section can be written as follows:

> I retained the original seven adoption intervals and darkened the lightest green shades to improve the visibility of low-adoption countries against the white background and country borders.
>
> The Datawrapper choropleth template I used did not provide settings to change the white country borders or the default grey fill of non-EU countries. I therefore adjusted the adoption palette to improve visual separation while preserving the original classification.
>
> To address the dependence on colour, I decided to include a supplementary reference table containing the reported AI adoption rates of all 27 EU member states. Displaying every percentage directly on the map would introduce visual clutter and overlapping labels, a problem I had already encountered during earlier chart testing.
>
> I retained the country labels and the direct annotations identifying Denmark and Romania. Darkening the lowest adoption interval also improved the visibility of Cyprus.

Please verify this wording before we include it in the final report.

## 5. Final verification — RQ1

Before we close RQ1, we need evidence that your modifications actually improved accessibility.

### A. Updated colour palette

**Q18.** Provide the updated HEX codes.

| Colour | Original HEX | Updated HEX |
|---|---|---|
| C1 | `#E3F7D0` | ? |
| C2 | `#B6E3BB` | ? |
| C3 | `#75C8C5` | ? |
| C4 | `#4BA8C9` | ? |
| C5 | `#2989BD` | ? |
| C6 | `#0A6AAD` | ? |
| C7 | `#254B8C` | ? |

Write **unchanged** wherever applicable.

### B. Contrast remeasurement

**Q19.** Using WebAIM, repeat only the comparisons affected by your modifications.

For example, if you changed C1 and C2 only:

| ID | Comparison | Before | After |
|---|---|---:|---:|
| M1 | C1 against white | 1.13:1 | ? |
| M2 | C2 against white | 1.42:1 | ? |
| P1 | C1 against C2 | 1.25:1 | ? |
| P2 | C2 against C3 | 1.35:1 | ? |
| P7 | C1 against non-EU grey | 1.05:1 | ? |

Repeat any additional comparisons affected by other changed colours.

### C. Repeat colour-blindness simulations

**Q20.** After modifying the palette, what do you observe?

| Simulation | Your observations after fixes |
|---|---|
| Protanopia | ? |
| Deuteranopia | ? |
| Tritanopia | ? |
| Grayscale | ? |

### D. Final visual inspection

**Q21.** Does the revised palette still maintain a consistent light-to-dark progression across all seven intervals?

**Q22.** At the intended PDF display size, are country borders, coastlines and small countries sufficiently visible? Please double-check Luxembourg's label as well.

**Q23.** If some comparisons remain below 3:1, why do you consider the remaining limitations acceptable, given your supplementary table and other accessibility measures?

**Q24.** Do you accept the draft changes and justification section above, or would you modify anything?

**Q25.** Upload the updated RQ1 chart so I can critique the finished version, as encouraged by your professor.

---

**Important:** You do not need to force every consecutive shade to achieve 3:1. Your professor explicitly treats these thresholds as references. What matters is that you document the measurements, identify remaining limitations, implement reasonable improvements and justify your decisions.

Keep both chart versions for the accessibility report:

- `RQ1_before.webp`
- `RQ1_after.webp`

Once we complete this verification, we can finalize the RQ1 report block and move to **RQ2 — Connected Dot Plot**.

* * *

**You:**

![Image 1](https://chatgpt.com/backend-api/estuary/content?id=file_0000000046549210808cbdbd9ddd1c8c&ts=499572&p=fs&cid=1&sig=fb38efb01ae2dfce568c15ecbac5d9d928c02ece8d43a781b43bd35372844906&v=0)

M1: **1.41**:1  
M2: **1.89**:1  
P1: **1.33**:1  
P2: **1.02**:1  
P7: **1.31**:1  

Protanopia: Low-adoption EU countries now stand out clearly against the white background and grey non-EU neighbors, and the overall light-to-dark progression remains easy to follow.

Deuteranopia: The darkened lowest green interval no longer blends into the grey non-EU countries, keeping low-adoption EU member states clearly separated from non-EU territories.

Tritanopia: Low adoption countries remain clearly visible against white and grey, while the overall sequential progression stays readable.

Grayscale:  The lowest adoption interval is now noticeably darker than the light grey non-EU fill, solving the earlier grayscale confusion between low-adoption EU countries and non-EU neighbors.

Q21: Y**es**, the revised palette still maintains a smooth, consistent light-to-dark progression.

Q22: **Yes**, darkening the lowest green shade made the white borders and coastlines of `Romania`, `Bulgaria`, `Greece`, and `Cyprus` clearly visible against the white page at PDF display size.  

Q23: A sequential 7-step choropleth palette spanning from white (`21:1`) to dark navy cannot mathematically achieve `3:1` contrast between every adjacent shade without losing smooth visual continuity.  

Q24:Y **es, I accept the draft changes and justification wording**, it accurately reflects my design decisions, Datawrapper's border/non-EU constraints, and the addition of the 27-country reference table.

* * *

**ChatGPT:**

## RQ1 — Final accessibility review

I've reviewed your updated chart, `fig1_v4_after.webp`, alongside your measurements and simulation results.

The revised map demonstrates meaningful accessibility improvements. However, there are two points we should address before finalizing the report.

### 1. Before-and-after contrast comparison

| ID | Colour comparison | Before | After | Assessment |
|---|---|---:|---:|---|
| M1 | Lowest interval against white | 1.13:1 | 1.41:1 | Improved |
| M2 | Second interval against white | 1.42:1 | 1.89:1 | Improved |
| P1 | First against second interval | 1.25:1 | 1.33:1 | Improved |
| P2 | Second against third interval | 1.35:1 | 1.02:1 | ⚠️ Worsened |
| P7 | Lowest interval against non-EU grey | 1.05:1 | 1.31:1 | Improved |

All five comparisons remain below the 3:1 reference.

**My main concern is P2.** The second and third intervals now have almost identical relative luminance. They may remain distinguishable through hue under normal vision, but their distinction could disappear in grayscale.

Your overall light-to-dark progression can still be preserved while individual intervals remain difficult to distinguish. We should explicitly acknowledge this limitation.

### 2. Colour-blind safety — After modifications

Based on your independent simulations:

| Simulation | Result |
|---|---|
| Protanopia | Improved separation from non-EU territories and white background |
| Deuteranopia | Improved distinction between low-adoption countries and non-EU territories |
| Tritanopia | Overall sequential progression remains readable |
| Grayscale | Improved distinction between the lowest interval and non-EU grey |

The earlier difficulty distinguishing the darkest intervals under tritanopia should remain documented unless your retesting confirmed that it was resolved.

### 3. My visual critique of your updated chart

| Element | Assessment |
|---|---|
| Title and subtitle | ✅ Clear and informative |
| Legend | ✅ Readable and logically ordered |
| Denmark and Romania callouts | ✅ Understandable independently of colour |
| Low-adoption countries | ✅ Improved visibility |
| Luxembourg, Malta and Cyprus labels | ✅ Present |
| EU-27 benchmark | ✅ Explicitly stated |
| Sampling uncertainty note | ✅ Appropriate |
| Second and third intervals | ⚠️ Potential grayscale confusion |
| Country-level information without colour | 🟡 Supplementary table required to fulfil your chosen solution |

I would also double-check the source line's contrast. It appears lighter than the italic sampling uncertainty note in your uploaded chart. If they use different HEX codes, measure them separately.

### 4. Correction to your Q23 justification

Your mathematical reasoning is valid in principle. However, white itself does not have a contrast ratio of 21:1. That is the maximum contrast ratio between pure black and pure white.

I suggest the following wording for your report:

> I retained the seven-interval sequential palette because it preserves the level of detail intended for geographical comparison. Achieving a contrast ratio of 3:1 between every consecutive interval is mathematically impossible within a strictly ordered seven-step luminance scale, given the maximum black-to-white contrast ratio of 21:1.
>
> Although several comparisons remain below the WCAG reference, darkening the lowest intervals improved their visibility against the white background and non-EU territories. The contrast between the second and third intervals decreased to 1.02:1, which remains a limitation, particularly in grayscale. To provide an alternative to colour-based interpretation, I will include a supplementary reference table containing the reported adoption rates of all 27 EU member states.

This acknowledges both improvements and remaining limitations without overstating accessibility.

---

## 5. Final questions before closing RQ1

**Q26.** What are the updated HEX codes for C1 and C2? Are C3–C7 unchanged?

**Q27.** In grayscale, can you distinguish the second interval (10.5–15.7%) from the third interval (15.7–21.0%)? Please specifically check these two.

**Q28.** Under tritanopia, are the three darkest intervals still difficult to distinguish?

**Q29.** Does the source line use the same HEX code as the sampling uncertainty note? If different, provide its HEX code and WebAIM contrast ratio.

**Q30.** Do you accept the revised Q23 justification above, including the explicit acknowledgment of the P2 limitation?

## Current progress

| RQ1 requirement | Status |
|---|---|
| Original chart | ✅ Completed |
| Manual contrast measurements | ✅ Completed for recorded pairs |
| Colour-blindness simulations | ✅ Completed |
| Alternative text | ✅ Verified and accepted |
| Longer description | ✅ Verified and accepted |
| Design modifications | ✅ Implemented |
| Updated chart | ✅ Received and reviewed |
| Remaining accessibility limitations | 🟡 Final clarification |
| Supplementary reference table | 🟡 Planned for project PDF |

**You do not need to redesign the entire map again at this stage.** Your professor permits justified exceptions, and documenting the remaining limitations honestly is an important part of this exercise.

After these five answers, we can close the RQ1 accessibility assessment and proceed to RQ2.

* * *

**You:**

**Q26:** My updated HEX codes are **`C1 = #BCE59C`** and **`C2 = #9BC7A0`**, while **`C3` through `C7` (`#75C8C5`, `#4BA8C9`, `#2989BD`, `#0A6AAD`, `#254B8C`) remained unchanged**. *(Updated WebAIM ratios against `#FFFFFF`: `M1 = 1.41:1`, `M2 = 1.89:1`, `P1 (C1 vs C2) = 1.34:1`, `P2 (C2 vs C3) = 1.02:1`, `P7 (C1 vs Non-EU #F6F6F6) = 1.30:1`.)*
**Q27 (Grayscale check on 2nd vs. 3rd interval):** After checking the grayscale view specifically on the **second interval (`10.5%–15.7%`, `#9BC7A0`)** and **third interval (`15.7%–21.0%`, `#75C8C5`)**, they look **nearly identical in grayscale** (matching their `1.02:1` contrast ratio), so readers cannot reliably separate those two intervals without colour or the accompanying 27-country table.
**Q28 (Tritanopia check on the 3 darkest intervals):** **Yes**, under tritanopia the **three darkest upper intervals (`26.3%–31.5%`, `31.5%–36.8%`, and `≥ 36.8%`) are not difficult to distinguish from one another**, though Denmark (`42.03%`) remains clearly identified by its direct arrow callout and all exact values will appear in the supplementary table.
**Q29 (Source line HEX and contrast):** **No, the bottom source/byline line uses a lighter grey than the italic sampling uncertainty note (`#656565`)**—it uses **`#767676`**, which gives a WebAIM contrast ratio of **`4.6:1`** against `#FFFFFF` (passing the `4.5:1` WCAG reference for normal text).
**Q30:** **Yes, I accept the revised Q23 justification wording**, including the corrected explanation of the 21:1 black-to-white range and the explicit acknowledgment of the `1.02:1` limitation between the second and third intervals.

* * *

**ChatGPT:**

## RQ1 — Accessibility assessment documented ✅

I've updated your accessibility report with your verified measurements, simulation results, accepted alternative text and design justifications.

### Final findings recorded

- Corrected P1 to **1.34:1** and P7 to **1.30:1**.
- Recorded the source line separately at **4.60:1**, passing the normal-text reference.
- Documented the remaining grayscale limitation between C2 and C3.
- Recorded that you could distinguish the three darkest intervals during your final tritanopia inspection.
- Included your accepted seven-interval justification.

**Remaining RQ1 tasks before submission:**

- Measure the annotation arrow against Romania's updated fill (`#333333` against `#BCE59C`) and any other distinct backgrounds it crosses.
- Include the 27-country reference table in your project PDF.
- Include the verified alternative text and revised chart.
- Keep both chart exports in the repository's `tests` folder.

We can proceed to RQ2 now.

---

# RQ2 — Connected Dot Plot

**Selected chart:** `RQ2_DW_V4.webp`  
**Tool:** Datawrapper  
**Title:** Reported Enterprise AI Adoption By Company Size Across EU Member States (2025)

## Step 1 — Identify colours

Open your selected RQ2 chart in Datawrapper and provide the following HEX codes.

| ID | Element | HEX code |
|---|---|---|
| C1 | Small enterprises (10–49) | ? |
| C2 | Medium enterprises (50–249) | ? |
| C3 | Large enterprises (250+) | ? |
| C4 | Horizontal connecting lines | ? |
| C5 | Chart background | ? |
| C6 | Title and subtitle | ? |
| C7 | Country names | ? |
| C8 | Legend text | ? |
| C9 | X-axis percentage labels | ? |
| C10 | Vertical gridlines | ? |
| C11 | Horizontal gridlines | ? |
| C12 | Footer explanatory note | ? |
| C13 | Source and author text | ? |
| C14 | Dot outlines, if present | ? |

For semi-transparent elements, sample the displayed colour against the actual background.

## Initial accessibility critique

From your selected Exercise 7 export, I identified four potential concerns.

| Element | Potential issue |
|---|---|
| Small-enterprise dots | Light orange against white |
| Enterprise size differentiation | All three categories use circular markers |
| Connecting lines | Light grey against white |
| X-axis percentages | Potentially insufficient text contrast |

These are preliminary observations. Your manual measurements will establish which issues require attention.

**For now, send me C1–C14 only.** We'll identify the necessary contrast comparisons afterward, following the same process as RQ1.

### Exercise 11 progress

| Chart | Status |
|---|---|
| RQ1 — Choropleth | 🟢 Documented, minor verification pending |
| RQ2 — Connected dot plot | 🟡 In progress |
| RQ3 — Line chart | ⚪ Pending |
| RQ4 — Heatmap | ⚪ Pending |
| Final accessibility report | 🟡 In progress |

Exercise-11-Accessibility-Draft.md

* * *

**You:**

**C1: Small enterprises (10–49):** `#FCB229` 
**C2: Medium enterprises (50–249):** `#B8542D` 
**C3: Large enterprises (250+):** `#842C00` 
**C4: Horizontal connecting lines:** `#CCCCCC` 
**C5: Chart background:** `#FFFFFF` 
**C6: Title and subtitle:** `#181818` 
**C7: Country names:** `#333333` 
**C8: Legend text:** `#333333` 
**C9: X-axis percentage labels:** `#888888`
**C10: Vertical gridlines:** `#E6E6E6`
**C11: Horizontal gridlines:** `#EEEEEE`
**C12: Footer explanatory note:** `#656565` 
**C13: Source and author text:** `#767676` 
**C14: Dot outlines, if present:** `None `

* * *

**ChatGPT:**

## RQ2 — Step 1: Contrast verification

We have identified all 14 colour specifications. Since your dots have no outlines, we need to check their contrast against both the white background and the grey connecting lines.

Use the [WebAIM Contrast Checker](https://webaim.org/resources/contrastchecker/) again.

### A. Text elements

Some colour combinations have already been manually verified during RQ1. We can reuse those measurements because the HEX combinations are identical.

| ID | Element | Foreground | Background | Reference | Ratio |
|---|---|---|---|---|---|
| T1 | Title and subtitle | `#181818` | `#FFFFFF` | 4.5:1 | 17.75:1 ✅ |
| T2 | Country names | `#333333` | `#FFFFFF` | 4.5:1 | 12.63:1 ✅ |
| T3 | Legend text | `#333333` | `#FFFFFF` | 4.5:1 | 12.63:1 ✅ |
| T4 | X-axis percentages | `#888888` | `#FFFFFF` | 4.5:1 | ? |
| T5 | Footer note | `#656565` | `#FFFFFF` | 4.5:1 | 5.82:1 ✅ |
| T6 | Source and author | `#767676` | `#FFFFFF` | 4.5:1 | 4.60:1 ✅ |

### B. Dots against the white background

These comparisons also cover the legend markers.

| ID | Element | Foreground | Background | Reference | Ratio |
|---|---|---|---|---|---|
| D1 | Small enterprises | `#FCB229` | `#FFFFFF` | 3:1 | ? |
| D2 | Medium enterprises | `#B8542D` | `#FFFFFF` | 3:1 | ? |
| D3 | Large enterprises | `#842C00` | `#FFFFFF` | 3:1 | ? |

### C. Dots against connecting lines

| ID | Element | Foreground | Background | Reference | Ratio |
|---|---|---|---|---|---|
| D4 | Small enterprises | `#FCB229` | `#CCCCCC` | 3:1 | ? |
| D5 | Medium enterprises | `#B8542D` | `#CCCCCC` | 3:1 | ? |
| D6 | Large enterprises | `#842C00` | `#CCCCCC` | 3:1 | ? |

### D. Connecting lines and gridlines

| ID | Element | Foreground | Background | Reference | Ratio |
|---|---|---|---|---|---|
| L1 | Connecting lines | `#CCCCCC` | `#FFFFFF` | 3:1 | ? |
| L2 | Vertical gridlines | `#E6E6E6` | `#FFFFFF` | 3:1* | ? |
| L3 | Horizontal gridlines | `#EEEEEE` | `#FFFFFF` | 3:1* | ? |
| L4 | Connector against vertical gridlines | `#CCCCCC` | `#E6E6E6` | 3:1* | ? |
| L5 | Connector against horizontal gridlines | `#CCCCCC` | `#EEEEEE` | 3:1* | ? |

\* We will assess whether these elements are essential to understanding the chart or supplementary visual guides.

### E. Dots against gridlines

Include these comparisons wherever the dots directly touch the gridlines.

| ID | Foreground | Background | Reference | Ratio |
|---|---|---|---|---|
| G1 | `#FCB229` | `#E6E6E6` | 3:1 | ? |
| G2 | `#B8542D` | `#E6E6E6` | 3:1 | ? |
| G3 | `#842C00` | `#E6E6E6` | 3:1 | ? |
| G4 | `#FCB229` | `#EEEEEE` | 3:1 | ? |
| G5 | `#B8542D` | `#EEEEEE` | 3:1 | ? |
| G6 | `#842C00` | `#EEEEEE` | 3:1 | ? |

You can write `N/A` if a particular combination does not occur.

## Send me your results

```text
Tool: WebAIM Contrast Checker

T4:

D1:
D2:
D3:
D4:
D5:
D6:

L1:
L2:
L3:
L4:
L5:

G1:
G2:
G3:
G4:
G5:
G6:
```

**Do not modify the chart yet.** We'll first document the original contrast results, then perform colour-blindness simulations.

For RQ2, we will pay particular attention to whether readers can distinguish the three enterprise sizes without relying exclusively on colour, since all three categories currently use circles.

* * *

**You:**

T4: **3.54**:1  
D1: **1.81**:1  
D2: **1.81**:1  
D3: **8.96**:1  
D4: **1.13**:1  
D5: **3.01**:1  
D6: **5.58**:1  
L1: **1.6**:1  
L2: **1.24**:1  
L3: **1.16**:1  
L4: **1.28**:1  
L5:**1.38**:1  
G1: **1.45**:1  
G2: **3.87**:1  
G3: **7.18**:1  
G4:**1.56**:1  
G5:**4.16**:1  
G6:**7.73**:1

* * *

**ChatGPT:**

## RQ2 — Step 1: Contrast review

I've reviewed your measurements against the course's WCAG references. There is one measurement that needs rechecking before we finalize this section.

### A. Text elements

| ID | Element | Measured ratio | Reference | Result |
|---|---|---:|---:|---|
| T1 | Title and subtitle | 17.75:1 | 4.5:1 | ✅ Pass |
| T2 | Country names | 12.63:1 | 4.5:1 | ✅ Pass |
| T3 | Legend text | 12.63:1 | 4.5:1 | ✅ Pass |
| T4 | X-axis percentages | 3.54:1 | 4.5:1 | ❌ Below |
| T5 | Footer note | 5.82:1 | 4.5:1 | ✅ Pass |
| T6 | Source and author | 4.60:1 | 4.5:1 | ✅ Pass |

### B. Dots against background and connecting lines

| ID | Element | Measured ratio | Reference | Result |
|---|---|---:|---:|---|
| D1 | Small on white | 1.81:1 | 3:1 | ❌ Below |
| D2 | Medium on white | 1.81:1 | 3:1 | ⚠️ Recheck |
| D3 | Large on white | 8.96:1 | 3:1 | ✅ Pass |
| D4 | Small on connector | 1.13:1 | 3:1 | ❌ Below |
| D5 | Medium on connector | 3.01:1 | 3:1 | ✅ Pass |
| D6 | Large on connector | 5.58:1 | 3:1 | ✅ Pass |

**Correction needed — D2:** You reported the same ratio for D1 and D2. However, the medium-enterprise colour is considerably darker, and your D5, G2 and G5 measurements suggest that D2 may be a transcription error.

Please independently recheck `#B8542D` against `#FFFFFF`.

### C. Connecting lines and gridlines

| ID | Element | Measured ratio | Reference | Result |
|---|---|---:|---:|---|
| L1 | Connecting lines on white | 1.60:1 | 3:1 | ❌ Below |
| L2 | Vertical gridlines on white | 1.24:1 | 3:1 | ⚠️ Below |
| L3 | Horizontal gridlines on white | 1.16:1 | 3:1 | ⚠️ Below |
| L4 | Connector on vertical gridlines | 1.28:1 | 3:1 | ⚠️ Below |
| L5 | Connector on horizontal gridlines | 1.38:1 | 3:1 | ⚠️ Below |

We will assess whether the gridlines and connecting lines are essential for understanding the chart before deciding which changes are necessary.

### D. Dots against gridlines

| ID | Element | Measured ratio | Reference | Result |
|---|---|---:|---:|---|
| G1 | Small on vertical gridline | 1.45:1 | 3:1 | ❌ Below |
| G2 | Medium on vertical gridline | 3.87:1 | 3:1 | ✅ Pass |
| G3 | Large on vertical gridline | 7.18:1 | 3:1 | ✅ Pass |
| G4 | Small on horizontal gridline | 1.56:1 | 3:1 | ❌ Below |
| G5 | Medium on horizontal gridline | 4.16:1 | 3:1 | ✅ Pass |
| G6 | Large on horizontal gridline | 7.73:1 | 3:1 | ✅ Pass |

## 2. My preliminary critique

Three areas deserve particular attention before deciding on modifications.

| Issue | Priority | Reason |
|---|---|---|
| Small-enterprise markers | High | Below the reference against every tested adjacent colour |
| X-axis percentage labels | High | Readers need these to estimate adoption rates |
| Identical circular markers | High | Enterprise size identification may depend exclusively on colour |
| Connecting lines | Medium | They communicate the range within each country |
| Gridlines | Lower | They may serve as supplementary reading guides |

These are preliminary priorities for your consideration. The final design decisions remain yours.

---

# RQ2 — Step 2: Colour-blind safety

Open Datawrapper's built-in colour-blindness simulator and examine the original RQ2 chart under each simulation.

Please answer the following questions based on your observations.

### Measurement verification

**Q1.** What is the corrected D2 ratio for `#B8542D` against `#FFFFFF`?

### Colour-blindness simulations

**Q2.** Under protanopia, can you distinguish the small, medium and large enterprise markers? Which colours, if any, become difficult to separate?

**Q3.** Under deuteranopia, do the three orange shades remain distinguishable?

**Q4.** Under tritanopia, do any enterprise-size categories become difficult to distinguish?

**Q5.** Under grayscale, can you reliably distinguish all three marker categories?

### Independent visual encoding

**Q6.** If the colours were removed entirely and all markers were identical black circles, could a reader identify which marker represents each enterprise size? Explain how.

**Q7.** Check all 27 countries and the EU-27 aggregate row. Does the following positional order hold in every row, without exception?

- Leftmost marker — Small enterprises
- Middle marker — Medium enterprises
- Rightmost marker — Large enterprises

**Q8.** Are there any countries where two markers overlap or appear too close together at the intended PDF display size?

### Readability

**Q9.** At the intended PDF display size, can you comfortably read the X-axis percentage labels?

**Q10.** Are the small-enterprise markers clearly visible against the white background and grey connecting lines?

**Q11.** If the connecting lines and gridlines were removed, would readers still be able to understand the chart and compare the three enterprise sizes? Explain separately for connecting lines and gridlines.

---

Once you answer these questions, we'll proceed to **alternative text, possible accessibility improvements and your final design decisions**.

Keep the original RQ2 chart unchanged until we finish this assessment.

* * *

**You:**

Q1: After rechecking `#B8542D` against `#FFFFFF` in WebAIM, the corrected contrast ratio for **D2** is **`4.83:1`** (which passes the `3:1` reference for graphical elements) &#x20;



Q2: Under protanopia, yes i can distinguish all enterprise markers



Q3: yes



Q4: yes



Q5: yes



Q6: **Yes, readers can still identify which dot belongs to each enterprise size in every row**, because the three size classes follow a strict, consistent **left to right order** (`Small` leftmost → `Medium` middle → `Large` rightmost) matching the top legend order.



Q7: yes



Q8: no, in Romania the small and medium points are near but not overlapping



Q9: yes



Q10: yes



Q11:

-

* **Connecting lines:** Removing them would make it harder for readers to quickly see the **within-country adoption spread/gap** and group the three dots belonging to the same country across long horizontal distances, so keeping them helps comprehension.
* **Gridlines:** Removing the subtle vertical/horizontal gridlines would still leave the chart fully understandable, as they only act as **secondary reading guides** to help trace values down to the X-axis and align country names across rows.

* * *

**ChatGPT:**

## RQ2 — Step 2: Colour-blind safety assessment

Your corrected D2 measurement of **4.83:1** meets the 3:1 reference for graphical elements.

Your observation about the consistent positional ordering is particularly important because it provides a secondary visual encoding independent of colour.

### 2.1 Colour-blindness simulation results

**Tool:** Datawrapper's built-in colour-blindness and grayscale simulator.

| Simulation | Your observations | Assessment |
|---|---|---|
| Protanopia | All three enterprise-size markers remain distinguishable. | ✅ Pass |
| Deuteranopia | All three shades remain distinguishable. | ✅ Pass |
| Tritanopia | Requires clarification of your Q4 response. | 🟡 Pending |
| Grayscale | All three marker categories remain distinguishable. | ✅ Pass |

### 2.2 Independent visual encoding

| Accessibility check | Result |
|---|---|
| Avoids red–green opposition | ✅ Yes |
| Enterprise sizes distinguishable independently of colour | ✅ Through consistent position |
| Positional ordering verified across all 28 rows | ✅ Yes |
| Markers overlap at PDF display size | ✅ No overlap |
| Romanian markers remain distinguishable | ✅ Yes |
| X-axis percentages readable during visual inspection | ✅ Yes |
| Small-enterprise markers visible during visual inspection | ✅ Yes |

### 2.3 My critique

Although you verified the consistent positional ordering, a reader encountering the chart for the first time may not immediately realize that this ordering applies to every row.

A possible improvement is to explicitly explain the ordering in the chart's footer.

> Within each country and the EU-27 aggregate, dots from left to right represent small, medium and large enterprises, respectively.

This would reinforce accessibility without requiring different marker shapes, provided the ordering remains consistent in the final chart.

---

## RQ2 — Step 3: Alternative text

### Short alternative text — Draft

> Connected dot plot comparing reported AI adoption rates among small, medium and large enterprises across the 27 EU member states and the EU-27 aggregate in 2025. In every row, small enterprises appear on the left, medium enterprises in the middle and large enterprises on the right.

### Longer description — Draft

> The chart displays the percentage of enterprises using at least one AI technology in 2025 across 27 EU member states and the EU-27 aggregate.
>
> Countries are arranged vertically in descending order of reported AI adoption among large enterprises. The horizontal axis represents adoption rates as percentages.
>
> Each row contains three circular markers representing small enterprises (10–49 persons employed), medium enterprises (50–249 persons employed) and large enterprises (250 or more persons employed). The markers consistently follow this left-to-right order across all rows.
>
> Horizontal grey lines connect the markers to illustrate the range of reported adoption rates within each country. The EU-27 aggregate is included as a separate reference row.

Please verify both descriptions against your finished chart. We can also include exact EU-27 percentages once you independently provide and verify them.

---

## RQ2 — Step 4: Potential accessibility fixes

### Issue 1 — Small-enterprise markers

Your measurements show that these markers remain below the graphical contrast reference against every tested adjacent colour.

| Comparison | Current ratio | Reference |
|---|---:|---:|
| White background | 1.81:1 | 3:1 |
| Connecting line | 1.13:1 | 3:1 |
| Vertical gridline | 1.45:1 | 3:1 |
| Horizontal gridline | 1.56:1 | 3:1 |

Possible improvements:

- Darken the small-enterprise orange.
- Add a contrasting marker outline if Datawrapper supports it.
- Retain the existing colour with a documented justification and additional accessible encoding.

Remember to check whether darkening the orange makes it harder to distinguish from the medium-enterprise colour.

### Issue 2 — X-axis percentage labels

Current contrast: **3.54:1**, below the 4.5:1 reference.

Possible improvements:

- Darken the X-axis text.
- Increase its size if the tool permits.
- Document any template limitations if customization is unavailable.

Your visual inspection confirms that you can read the labels, but the measured limitation still needs acknowledgment.

### Issue 3 — Connecting lines

Current contrast: **1.60:1**, below the 3:1 reference.

Your explanation establishes that connecting lines contribute to understanding the within-country adoption spread.

Possible improvements:

- Darken the connecting lines.
- Increase their thickness.
- Retain their current appearance with a justification explaining how the marker positions independently communicate the range.

### Issue 4 — Gridlines

Your justification for retaining subtle gridlines is reasonable because you independently established that the chart remains understandable without them.

Suggested report wording based on your observations:

> I retained the light horizontal and vertical gridlines despite their contrast ratios falling below the 3:1 reference. They serve as secondary reading guides for tracing values to the horizontal axis and aligning country names with their corresponding markers. The enterprise-size comparisons remain understandable through marker positions and axis labels without relying on the gridlines.

---

## Your decisions

**Q12.** Your answer to Q4 was "yes", but the question asked whether any categories became difficult to distinguish. Under tritanopia, are all three categories distinguishable, or did you experience difficulty?

**Q13.** Do you accept the proposed short alternative text and longer description after verifying them?

**Q14.** What are the exact verified EU-27 adoption percentages for small, medium and large enterprises in your RQ2 data?

**Q15.** Would you add the explicit left-to-right ordering explanation to your chart footer? Why?

**Q16.** How will you address the low contrast of the small-enterprise markers?

**Q17.** How will you address the X-axis percentage labels?

**Q18.** How will you address the connecting lines, considering their role in communicating the adoption spread?

**Q19.** Do you accept the proposed justification for retaining the existing gridlines?

Once you make these decisions, implement your chosen changes and keep the original export for comparison. We will then remeasure only the affected colour combinations.

### RQ2 progress

| Requirement | Status |
|---|---|
| Original chart identified | ✅ Completed |
| Manual contrast measurements | ✅ Completed |
| Colour-blind safety | 🟡 One clarification |
| Independent visual encoding | ✅ Verified |
| Alternative text | 🟡 Awaiting verification |
| Fixes and justification | 🟡 Awaiting decisions |
| Final verification | ⬜ Pending |

* * *

**You:**

Q12: i didn't have any problem in distinguisihing any category
Q13: yes
Q14:  **Small (10–49):** `17.01%` **Medium (50–249):** `30.40%` **Large (250+):** `55.03%`
Q15: **Yes, I will add the explicit left-to-right ordering note to the footer**  
Q16: I think there is no problem with the small-enterprise markers color
Q17: i can't change the colors of axis percentage labels, but they are looking ok.
Q18: same problem as above, this is limited by datawrapper
Q19:**Yes, I accept the proposed justification for retaining the existing subtle gridlines**, they serve purely as secondary reading guides to align country names and percentages while keeping the focus on the data markers, so forcing them to `3:1` contrast would create unnecessary visual clutter.

* * *

**ChatGPT:**

## RQ2 — Accessibility assessment documented ✅

I've updated your report with your measurements, colour-blindness tests, verified alternative text, EU-27 percentages and design decisions.

### 1. Final decisions recorded

| Accessibility issue | Your decision | Assessment |
|---|---|---|
| Colour-blind simulations | All four simulations passed your visual inspection | ✅ Verified |
| Identical circular markers | Add explicit positional explanation | 🟡 Planned |
| Small-enterprise markers | Retain existing colour | ⚠️ Limitation documented |
| X-axis percentages | Retain due to template limitations | ⚠️ Limitation documented |
| Connecting lines | Retain due to template limitations | ⚠️ Limitation documented |
| Gridlines | Retain as secondary reading guides | ✅ Justified |
| Alternative text | Reviewed and accepted | ✅ Completed |

### 2. My final critique

I accept your justification for retaining the gridlines and documenting Datawrapper's customization limitations.

However, I would challenge your Q16 statement that there is no problem with the small-enterprise markers. Your personal visual inspection was successful, but the measured contrast remains below the reference in every tested combination.

I've therefore documented your decision more accurately:

> I retained the small-enterprise colour because I could see the markers at PDF size in my tests. Their contrast remains below 3:1 against every tested background, particularly the connector (1.13:1). Position helps readers identify a visible marker, but some readers may still miss it.

This preserves your decision while acknowledging the accessibility limitation.

### 3. Verified EU-27 reference values

| Enterprise size | AI adoption in 2025 |
|---|---:|
| Small (10–49) | 17.01% |
| Medium (50–249) | 30.40% |
| Large (250+) | 55.03% |

These have been included in your report.

## 4. Final modification required for RQ2

Add the following sentence to your existing Datawrapper footer:

> In every row, the dots represent small, medium and large enterprises from left to right.

You can use this complete revised footer:

> Countries are ordered from highest to lowest by large-enterprise AI adoption. In every row, dots represent small, medium and large enterprises from left to right. Horizontal grey lines represent the range of adoption rates within each country. EU-27 represents the European Union aggregate.

### Final questions

**Q20.** Do you accept the revised justification for retaining the small-enterprise marker colour?

**Q21.** After adding the footer, is the complete text readable at your intended PDF display size?

**Q22.** Does the new footer retain the same `#656565` colour against `#FFFFFF`? If so, your existing 5.82:1 measurement remains applicable.

**Q23.** Upload the updated RQ2 chart for final visual critique.

You don't need to repeat the previous colour-blindness simulations if the only modification is adding explanatory text and the existing graphical elements remain unchanged.

## Exercise 11 progress

| Chart | Status |
|---|---|
| RQ1 — Choropleth | 🟢 Documented, minor verification pending |
| RQ2 — Connected dot plot | 🟡 Final footer verification |
| RQ3 — Line chart | ⬜ Pending |
| RQ4 — Heatmap | ⬜ Pending |
| Accessibility report | 🟡 Two chart assessments documented |

After Q20–Q23, we'll proceed to **RQ3 — Line chart**.

Exercise-11-Accessibility-Draft.md

* * *

**You:**

![Image 1](https://chatgpt.com/backend-api/estuary/content?id=file_00000000d8cc9210b96b3892293069ad&ts=499572&p=fs&cid=1&sig=3667b98a2b599a64078df50ff763323970cae300ffb07c854e3b3824133fd437&v=0)

- **Updated Medium (`C2`) colour:** I also slightly adjusted the Medium-enterprise (`50–249`) dot colour to **`#CF683F`** (retaining `#FCB229` for Small and `#842C00` for Large), giving updated WebAIM ratios of **`3.67:1`** against white (`D2`), **`2.29:1`** against the connecting line (`D5`), **`2.94:1`** against vertical gridlines (`G2`), and **`3.16:1`** against horizontal gridlines (`G5`).
- **Q20:** **Yes, I accept the revised justification for retaining the small-enterprise marker colour**—it accurately balances my visual inspection at PDF size with the measured contrast ratios (`< 3:1`) and acknowledges that some readers may still find those light markers subtle.
- **Q21:** **Yes, after adding the left-to-right ordering sentence to the footer, the complete four-sentence text wraps cleanly and remains fully readable at my intended PDF display size.**
- **Q22:** **Yes, the updated footer retains the exact same `#656565` grey text colour against `#FFFFFF`**, so the existing **`5.82:1`** WebAIM contrast ratio (passing the `4.5:1` reference) remains valid.

* * *

**ChatGPT:**

## RQ2 — Final visual review

I've reviewed your updated chart and incorporated the new measurements into your report.

### 1. Before-and-after contrast comparison

Your medium-enterprise colour changed from `#B8542D` to `#CF683F`.

| ID | Comparison | Before | After | Result |
|---|---|---:|---:|---|
| D2 | Medium against white | 4.83:1 | 3.67:1 | ✅ Pass |
| D5 | Medium against connector | 3.01:1 | 2.29:1 | ❌ Below |
| G2 | Medium against vertical gridlines | 3.87:1 | 2.94:1 | ❌ Below |
| G5 | Medium against horizontal gridlines | 4.16:1 | 3.16:1 | ✅ Pass |

**My concern:** The new colour reduces contrast in all four comparisons, introducing two additional results below the reference. From a contrast perspective, the original medium colour performed better.

### 2. Visual critique of the updated chart

| Element | Assessment |
|---|---|
| Title and subtitle | ✅ Clear |
| Legend and enterprise-size definitions | ✅ Clear |
| Left-to-right positional explanation | ✅ Successfully implemented |
| Footer readability | ✅ Verified by you |
| Footer contrast | ✅ 5.82:1 |
| Marker overlap | ✅ No visible overlap |
| Romania's adjacent markers | ✅ Distinguishable |
| Small-enterprise markers | ⚠️ Documented limitation |
| Medium-enterprise markers | ⚠️ Reduced contrast |
| X-axis labels | ⚠️ Documented limitation |

The updated footer is a meaningful improvement. Readers now have an explicit way to identify enterprise sizes independently of colour.

One additional observation: the revised X-axis displays `0, 10, 20…80` without percentage symbols. The subtitle explains the unit, but restoring percentage symbols would improve immediate readability if Datawrapper permits it.

### 3. Remaining verification

Because you also changed the medium-enterprise colour, the original colour-blindness simulation results cannot automatically be applied to this revised palette.

Please answer these final questions.

**Q24.** Why did you change the medium-enterprise colour from `#B8542D` to `#CF683F`? What improvement were you trying to achieve?

**Q25.** Considering the reduced contrast, would you retain the new medium colour or restore the original one? Explain your decision.

**Q26.** If retaining the updated colour, repeat Datawrapper's simulations and provide your observations.

| Simulation | Can you distinguish all three categories? |
|---|---|
| Protanopia | ? |
| Deuteranopia | ? |
| Tritanopia | ? |
| Grayscale | ? |

**Q27.** Was removing the percentage symbols from the X-axis intentional?

You have already completed the other RQ2 checks. Once these points are resolved, we can close its assessment and proceed directly to **RQ3 — Line chart**.

Exercise-11-Accessibility-Draft.md

* * *

**You:**

**Q24:** When recreating the chart in Datawrapper, I adjusted the Medium-enterprise colour to **`#CF683F`** to try to give slightly more visual separation between Medium (`50–249`) and the dark brown Large (`250+`, `#842C00`) dots.

Q25:i am retaining new medium color, because it is giving better distinguish between different enterprise-size

Q26: yes, all color blindness and grayscale test are passed

Q27: it was my mistake, i fixed it

* * *

**ChatGPT:**

## RQ2 — Accessibility assessment completed ✅

I've updated your report with your final design decisions and repeated colour-blindness simulation results.

### Final decisions recorded

| Requirement | Status |
|---|---|
| Manual contrast measurements | ✅ Completed |
| Updated medium colour measurements | ✅ Completed |
| Protanopia, deuteranopia, tritanopia and grayscale | ✅ Verified by you |
| Independent positional encoding | ✅ Implemented |
| Alternative text and longer description | ✅ Accepted |
| Accessibility limitations | ✅ Documented |
| Percentage symbols restored | ✅ Confirmed by you |

Your decision to retain `#CF683F` has been documented with its trade-off between category distinguishability and reduced background contrast.

Remember to use the corrected export containing percentage symbols in your repository and final PDF. I haven't visually inspected that latest correction.

---

# RQ3 — Line chart

**Selected chart:** `RQ3_DW_V3.webp`  
**Tool:** Datawrapper  
**Title:** Reported Enterprise AI Adoption over Time in the EU-27 (2021–2025)

## Step 1 — Identify colours

Open your selected RQ3 chart in Datawrapper and provide the following HEX codes.

| ID | Element | HEX code |
|---|---|---|
| C1 | Small-enterprise line and circular markers | ? |
| C2 | Medium-enterprise line and square markers | ? |
| C3 | Large-enterprise line and triangular markers | ? |
| C4 | Small-enterprise percentage labels | ? |
| C5 | Medium-enterprise percentage labels | ? |
| C6 | Large-enterprise percentage labels | ? |
| C7 | Small-enterprise direct end label | ? |
| C8 | Medium-enterprise direct end label | ? |
| C9 | Large-enterprise direct end label | ? |
| C10 | Chart background | ? |
| C11 | Title and subtitle | ? |
| C12 | X-axis year labels | ? |
| C13 | Y-axis percentage labels | ? |
| C14 | Horizontal gridlines | ? |
| C15 | Vertical gridlines | ? |
| C16 | 2022 shaded-band diagonal hatch lines | ? |
| C17 | 2022 shaded-band background | ? |
| C18 | Footer explanatory note | ? |
| C19 | Source and author text | ? |
| C20 | X-axis baseline | ? |

If multiple elements use the same colour, simply write `Same as C1`, for example.

## Initial accessibility critique

Based on your selected Exercise 7 chart:

| Element | Preliminary assessment |
|---|---|
| Different marker shapes | ✅ Strong independent encoding |
| Direct enterprise-size labels | ✅ Reduces colour dependence |
| Percentage labels at observations | ✅ Provides exact values |
| Small-enterprise gold line | ⚠️ Potential contrast issue |
| Coloured percentage labels | ⚠️ Requires separate text contrast checks |
| Y-axis percentage labels | ⚠️ Potential low contrast |
| Missing 2022 observation | ✅ Explained through shading and footer |
| Lines crossing the shaded band | ⚠️ Requires contrast verification |

RQ3 already has several accessibility advantages because you used circles, squares, triangles and direct labels.

**For now, send me C1–C20 only.** We'll reuse any previously verified identical colour combinations to minimize unnecessary measurements.

### Exercise 11 progress

| Chart | Status |
|---|---|
| RQ1 — Choropleth | 🟢 Documented, minor verification pending |
| RQ2 — Connected dot plot | ✅ Assessment completed |
| RQ3 — Line chart | 🟡 In progress |
| RQ4 — Heatmap | ⬜ Pending |
| Final accessibility report | 🟡 In progress |

Exercise-11-Accessibility-Draft.md

* * *

**You:**

**C1: Small-enterprise line and circular markers:** `#FCB229` 
**C2: Medium-enterprise line and square markers:** `#B8542D` 
**C3: Large-enterprise line and triangular markers:** `#842C00` 
**C4: Small-enterprise percentage labels:** `(#FCB229)`
**C5: Medium-enterprise percentage labels:** `Same as C2 `
**C6: Large-enterprise percentage labels:** `Same as C3 `
**C7: Small-enterprise direct end label:** `Same as C1 `
**C8: Medium-enterprise direct end label:** `Same as C2 `
**C9: Large-enterprise direct end label:** `Same as C3 `
**C10: Chart background:** `#FFFFFF`
**C11: Title and subtitle:** `#181818`
**C12:  X-axis year labels:** `#333333`
**C13: Y-axis percentage labels:** `#888888` 
**C14: Horizontal gridlines:** `#E6E6E6` 
**C15: Vertical gridlines:** `None `
**C16: 2022 shaded-band diagonal hatch lines:** `#CCCCCC` 
**C17: 2022 shaded-band background:** `#F5F5F5` 
**C18: Footer explanatory note:** `#656565` 
**C19: Source and author text:** `#767676` 
**C20: X-axis baseline:** `#333333`

* * *

**ChatGPT:**

## RQ3 — Step 1: Contrast verification

Most of your RQ3 colours have already been manually measured during RQ1 and RQ2. We can reuse those measurements because the HEX combinations are identical.

One thing to double-check: in your original RQ3 export, the small-enterprise percentage labels appeared darker than the gold line. Please confirm whether C4 and C7 actually use `#FCB229` or a darker automatically generated text colour. I also noticed faint vertical lines in the export, so please verify C15.

### A. Text elements

| ID | Element | Foreground | Background | Ratio | Result |
|---|---|---|---|---:|---|
| T1 | Title and subtitle | `#181818` | `#FFFFFF` | 17.75:1 | ✅ Pass |
| T2 | X-axis years | `#333333` | `#FFFFFF` | 12.63:1 | ✅ Pass |
| T3 | Y-axis percentages | `#888888` | `#FFFFFF` | 3.54:1 | ❌ Below |
| T4 | Small percentage labels | `#FCB229` | `#FFFFFF` | 1.81:1 | ❌ Below |
| T5 | Medium percentage labels | `#B8542D` | `#FFFFFF` | 4.83:1 | ✅ Pass |
| T6 | Large percentage labels | `#842C00` | `#FFFFFF` | 8.96:1 | ✅ Pass |
| T7 | Small direct label | `#FCB229` | `#FFFFFF` | 1.81:1 | ❌ Below |
| T8 | Medium direct label | `#B8542D` | `#FFFFFF` | 4.83:1 | ✅ Pass |
| T9 | Large direct label | `#842C00` | `#FFFFFF` | 8.96:1 | ✅ Pass |
| T10 | Footer note | `#656565` | `#FFFFFF` | 5.82:1 | ✅ Pass |
| T11 | Source and author | `#767676` | `#FFFFFF` | 4.60:1 | ✅ Pass |

**Reference:** 4.5:1 for normal text. T4 and T7 remain provisional until you confirm their actual colours.

### B. Lines and markers against white

| ID | Element | Foreground | Background | Ratio | Result |
|---|---|---|---|---:|---|
| L1 | Small line and circles | `#FCB229` | `#FFFFFF` | 1.81:1 | ❌ Below |
| L2 | Medium line and squares | `#B8542D` | `#FFFFFF` | 4.83:1 | ✅ Pass |
| L3 | Large line and triangles | `#842C00` | `#FFFFFF` | 8.96:1 | ✅ Pass |
| L4 | Horizontal gridlines | `#E6E6E6` | `#FFFFFF` | 1.24:1 | ⚠️ Below |
| L5 | X-axis baseline | `#333333` | `#FFFFFF` | 12.63:1 | ✅ Pass |

**Reference:** 3:1 for essential graphical elements.

### C. Lines against horizontal gridlines

| ID | Element | Foreground | Background | Ratio | Result |
|---|---|---|---|---:|---|
| G1 | Small | `#FCB229` | `#E6E6E6` | 1.45:1 | ❌ Below |
| G2 | Medium | `#B8542D` | `#E6E6E6` | 3.87:1 | ✅ Pass |
| G3 | Large | `#842C00` | `#E6E6E6` | 7.18:1 | ✅ Pass |

### D. Lines against 2022 diagonal hatching

These combinations were previously measured against the RQ2 connecting lines, which share the same HEX code.

| ID | Element | Foreground | Background | Ratio | Result |
|---|---|---|---|---:|---|
| H1 | Small | `#FCB229` | `#CCCCCC` | 1.13:1 | ❌ Below |
| H2 | Medium | `#B8542D` | `#CCCCCC` | 3.01:1 | ✅ Pass |
| H3 | Large | `#842C00` | `#CCCCCC` | 5.58:1 | ✅ Pass |

### E. New measurements required

Use the [WebAIM Contrast Checker](https://webaim.org/resources/contrastchecker/) for these remaining combinations.

| ID | Element | Foreground | Background | Reference | Ratio |
|---|---|---|---|---|---|
| S1 | Small line against shaded band | `#FCB229` | `#F5F5F5` | 3:1 | ? |
| S2 | Medium line against shaded band | `#B8542D` | `#F5F5F5` | 3:1 | ? |
| S3 | Large line against shaded band | `#842C00` | `#F5F5F5` | 3:1 | ? |
| S4 | Diagonal hatching against shaded band | `#CCCCCC` | `#F5F5F5` | 3:1 | ? |
| S5 | Shaded band against white | `#F5F5F5` | `#FFFFFF` | 3:1 | ? |
| S6 | Horizontal gridlines against shaded band | `#E6E6E6` | `#F5F5F5` | 3:1* | ? |
| S7 | X-axis baseline against shaded band | `#333333` | `#F5F5F5` | 3:1 | ? |

\* Secondary reading guide, subject to justification.

## 2. Preliminary accessibility critique

Unlike RQ2, your RQ3 chart already incorporates several independent visual cues:

- **Circles** for small enterprises.
- **Squares** for medium enterprises.
- **Triangles** for large enterprises.
- Direct series labels.
- Percentage labels at observed data points.
- An explanatory footer addressing the missing 2022 observation.

The primary concern is the visibility of the small-enterprise line and potentially its associated text.

The shaded band's contrast also deserves examination. However, the explicit footer explanation and absence of a 2022 marker provide additional ways to communicate the missing observation.

## 3. Send me your results

```text
Tool: WebAIM Contrast Checker

S1:
S2:
S3:
S4:
S5:
S6:
S7:

C4 confirmed HEX:
C7 confirmed HEX:
C15 vertical gridlines confirmed HEX or None:
```

If C4 or C7 differs from the original gold colour, please also measure its contrast against white.

**Do not modify the chart yet.** Once these measurements are complete, we'll proceed to colour-blindness simulations and evaluate the accessibility of the missing-year representation.

* * *

**You:**

S1: **1.66**:1  
S2: **4.43**:1  
S3: **8.22**:1  
S4: **1.47**:1  
S5: **1.09**:1  
S6: **1.14**:1  
S7: **11.58**:1  
**C4: Small-enterprise percentage labels:** `(#FCB229)`  
C7: `#FCB229`  
C15: None

* * *

**ChatGPT:**

## RQ3 — Step 1: Contrast review completed

All requested contrast measurements have now been collected, including your confirmation of C4, C7 and C15.

### A. Shaded-band contrast results

| ID | Element | Measured ratio | Reference | Result |
|---|---|---:|---:|---|
| S1 | Small line against shaded band | 1.66:1 | 3:1 | ❌ Below |
| S2 | Medium line against shaded band | 4.43:1 | 3:1 | ✅ Pass |
| S3 | Large line against shaded band | 8.22:1 | 3:1 | ✅ Pass |
| S4 | Diagonal hatching against shaded band | 1.47:1 | 3:1 | ❌ Below |
| S5 | Shaded band against white | 1.09:1 | 3:1 | ❌ Below |
| S6 | Horizontal gridlines against shaded band | 1.14:1 | 3:1 | ⚠️ Below |
| S7 | X-axis baseline against shaded band | 11.58:1 | 3:1 | ✅ Pass |

### B. Summary of accessibility concerns

| Element | Ratio | Priority |
|---|---:|---|
| Small-enterprise percentage labels | 1.81:1 | 🔴 High |
| Small-enterprise direct end label | 1.81:1 | 🔴 High |
| Small-enterprise line against white | 1.81:1 | 🔴 High |
| Small line against diagonal hatching | 1.13:1 | 🔴 High |
| Small line against shaded band | 1.66:1 | 🔴 High |
| Small line against horizontal gridlines | 1.45:1 | 🔴 High |
| Y-axis percentage labels | 3.54:1 | 🟠 Medium |
| Diagonal hatching | 1.47:1 | 🟠 Medium |
| Shaded-band background | 1.09:1 | 🟠 Medium |
| Horizontal gridlines | 1.24:1 | 🟡 Lower |

### My critique

The small-enterprise colour deserves particular attention in RQ3. It represents the line, markers, percentage labels and direct series label. Its low contrast therefore affects both graphical and textual information.

Given that your project's central question is **“Are Small Businesses Being Left Behind?”**, ensuring that readers can clearly follow the small-enterprise series is especially important.

We should also examine whether the missing 2022 observation remains understandable when the shaded band is difficult to see.

---

# RQ3 — Step 2: Colour-blind safety

Open Datawrapper's built-in colour-blindness simulator and examine your original RQ3 chart.

## A. Colour-blindness simulations

**Q1.** Under protanopia, can you distinguish all three enterprise-size lines and their markers?

**Q2.** Under deuteranopia, can you distinguish all three series?

**Q3.** Under tritanopia, do any series become difficult to distinguish?

**Q4.** In grayscale, can you distinguish all three lines and their corresponding percentage labels?

## B. Independent visual encoding

**Q5.** If all three lines were rendered in the same colour, could you still identify each enterprise-size category using marker shapes and direct labels?

**Q6.** At the intended PDF display size, are circles, squares and triangles sufficiently distinguishable?

**Q7.** Are the three direct end labels clearly associated with their respective lines without ambiguity or overlap?

## C. Text and line readability

**Q8.** Can you comfortably read all four small-enterprise percentage labels (6.1%, 6.4%, 11.2% and 17.0%) at the intended PDF display size?

**Q9.** Is the small-enterprise gold line clearly visible throughout the chart, including where it crosses the 2022 shaded band?

**Q10.** Are the Y-axis percentage labels sufficiently readable at the intended PDF display size?

## D. Missing 2022 observation

**Q11.** Is the 2022 shaded band and diagonal hatching sufficiently visible under normal vision and grayscale?

**Q12.** If the shaded band disappeared entirely, would readers still understand that there is no 2022 observation? Explain which remaining visual or textual elements communicate this.

**Q13.** Could the solid lines connecting 2021 and 2023 potentially mislead readers into thinking that a measured 2022 value exists? How does your current design address that risk?

**Q14.** Are the horizontal gridlines essential to understanding the chart, or do they function as secondary reading guides?

---

Once you answer these questions, we'll proceed to:

- **Step 3:** Alternative text and longer description.
- **Step 4:** Accessibility improvements and justifications.
- **Step 5:** Final verification and report update.

Keep the original RQ3 export unchanged until we complete this assessment.

* * *

**You:**

Q1: Yes, under protanopia all three lines and their markers remain distinguishable  
Q2: Yes, under deuteranopia all three series remain clearly separated  
Q3: Under tritanopia, the Small line shifts to pinkish coral while Medium and Large turn reddish brown, Medium and Large become slightly closer.
Q4: In grayscale, all three lines maintain a clear light-to-dark brightness progression 
Q5: Yes, readers could still identify every enterprise size series cleanly using the three distinct geometric marker shapes.
Q6: Yes, at the intended PDF display size the circles, squares, and triangles are large enough to tell apart clearly on every observed year.
Q7: Yes
Q8: yes
Q9:yes, it is visible
Q10: yes
Q11: yes
Q12:   Yes, readers would still have multiple cues showing that 2022 is missing: (1) the X-axis leaves double the horizontal spacing between `2021` and `2023` with no `2022` tick mark, (2) there are no data markers or percentage labels between `2021` and `2023`, and (3) the footnote explicitly states `"No 2022 observation in this series"`.  
Q13: es, a solid line could potentially suggest continuous annual measurement at first glance, which my current design addresses by placing solid markers and exact percentage labels only on the four real years (`2021, 2023, 2024, 2025`), leaving `2022` unmarked with proportional two-year spacing, and explaining the missing 2022 observation directly in the footnote.  
Q14: No.

* * *

**ChatGPT:**

## RQ3 — Step 2: Colour-blind safety completed

Your observations demonstrate that the chart uses several independent visual encodings to communicate enterprise size and missing observations.

### 2.1 Colour-blindness assessment

**Tool:** Datawrapper's built-in colour-blindness and grayscale simulator.

| Simulation | Your observations | Assessment |
|---|---|---|
| Protanopia | All three lines and markers remain distinguishable. | ✅ Pass |
| Deuteranopia | All three series remain clearly separated. | ✅ Pass |
| Tritanopia | Medium and large series become slightly closer in colour, but marker shapes provide additional differentiation. | ⚠️ Minor limitation |
| Grayscale | All three lines maintain a clear light-to-dark progression. | ✅ Pass for lines |

### 2.2 Independent visual encoding

| Accessibility check | Result |
|---|---|
| Avoids red–green opposition | ✅ Yes |
| Distinguishable without colour | ✅ Yes |
| Distinct marker shapes | ✅ Yes |
| Direct series labels | ✅ Yes |
| Marker visibility at PDF size | ✅ Verified |
| Small-enterprise percentage labels readable | ✅ Visually verified |
| Small-enterprise line visible | ✅ Visually verified |
| Y-axis labels readable | ✅ Visually verified |
| Gridlines essential to interpretation | No — secondary guides |

Your visual observations are valuable, although the measured contrast limitations must still be documented.

### 2.3 Missing 2022 observation — One correction

I noticed a discrepancy in your Q12 response.

The original `RQ3_DW_V3.webp` chart **does display a 2022 X-axis tick label** beneath the shaded band. There is no corresponding data marker or percentage label.

Unless you have subsequently modified the chart, I suggest the following corrected wording:

> Even if the shaded band were difficult to perceive, readers could identify the missing 2022 observation through the proportional two-year spacing between the 2021 and 2023 observations, the absence of data markers and percentage labels at 2022, and the explicit footnote stating “No 2022 observation in this series.” Although the X-axis includes 2022 as a calendar reference, no measured value is displayed for that year.

Your Q13 explanation about solid lines potentially suggesting continuous annual measurement is appropriate.

---

# RQ3 — Step 3: Alternative text

### Short alternative text — Draft

> Line chart showing reported AI adoption among EU-27 enterprises between 2021 and 2025. Adoption increased from 6.1% to 17.0% among small enterprises, from 12.6% to 30.4% among medium enterprises, and from 28.4% to 55.0% among large enterprises. No 2022 observation is available.

### Longer description — Draft

> The chart displays the percentage of EU-27 enterprises using at least one AI technology across four observed years: 2021, 2023, 2024 and 2025. Three lines represent enterprise-size categories, distinguished through colour, marker shape and direct labels.
>
> Circular markers represent small enterprises (10–49 persons employed), square markers represent medium enterprises (50–249), and triangular markers represent large enterprises (250+).
>
> A shaded band identifies the missing 2022 observation. Solid lines connect the available observations across the two-year interval without introducing an estimated value for 2022.

The following table could accompany the longer description.

| Year | Small (10–49) | Medium (50–249) | Large (250+) |
|---|---:|---:|---:|
| 2021 | 6.1% | 12.6% | 28.4% |
| 2022 | No observation | No observation | No observation |
| 2023 | 6.4% | 13.1% | 30.5% |
| 2024 | 11.2% | 21.0% | 41.2% |
| 2025 | 17.0% | 30.4% | 55.0% |

These values are transcribed from your chart. Please independently verify them before accepting the description.

---

# RQ3 — Step 4: Potential accessibility fixes

### Issue 1 — Small-enterprise line and markers

| Option | Benefit | Trade-off |
|---|---|---|
| A. Darken the gold colour | Improved contrast | May reduce separation from medium enterprises |
| B. Add contrasting marker outlines | Improved marker visibility | Depends on Datawrapper support |
| C. Retain the current colour | Preserves visual consistency with RQ2 | Contrast limitations remain |

### Issue 2 — Small-enterprise text labels

This deserves particular attention because the measured ratio of **1.81:1** is considerably below the 4.5:1 text reference.

Possible improvements:

- Use a darker shade for percentage labels.
- Use dark neutral text while retaining the gold line.
- Document any customization limitations and provide an accessible numerical alternative.

I recommend investigating whether Datawrapper allows independent text-colour customization before deciding to retain the existing labels.

### Issue 3 — Missing-year shaded band

| Option | Benefit |
|---|---|
| Darken the diagonal hatching | Improves visibility |
| Add a direct “No 2022 observation” annotation | Makes the missing year explicit within the plotting area |
| Retain the current design | Preserves existing marker, spacing and footnote cues |

### Issue 4 — Y-axis percentage labels

Current contrast: **3.54:1**.

You can investigate whether the colour is customizable or document the template limitation, as you did for RQ2.

### Issue 5 — Horizontal gridlines

Based on your Q14 response, the following justification is appropriate for your consideration:

> I retained the subtle horizontal gridlines because they serve as secondary reading guides. Each observed data point already has a percentage label, allowing readers to obtain the reported values independently of the gridlines. Increasing gridline prominence could introduce unnecessary visual competition with the three data series.

---

## Your decisions

**Q15.** Do you accept the corrected Q12 explanation regarding the presence of the 2022 X-axis tick label?

**Q16.** Have you verified all 12 percentages in the alternative text and accompanying table against your chart? Do you accept the short and longer descriptions?

**Q17.** In grayscale, are the individual percentage labels also readable, particularly those belonging to small enterprises?

**Q18.** How will you address the low contrast of the small-enterprise line and markers?

**Q19.** Can you independently customize the small-enterprise percentage labels and direct end label in Datawrapper? What action will you take?

**Q20.** How will you address the low contrast of the 2022 shaded band and diagonal hatching?

**Q21.** Will you retain or modify the Y-axis percentage labels? Why?

**Q22.** Do you accept the proposed horizontal-gridline justification?

**Q23.** Would you include the accompanying numerical table as part of the longer accessible description?

### Exercise 11 progress

| Chart | Status |
|---|---|
| RQ1 — Choropleth | 🟢 Documented, minor verification pending |
| RQ2 — Connected dot plot | ✅ Completed |
| RQ3 — Line chart | 🟡 Design decisions pending |
| RQ4 — Heatmap | ⬜ Pending |
| Accessibility report | 🟡 In progress |

Once you answer these questions, we'll verify your RQ3 decisions and update the accessibility report before moving to the final chart.

* * *

**You:**

Q15: Yes, I accept the corrected Q12 explanation
Q16: Yes, I verified all 12 percentages in the draft alternative text and table against my chart
Q17: yes
Q18: I will choose Option C, retain the existing gold colour  
Q19: I will retain the existing labels, document Datawrapper's template limitation, and include the complete 12-value numerical table.
Q20: I will retain the current `2022` shaded band design  
Q21: I will retain the existing Y-axis percentage labels due to Datawrapper's default theme restrictions  
Q22:Yes, I accept the proposed horizontal-gridline justification
Q23: **Yes, I will include the complete 2021–2025 numerical table as part of the longer accessible description**

* * *

**ChatGPT:**

## RQ3 — Accessibility assessment completed ✅

I've updated your accessibility report with all your measurements, observations, design decisions and verified numerical table.

### Final decisions recorded

| Accessibility issue | Your decision | Status |
|---|---|---|
| Gold line and markers | Retain existing colour | ✅ Limitation documented |
| Percentage labels | Retain and provide numerical alternative | ✅ Documented |
| Y-axis labels | Retain due to template restrictions | ✅ Documented |
| 2022 shaded band | Retain with existing redundant cues | ✅ Justified |
| Horizontal gridlines | Retain as secondary guides | ✅ Justified |
| Colour-blindness simulations | All four completed | ✅ Verified |
| Alternative text | Verified against chart | ✅ Completed |
| Numerical table | All 12 values verified | ✅ Included |

No additional chart modification is necessary for your chosen approach, provided you include the accessible numerical table and alternative text in the final project PDF.

---

# RQ4 — Heatmap

**Selected chart:** `RQ4_MPL_V1_7.png`  
**Tool:** Python — Matplotlib  
**Title:** Reported barriers to AI adoption in the EU-27, 2025

This is our final chart for Exercise 11.

## Step 1 — Contrast verification

I've sampled the foreground and background colours from your existing PNG export to help organize your manual checks. Please verify them against your original Matplotlib settings or export.

You will still independently measure the contrast ratios using [WebAIM Contrast Checker](https://webaim.org/resources/contrastchecker/).

### A. Heatmap cell colours

Each cell contains normal-sized percentage text, so we will use **4.5:1** as our text contrast reference.

| ID | Barrier | Small | Medium | Large |
|---|---|---|---|---|
| R1 | Lack of expertise | `#08306B` | `#083674` | `#084489` |
| R2 | Legal consequences | `#1C6BB0` | `#2E7EBC` | `#2777B8` |
| R3 | Data protection and privacy | `#2373B6` | `#2474B6` | `#105CA4` |
| R4 | Data availability or quality | `#4594C7` | `#4896C8` | `#4393C6` |
| R5 | Equipment incompatibility | `#4E9ACA` | `#4C99CA` | `#5EA5D1` |
| R6 | High costs | `#5AA3CF` | `#62A8D2` | `#6FB0D6` |
| R7 | Ethical considerations | `#A3CCE3` | `#B0D1E7` | `#B6D4E9` |
| R8 | AI considered unhelpful | `#BFD8EC` | `#D1E2F2` | `#DBE9F6` |

### B. Percentage text colours

Your heatmap already uses adaptive black and white text.

| Row | Small | Medium | Large |
|---|---|---|---|
| R1 | White | White | White |
| R2 | White | Black | White |
| R3 | White | White | White |
| R4 | Black | Black | Black |
| R5 | Black | Black | Black |
| R6 | Black | Black | Black |
| R7 | Black | Black | Black |
| R8 | Black | Black | Black |

- **White:** `#FFFFFF`
- **Black:** `#000000`

### Example measurement

For the first cell, containing **70.87%**:

- Foreground colour — `#FFFFFF`
- Background colour — `#08306B`
- Reference — `4.5:1`

Enter these into WebAIM and record the displayed ratio. Repeat for all 24 cells.

## 2. Send me your measurements

You can use this compact format.

```text
Tool: WebAIM Contrast Checker

           Small    Medium    Large
R1:
R2:
R3:
R4:
R5:
R6:
R7:
R8:
```

Please also provide the following HEX codes from your Matplotlib settings.

| ID | Element | HEX |
|---|---|---|
| C1 | Chart background | ? |
| C2 | Title | ? |
| C3 | Subtitle | ? |
| C4 | Barrier descriptions | ? |
| C5 | Column headings | ? |
| C6 | Colour-scale title | ? |
| C7 | Colour-scale percentage labels | ? |
| C8 | Footer explanatory note | ? |
| C9 | Source and author text | ? |
| C10 | Cell dividers | ? |

## 3. Preliminary accessibility critique

Your heatmap already incorporates several promising accessibility features:

- Exact percentages inside every cell.
- Adaptive black and white text.
- A sequential single-hue blue palette.
- Explicit enterprise-size column headings.
- Wrapped barrier descriptions.
- A clearly explained denominator.

The most important checks will be the contrast of individual percentage labels, especially around the transition between white and black text, and whether readers can understand the heatmap without relying on colour.

**Keep the original heatmap unchanged until we complete these measurements.**

## Exercise 11 progress

| Chart | Status |
|---|---|
| RQ1 — Choropleth | 🟢 Documented, minor verification pending |
| RQ2 — Connected dot plot | ✅ Completed |
| RQ3 — Line chart | ✅ Completed |
| RQ4 — Heatmap | 🟡 In progress |
| Final accessibility report | 🟡 Three assessments documented |
| AI-INDEX entry | ⬜ Pending |

We're now on the last chart of this mandatory exercise.

Exercise-11-Accessibility-Draft.md

* * *

**You:**

Small     Medium    Large
R1:        12.76:1   11.73:1   9.55:1
R2:        5.55:1    4.82:1    4.75:1
R3:        5.00:1    4.94:1    6.79:1
R4:        6.31:1    6.47:1    6.22:1
R5:        6.79:1    6.71:1    7.77:1
R6:        7.57:1    8.05:1    8.85:1
R7:        12.30:1   13.12:1   13.58:1
R8:        14.24:1   15.87:1   16.99:1

Verified HEX codes from my Matplotlib script (RQ4_heatmap.py):
- C1 (Chart background): #FFFFFF (facecolor='white')
- C2 (Title): #142C40 (ink='#142c40')
- C3 (Subtitle): #142C40 (ink='#142c40')
- C4 (Barrier descriptions): #142C40 (ink='#142c40')
- C5 (Column headings): #142C40 (ink='#142c40')
- C6 (Colour-scale title): #142C40 (ink='#142c40')
- C7 (Colour-scale percentage labels): #142C40 (colors=ink)
- C8 (Footer explanatory note): #142C40 (ink='#142c40')
- C9 (Source and author text): #475E72 (color='#475e72')
- C10 (Cell dividers): #FFFFFF (white cell borders; #DBE4EE for horizontal row rules)

* * *

**ChatGPT:**

## RQ4 — Step 1: Contrast review

Based on your manual measurements, **all 24 heatmap percentage labels meet the 4.5:1 WCAG reference for normal text.**

### A. Heatmap cell contrast results

| Barrier | Small | Medium | Large |
|---|---:|---:|---:|
| R1 — Lack of expertise | 12.76:1 ✅ | 11.73:1 ✅ | 9.55:1 ✅ |
| R2 — Legal consequences | 5.55:1 ✅ | 4.82:1 ✅ | 4.75:1 ✅ |
| R3 — Data protection and privacy | 5.00:1 ✅ | 4.94:1 ✅ | 6.79:1 ✅ |
| R4 — Data availability or quality | 6.31:1 ✅ | 6.47:1 ✅ | 6.22:1 ✅ |
| R5 — Equipment incompatibility | 6.79:1 ✅ | 6.71:1 ✅ | 7.77:1 ✅ |
| R6 — High costs | 7.57:1 ✅ | 8.05:1 ✅ | 8.85:1 ✅ |
| R7 — Ethical considerations | 12.30:1 ✅ | 13.12:1 ✅ | 13.58:1 ✅ |
| R8 — AI considered unhelpful | 14.24:1 ✅ | 15.87:1 ✅ | 16.99:1 ✅ |

Your adaptive black-and-white text implementation appears effective. Even the lowest reported contrast ratio of **4.75:1** meets the reference.

### B. Remaining contrast measurements

Since most chart components share the same HEX codes, you only need three additional distinct measurements for the surrounding text and horizontal rules.

| ID | Element | Foreground | Background | Reference | Ratio |
|---|---|---|---|---|---|
| T1 | Title, subtitle, headings, barrier descriptions, scale labels and footer | `#142C40` | `#FFFFFF` | 4.5:1 | ? |
| T2 | Source and author text | `#475E72` | `#FFFFFF` | 4.5:1 | ? |
| T3 | Horizontal row rules | `#DBE4EE` | `#FFFFFF` | 3:1* | ? |

\* Subject to justification as secondary visual guides.

### C. White cell dividers

The white cell borders are adjacent to the coloured cells. For cells already containing white text, we can reuse your existing measurements.

For cells containing black text, please measure their backgrounds against `#FFFFFF` to document the divider contrast.

| Row | Small | Medium | Large |
|---|---|---|---|
| R1 | Already measured | Already measured | Already measured |
| R2 | Already measured | `#2E7EBC` | Already measured |
| R3 | Already measured | Already measured | Already measured |
| R4 | `#4594C7` | `#4896C8` | `#4393C6` |
| R5 | `#4E9ACA` | `#4C99CA` | `#5EA5D1` |
| R6 | `#5AA3CF` | `#62A8D2` | `#6FB0D6` |
| R7 | `#A3CCE3` | `#B0D1E7` | `#B6D4E9` |
| R8 | `#BFD8EC` | `#D1E2F2` | `#DBE9F6` |

These divider measurements are separate from the percentage-label measurements. Low divider contrast may be acceptable if the numerical labels and spatial alignment independently communicate the information.

---

# RQ4 — Step 2: Colour-blind safety

Since your chart was generated with Matplotlib, you can use [Coblis — Color Blindness Simulator](https://www.color-blindness.com/coblis-color-blindness-simulator/) with your exported PNG.

### Colour-blindness simulations

**Q1.** Which simulation tool did you use?

**Q2.** Under protanopia, does the light-to-dark blue progression remain understandable?

**Q3.** Under deuteranopia, can you distinguish the overall differences in colour intensity?

**Q4.** Under tritanopia, does the sequential brightness progression remain understandable?

**Q5.** In grayscale, are all 24 percentage labels readable?

### Independent visual encoding

**Q6.** If all background colours were removed, could readers still identify the exact reported percentage for every barrier and enterprise size?

**Q7.** Do the numerical labels allow readers to compare cells with nearly identical shades without relying on colour?

### Readability

**Q8.** At the intended PDF display size, are all eight barrier descriptions readable without clipping or overlapping?

**Q9.** Are the three enterprise-size column headings clearly aligned with their corresponding cells?

**Q10.** Are all 24 percentage labels comfortably readable at the intended PDF display size?

**Q11.** Are the colour-scale title, percentage labels and explanatory footer readable?

### Graphical elements

**Q12.** If the white cell dividers and horizontal row rules were removed, would readers still be able to associate each percentage with its correct barrier and enterprise size?

**Q13.** If the colour scale disappeared, would the exact numerical labels still allow readers to understand the reported values?

---

## Send your results

```text
T1:
T2:
T3:

White divider contrast:

          Small    Medium    Large
R2:         —        ?         —
R4:
R5:
R6:
R7:
R8:

Q1:
Q2:
...
Q13:
```

Once these checks are complete, we will prepare the alternative text, document any remaining limitations and finalize the RQ4 assessment.

**No chart modifications are needed at this stage.** Your existing measurements already provide encouraging evidence that the adaptive text-colour implementation works effectively.

* * *

**You:**

T1: 14.34:1
T2: 6.74:1
T3: 1.28:1
R2 Medium: 4.35:1
R4: 3.32:1, 3.24:1,3.37:1
R5: 3.08:1,3.12:1,2.69:1
R6: 2.77:1,2.6:1,2.37:1
R7: 1.7:1, 1.6:1, 1.54:1
R8: 1.47:1, 1.32:1, 1.23:1
Q1: I used Coblis — Color Blindness Simulator with my exported RQ4_MPL_V1_2.png file.
Q2: Yes, under protanopia the single-hue light-to-dark blue progression remains smooth, clear, and easy to follow from bottom to top.
Q3: Yes, under deuteranopia the overall differences in colour intensity from light to dark remain clearly distinguishable.
Q4: Yes, under tritanopia the blue tones shift toward teal/cyan, but the sequential light to dark brightness progression remains completely understandable.
Q5: Yes, in grayscale all 24 percentage labels remain sharply readable because the adaptive white and black text keeps strong contrast against every grey cell shade.
Q6: Yes, even if all background colours were removed, readers could still identify the exact reported percentage for every barrier and enterprise size because all 24 exact values are printed directly inside a structured 8 × 3 grid.
Q7: Yes, the bold numerical labels printed inside every cell allow readers to compare cells with nearly identical shades with exact precision without relying on colour.
Q8: Yes, at the intended PDF display size all eight barrier descriptions are cleanly wrapped and fully readable without clipping or overlapping.
Q9: Yes, the three enterprise size column headings are centered directly above their respective columns and align cleanly with the cells below.
Q10: Yes, all 24 bold percentage labels (14pt font) are comfortably readable at the intended PDF display size.
Q11: Yes, the colour-scale title ("Share reporting each barrier"), scale ticks (0% to 70.87%), and two-line explanatory footer are all sharp and readable in dark slate against white.
Q12: Yes, even without the white cell dividers and subtle horizontal row rules, the strict grid alignment of the 24 bold numbers with the left-hand barrier labels and top column headers would still let readers match every value accurately—though the dividers make horizontal and vertical scanning faster as secondary visual guides.
Q13: Yes, if the colour scale disappeared, the exact percentage numbers printed inside every cell would still communicate every reported value completely on their own.

* * *

**ChatGPT:**

## RQ4 — Contrast and colour-blindness assessment completed ✅

I've updated your accessibility report with all your measurements and simulation observations.

### 1. Final contrast assessment

| Element | Measured ratio | Reference | Result |
|---|---:|---:|---|
| All 24 percentage labels | 4.75–16.99:1 | 4.5:1 | ✅ All pass |
| Titles, headings, descriptions and footer | 14.34:1 | 4.5:1 | ✅ Pass |
| Source and author text | 6.74:1 | 4.5:1 | ✅ Pass |
| Horizontal row rules | 1.28:1 | 3:1 | ⚠️ Below |
| White cell dividers | 1.23–12.76:1 | 3:1 | ⚠️ 10 below |

Your adaptive black-and-white text implementation is effective. Every percentage label meets the normal-text contrast reference.

### 2. Colour-blind safety

| Check | Result |
|---|---|
| Protanopia | ✅ Clear progression |
| Deuteranopia | ✅ Clear progression |
| Tritanopia | ✅ Brightness progression preserved |
| Grayscale | ✅ All percentages readable |
| Independent numerical encoding | ✅ Present |
| Red–green opposition avoided | ✅ Yes |
| Barrier descriptions readable | ✅ Yes |
| Column alignment | ✅ Verified |
| Footer and colour-scale readability | ✅ Verified |

**One important clarification:** You mentioned testing `RQ4_MPL_V1_2.png` in Coblis, while your selected Exercise 7 chart is `RQ4_MPL_V1_7.png`. We need to confirm that these are identical exports or repeat the simulation using the selected version.

---

## RQ4 — Step 3: Alternative text

### Short alternative text — Draft

> Heatmap comparing eight reported barriers to AI adoption among EU-27 enterprises that had ever considered using AI in 2025. Lack of relevant expertise was reported by 70.87% of small, 69.18% of medium and 65.11% of large enterprises.

### Longer description — Draft

> The heatmap presents eight reported barriers to AI adoption across three enterprise-size categories in the EU-27 in 2025. Columns represent small enterprises (10–49 persons employed), medium enterprises (50–249) and large enterprises (250+).
>
> Each cell displays the percentage of enterprises within the respective size category that reported the barrier, using enterprises that had ever considered AI as the denominator.
>
> Darker blue shades represent higher percentages. Exact numerical labels appear inside every cell using adaptive black or white text. Enterprises could report multiple barriers, so percentages need not sum to 100%. Reported reasons alone cannot establish causation.

### Accompanying accessible numerical table

| Reported barrier | Small | Medium | Large |
|---|---:|---:|---:|
| Lack of relevant expertise | 70.87% | 69.18% | 65.11% |
| Lack of clarity about legal consequences | 54.79% | 49.41% | 51.22% |
| Data protection and privacy concerns | 52.49% | 52.32% | 58.76% |
| Data availability or quality | 43.66% | 42.83% | 43.81% |
| Equipment or software incompatibility | 41.69% | 41.98% | 37.99% |
| Costs seem too high | 38.82% | 37.32% | 34.78% |
| Ethical considerations | 25.31% | 22.70% | 21.20% |
| AI technologies are not useful | 19.22% | 13.76% | 9.77% |

Please independently verify these 24 values against your original heatmap.

---

## RQ4 — Step 4: Proposed justification for retaining the design

Based on your observations, I suggest the following wording:

> I retained the original heatmap design because all 24 percentage labels met the 4.5:1 contrast reference through adaptive black and white text. The sequential blue palette remained understandable across the colour-blindness simulations, and the numerical labels allowed readers to compare values independently of colour.
>
> Although some white cell dividers and horizontal row rules fell below the 3:1 graphical contrast reference, I retained them as secondary visual guides. The structured grid, aligned column headings, barrier descriptions and exact numerical labels allow readers to associate each value with its corresponding category independently of these boundaries. Increasing their prominence could introduce unnecessary visual clutter.

I would support retaining your existing design if you agree with this justification and confirm the tested export.

---

## Final questions for RQ4

**Q14.** Was `RQ4_MPL_V1_2.png` a typing mistake, or is it a different export from `RQ4_MPL_V1_7.png`? If different, please repeat the simulations on the final version.

**Q15.** Have you independently verified all 24 percentages in the accompanying numerical table?

**Q16.** Do you accept the proposed short alternative text and longer description?

**Q17.** Do you accept the proposed justification for retaining the existing heatmap design, including the low-contrast divider explanation?

**Q18.** Will you include the numerical table as part of the longer accessible description?

### One outstanding RQ1 measurement

While completing these questions, please also provide the previously outstanding WebAIM measurement:

| Foreground | Background | Reference | Ratio |
|---|---|---|---|
| Annotation arrow `#333333` | Revised Romania fill `#BCE59C` | 3:1 | ? |

## Exercise 11 — Overall progress

| Requirement | Status |
|---|---|
| RQ1 — Choropleth | 🟡 Final arrow verification |
| RQ2 — Connected dot plot | ✅ Completed |
| RQ3 — Line chart | ✅ Completed |
| RQ4 — Heatmap | 🟡 Final confirmation |
| Accessibility report | 🟡 All four sections drafted |
| AI-INDEX entry | ⬜ Pending |
| Final repository-ready report | ⬜ Pending |

Once you answer these remaining questions, we can finalize the accessibility report and prepare the AI-INDEX entry in accordance with your professor's Learning Agreement.

Exercise-11-Accessibility-Draft.md

* * *

**You:**

`RQ4_MPL_V1_2.png`   the real file name which i am going to put in PDF is "RQ4_MPL_V1". and i checked the correct one, all the value above are from the one htat is going to be in final pdf

Q15: yes

Q16:yes

Q17:yes

Q18: **Yes, I will include the complete 24-cell numerical table as part of the longer accessible description**, because it gives screen-reader users a structured row-and-column text version of all eight barriers across the three enterprise size classes without needing to read a static PNG image.

RQ1 measurement
**8.92**:1  

one thing i wanted to ask, was it permisible for to give data to you ?

* * *

**ChatGPT:**

## Was it permissible to share data with me?

**Yes, conditionally.** I've rechecked your professor's Learning Agreement, and there is an important distinction.

Your agreement explicitly states:

> Giving a dataset, or part of it, to an external AI service — Restricted.

However, your professor also explicitly states that **Restricted does not mean Prohibited**. It means the activity is permitted under specific conditions and requires justification in your AI appendix.

### 1. What we did during Exercise 11

| Activity | AI usage classification |
|---|---|
| Sharing finished charts for accessibility critique | 🟢 Encouraged |
| Asking AI to critique finished charts | 🟢 Encouraged |
| Sharing HEX colour codes | 🟢 Encouraged as part of chart critique |
| Sharing manually measured contrast ratios | 🟢 Encouraged as part of verification |
| Asking AI to write alternative text | 🟡 Allowed |
| Asking AI to prepare the report from your verified observations | 🟡 Allowed |
| Providing numerical excerpts from the original dataset | 🟠 Restricted |
| Independently checking contrast using WebAIM | ✅ Your own work |
| Independently performing colour-blindness simulations | ✅ Your own work |
| Making final design decisions | ✅ Your own work |

### 2. Is sharing Eurostat data problematic?

Your project uses:

- Publicly available Eurostat statistics.
- Aggregated enterprise-level percentages.
- No individual-level personal information.
- No identifiable enterprise records.

Eurostat generally permits reuse and reproduction of its data with appropriate attribution, subject to applicable exceptions. ([ec.europa.eu](https://ec.europa.eu/eurostat/statistics-explained/SEPDF/cache/2059.pdf?utm_source=chatgpt.com#page=1))

Nevertheless, your professor's requirement to check the licence **before sharing** still applies. Public availability alone does not remove the Restricted classification.

### 3. My honest assessment

You have conducted this exercise appropriately in several important respects:

- You measured the contrast ratios yourself.
- You performed the simulations yourself.
- You verified the numerical values.
- You challenged and corrected measurements.
- You made the final design decisions.
- You reviewed and accepted the alternative descriptions.

However, I should have flagged the Restricted classification earlier when requesting numerical excerpts from your dataset. I would not claim that every interaction was exclusively Encouraged or Allowed.

**There is no reason to discard your entire exercise.** The appropriate approach is transparent disclosure and confirmation of the applicable reuse terms.

### 4. Recommended AI-INDEX disclosure

You can include the following wording in your appendix, subject to your review:

> I used ChatGPT to critique my completed charts, review accessibility measurements and draft alternative descriptions. I independently measured contrast using WebAIM and performed colour-blindness simulations using Datawrapper and Coblis. I shared chart-level aggregate percentages from Eurostat to support accurate alternative descriptions and accessible numerical tables. I verified the values against my original charts and made all final design decisions independently.

For the Restricted aspect, add:

> **Restricted use — justification:** I shared limited aggregate statistical values to ensure that the alternative descriptions accurately represented the displayed observations. The underlying data consist of publicly available Eurostat aggregate statistics without identifiable enterprise records.

Include your actual licence verification and its timing honestly. Do not claim that you checked it beforehand if you did not.

---

# Exercise 11 — Accessibility report completed

I've incorporated your final confirmations, including:

- RQ4 filename corrected to `RQ4_MPL_V1.png`.
- All 24 numerical values verified.
- Alternative text and longer description accepted.
- Cell-divider justification accepted.
- Complete accessible heatmap table included.
- RQ1 annotation-arrow contrast of **8.92:1** recorded as passing.

## Final report

### Completion checklist

| Requirement | Status |
|---|---|
| RQ1 accessibility assessment | ✅ Completed |
| RQ2 accessibility assessment | ✅ Completed |
| RQ3 accessibility assessment | ✅ Completed |
| RQ4 accessibility assessment | ✅ Completed |
| Manual contrast measurements | ✅ Completed for documented pairs |
| Colour-blindness simulations | ✅ Completed |
| Alternative descriptions | ✅ Verified |
| Fixes and justifications | ✅ Documented |
| Accessibility report | ✅ Generated |
| Repository chart paths and final exports | ⬜ Confirm during assembly |
| RQ1 supplementary 27-country table | ⬜ Pending |
| Alternative texts embedded in project PDF | ⬜ Pending |
| AI-INDEX disclosure | ⬜ Pending |

The report uses relative image paths in the `tests` folder, so keep the corresponding chart exports alongside it.

**My recommendation going forward:** To stay within your preference for avoiding Restricted AI usage, share finished chart images for critique, keep original datasets outside AI conversations, and independently populate numerical tables whenever possible. Continue using AI for accessibility critique and alternative text, which your professor explicitly supports.

Exercise-11-Accessibility-Report.md

* * *

**You:**

i kept the orignal dataset out of the ai conversation, i gave you charts from there you got the values

* * *

**ChatGPT:**

You're right to clarify that. **Sharing finished charts for accessibility critique is explicitly encouraged by your professor.**

There is an important distinction between uploading the original dataset and sharing a completed visualization containing numerical labels.

In your case:

- You kept the original dataset outside the conversation.
- You shared completed charts for accessibility evaluation.
- I transcribed values visible in those charts.
- You independently verified the transcribed values.
- You manually performed contrast and colour-blindness checks.
- You made the final design decisions.

You also supplied three EU-27 aggregate percentages directly in your RQ2 answers. Whether those constitute a dataset excerpt is less explicit in the agreement.

### Corrected AI usage assessment

| Activity | Classification |
|---|---|
| Critiquing finished charts | 🟢 Encouraged |
| Explaining accessibility checks | 🟢 Encouraged |
| Writing alternative text | 🟡 Allowed |
| Transcribing visible chart values for accessible descriptions | 🟡 Reasonably covered by Allowed use |
| Uploading the original dataset | ✅ Did not occur |

I would withdraw my earlier blanket classification of your Exercise 11 work as Restricted.

### Recommended AI-INDEX wording

> I used ChatGPT to critique my completed charts, review accessibility findings and draft alternative descriptions. Numerical values were taken from my completed visualizations and independently verified against my original charts. I performed all contrast measurements and colour-blindness simulations myself and made the final design decisions. The original dataset was not uploaded.

**My assessment:** Your Exercise 11 workflow is consistent with the professor's explicitly Encouraged and Allowed accessibility activities. I would not automatically classify it as Restricted simply because your finished charts contain numerical values.

* * *

**You:**

Exercise 11 Done ?

* * *

**ChatGPT:**

**Yes, Exercise 11's accessibility assessment and report are complete.** ✅

I've checked your attached report against the professor's requirements.

| Requirement | Status |
|---|---|
| All four charts assessed | ✅ |
| Contrast ratios and tools documented | ✅ |
| Colour-blindness simulations | ✅ |
| Alternative text for every chart | ✅ |
| Longer descriptions | ✅ |
| Fixes and justifications | ✅ |
| Remaining accessibility limitations documented | ✅ |
| Outstanding RQ1 arrow measurement | ✅ |

### Remaining submission tasks

- Place the report in your repository alongside the `tests` folder containing all six referenced chart images. I couldn't verify those links from the attachment alone.
- Include the checked charts, alternative texts and supplementary tables in your final project PDF.
- Add this interaction to your AI-INDEX.

**No further accessibility testing is currently necessary.** You can move on to the next exercise.