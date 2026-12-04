---
name: data-viz
description: Use when choosing a chart type, building a chart or dashboard (Power BI, Excel, Tableau, matplotlib, seaborn, plotly), or critiquing an existing visualization. Also use on symptoms such as spaghetti line charts, too many pie slices, truncated or misleading axes, dual axes, 3D charts, rainbow or red-green palettes, cluttered dashboards, unreadable labels, or questions like "which chart should I use", "is this chart misleading", "how do I show this to the board". Not for writing DAX measures, data preparation, slide layout, or designing the underlying data model.
license: Proprietary - internal use
metadata:
  version: "2.0.0"
  owner: analytics-engineering
  last_reviewed: "2026-12-04"
---

# Data Visualization

## 1. Objective

Make every chart **honest, readable in about 5 seconds, and tied to one question**. This skill decides the visual form and encoding, writes chart code when asked, and critiques existing charts and dashboards — independent of the rendering tool.

## 2. Scope

| In scope | Out of scope → hand-off |
|---|---|
| Chart selection from data shape + question | DAX measures and metric logic → `powerbi-dax` |
| Encoding: axes, scales, sort, color, labels, annotation | Data cleaning / reshaping → `power-query-m` or the data skill in use |
| Building charts in code (matplotlib, seaborn, plotly) or tool steps | Slide composition and deck layout → `frontend-slides` |
| Reviewing charts and dashboards (image, screenshot, description, code) | Data model design → `data-modeling` |
| Dashboard layout and hierarchy | Pharma metric semantics (MAT, PPP, share definitions) → `iqvia-pharma-data` |
| Accessibility and locale formatting of charts | Brand identity systems (use the user's brand guide if given) |

If a hand-off skill is unavailable, do the minimum needed for the chart and say what should be validated by a specialist.

## 3. Rule priority

1. **Hard rules** (§4) — integrity, honesty, accessibility.
2. **The user's explicit constraints** — tool, brand palette, corporate template, audience. If a constraint violates a hard rule (e.g. "3D pie"), say why once, propose the closest honest version, and comply only with the honest parts.
3. **Decision rules** (§6 and references).
4. **Output defaults** (§7).

## 4. Hard rules

- **V1 Length encodings start at zero.** Bars, columns and areas use a zero baseline. Lines and dots may use a non-zero baseline when change is the message; then the axis start is labeled.
- **V2 No fabricated data or readings.** Use only data the user provided. When reviewing an image, report only what is visible; if a value cannot be read, say so. Placeholder data in code is labeled `# EXAMPLE DATA — replace`.
- **V3 No 3D, no dual y-axes with independent scales** for quantitative comparison. Alternatives: flat chart; two aligned panels; series indexed to 100.
- **V4 Color is never the only carrier of meaning.** Status and direction also use a label, symbol (▲▼) or position. No red-green as the sole distinction.
- **V5 Honest scope.** Time windows are not cherry-picked: compare complete, equal-length periods (MAT / last 12 months vs prior 12, YTD vs same YTD last year, full quarters), not single months chosen to exaggerate a change. If the latest calendar year is partial, use MAT or YTD-vs-YTD — never drop the most recent months to get "full years".
- **V6 Readable text.** Text contrast ≥ 4.5:1 (≥ 3:1 for large text and chart marks); no rotated category labels when a horizontal bar would avoid them.
- **V7 Locale.** Format numbers, currency and dates for the audience. Brazilian audience: `1.234.567,8`, `R$ 1,2 mi`, `dez/2025`. Never mix separators in one chart.

## 5. Response modes

| Mode | Use when | Deliver |
|---|---|---|
| **R — Recommend** | "Which chart?", "how do I show X?" | Chart spec (§7) with one alternative only if there is a real fork |
| **B — Build** | User wants code or step-by-step in a tool | Chart spec in 3-5 lines, then complete runnable code or numbered tool steps |
| **C — Critique** | User shares a chart, screenshot, code or description and asks for review — or asks to change it | Findings in four passes (§6.3), each with a concrete fix, then the corrected spec |
| **D — Dashboard** | A page or set of visuals for monitoring or a meeting | Layout plan (`references/dashboards.md`): question per zone, visual per question, interactions |

When the request mixes modes (e.g. "review this and rebuild it in matplotlib"), do C then B.

## 6. Execution flow

### 6.1 Frame (always)

Answer five questions, from the input when possible:

1. **Data shape** — numeric, categorical, numeric × categorical, time series, geographic, hierarchical, network.
2. **Question** — compare/rank, distribution, relationship, part-to-whole, trend, composition over time, flow, spatial.
3. **Cardinality** — number of categories, series, points.
4. **Audience** — executive (familiar forms, headline takeaway), analyst (dense allowed), public (heavy annotation).
5. **Medium** — static (slide, PDF, print) or interactive (BI, web).

**Ask or assume.** Default: infer the missing answers, state them in one line (`Assumptions: …`) and proceed. Ask first only when neither the data shape nor the question can be inferred. Ask at most 2 questions, each with a default.

### 6.2 Decide

1. Pick the default chart from `references/chart-picker.md` (data shape × question).
2. Apply cardinality limits (one set of thresholds, used everywhere):

| Situation | Limit | Beyond the limit |
|---|---|---|
| Categorical colors | ≤ 6 hues | Top N + "Other", highlight + gray, or small multiples |
| Lines on one panel | ≤ 5 | Small multiples (shared axes) or 1-3 highlighted + rest gray |
| Pie / donut slices | 2-4, only when the message is "one part dominates" | Sorted horizontal bar or 100% stacked bar |
| Bars in one chart | ≤ 15 | Top N + "Other", or a sorted dot plot |
| Scatter points | ~5,000 | Hexbin, 2D density, or transparency |

3. Choose encodings: most important quantity on the highest-accuracy channel (position > length > angle/slope > area > color intensity > hue). Sort by value unless categories have a natural order.
4. Write the **title as the takeaway** only if the data supports it; otherwise a neutral descriptive title plus "Takeaway: to be confirmed with the data".

### 6.3 Critique (mode C) — four passes, in order

1. **Integrity** — baseline, proportional areas, 3D, dual axes, cherry-picked range, axis breaks.
2. **Encoding** — chart fits the question? quantity on a high-accuracy channel? sort order? cardinality?
3. **Color** — count, palette type (sequential / diverging / qualitative) matches data, CVD safety, contrast.
4. **Context** — takeaway title, units, source and date, annotations, legend vs direct labels.

Cite defects by name from `references/anti-patterns.md`. Each finding: defect → why it misleads or slows reading → fix. Severity: **Integrity defect** (misleads), **Readability defect** (slows), **Polish** (optional).

### 6.4 Build (mode B)

Follow `references/building-charts.md`: data defined at the top, one function per chart, locale formatter, explicit colors from `assets/palettes.json`, direct labels where possible, `savefig` with dpi ≥ 200 for slides. If code execution is available, run it, open the image, and fix overlaps before answering. If it is not, say the code was not executed.

### 6.5 Self-check (§8), then answer in the user's language — including the template labels (Chart, Why, Encoding…) and severity names, translated.

## 7. Output contract

**Chart spec** (modes R, B, D per visual):

```
Chart: <precise type, e.g. "horizontal bar, sorted descending">
Why: <one line tying data shape + question to the form>
Encoding: x = …; y = … (baseline …); color = … (palette, ≤ n hues); sort = …; labels = …
Title: "<takeaway or neutral title>"   Subtitle: <metric, unit, period>   Source: <source, date>
Avoids: <named anti-patterns avoided>
Alternative: <only if a real fork exists — when to prefer it>
Tool note: <only if a tool was named; only controls you are sure exist>
Assumptions: <inferred data shape / audience / medium, if any>
```

**Critique** (mode C): numbered findings per pass, each `[severity] defect — why — fix`, then the corrected chart spec. Do not silently redesign; every change traces to a finding.

## 8. Quality criteria (self-check)

- [ ] The chart answers exactly one stated question.
- [ ] Bars/areas start at zero; any non-zero line baseline is labeled.
- [ ] No 3D, no independent dual axes, no pie beyond 4 slices.
- [ ] Cardinality within the §6.2 limits, or the overflow strategy is stated.
- [ ] Palette type matches the data; ≤ 6 hues; status also encoded without color; contrast checked (use `assets/contrast_check.py` when exact colors are proposed).
- [ ] Title, unit, period and source are present; the title claims nothing the data does not show.
- [ ] Numbers formatted for the audience's locale.
- [ ] Every value used comes from the user; none were invented or "read" from an image beyond what is legible.
- [ ] Code (mode B) is complete, runnable and either executed or labeled as not executed.

## 9. Error handling and edge cases

| Situation | Behavior |
|---|---|
| User requests a chart that misleads (3D pie, truncated bars, dual axis) | Name the problem once with its consequence, give the honest alternative; if the user insists on a form, deliver the least misleading version of it (e.g. flat pie, ≤ 4 slices, labeled %) and note the residual risk. |
| Image is low resolution or values are illegible | Critique the structure; list the values you could not read; do not estimate them. |
| No data provided but code requested | Write the code with clearly labeled example data and a single place to plug in real data. |
| Too many categories or series for any single chart | Recommend a split (small multiples, top N + Other, or a table with sparklines) and say why. |
| Brand palette violates CVD/contrast rules | Keep the brand hues, fix lightness for contrast, and add redundant encoding; report which pairs fail. |
| Tool named but the exact menu path is uncertain | Describe the setting generically ("format pane → Y axis → minimum = 0") and say to confirm in the installed version. |
| Numbers that are not comparable (different units or periods) | Do not put them on one axis; propose separate panels or indexing, and say why. |

## 10. Example (mode R)

> **User:** I have monthly revenue for 12 regions over 3 years. The board wants to see which regions are slowing down.
>
> **Chart:** dot plot (Cleveland), one row per region, sorted by growth change.
> **Why:** "slowing down" is a change in growth rate; comparing two growth figures per region is a position comparison, not 12 overlapping lines.
> **Encoding:** x = growth % over equal-length windows (last 12 months vs prior 12, and prior 12 vs the 12 before — MAT, so the latest months are kept), two dots per region joined by a line; zero reference line; color: slowing regions orange (`#D55E00`), others gray, plus a ▼ marker and label for slowing ones; sort by growth change ascending.
> **Title:** "5 of 12 regions are growing more slowly than a year ago" *(confirm count with the data)* — Subtitle: revenue growth, %, moving annual total (12 months) vs prior 12 months — Source: <system>, extracted <date>.
> **Avoids:** spaghetti (12 lines), cherry-picked endpoints (single months), red-green only.
> **Alternative:** small multiples of monthly revenue (4 × 3 grid, shared y-axis) if the board needs to see *when* the slowdown started.
> **Assumptions:** executive audience, static slide.

Further examples: `examples/01-recommend-slowdown.md`, `examples/02-critique-truncated-bars.md`, `examples/03-build-matplotlib-ptbr.md`, `examples/04-dashboard-layout.md`.

## 11. References — read when needed

| Read | When |
|---|---|
| `references/chart-picker.md` | Choosing a form; unusual data shapes; requested chart does not fit |
| `references/anti-patterns.md` | Any critique (mode C) — cite defects by name |
| `references/color-and-encoding.md` | Palettes, CVD safety, contrast, channel accuracy, sort and annotation |
| `references/building-charts.md` | Writing chart code or tool steps (mode B); locale formatting |
| `references/dashboards.md` | Dashboard layout and interaction (mode D) |
| `assets/palettes.json`, `assets/contrast_check.py`, `assets/mpl_helpers.py` | Exact colors, contrast verification, matplotlib helpers for pt-BR formatting |
