# Anti-patterns catalogue

When critiquing a chart, walk this list and name every defect you find by its formal label. Each entry below gives the symptom, the underlying principle violated, and the concrete fix.

## Severity labels used in critiques

- **Integrity defect** — the chart can lead to a wrong conclusion (defects 1, 2, 4, 9, 10, 11, 12). Always fix.
- **Readability defect** — the right conclusion takes too long or needs the legend (3, 5, 6, 7, 13, 14, 15, 16). Fix unless a constraint prevents it.
- **Polish** — style and clutter (8). Fix when cheap.

## The defects

### 1. Truncated baseline on length-encoded chart
**Symptom:** Bar, column, or area chart with y-axis starting above zero (e.g., y starts at 50 when values range 60–80).
**Principle violated:** Graphical integrity / Lie Factor (Tufte). Length must be proportional to value. Truncation inflates differences visually — a 5% real gap can look like a 5x gap.
**Fix:** Start the y-axis at zero. If you need to show fine detail, use a **dot plot** or **line chart** (where non-zero baselines are acceptable when the change is the message and the baseline is labeled).
**Note:** Line charts MAY use non-zero baselines because they encode change-over-time via slope, not via length from a baseline.

### 2. 3D effects on any chart
**Symptom:** Pie, bar, area, or column chart with perspective rendering, drop shadow, or beveled edges.
**Principle violated:** Data-ink ratio + graphical integrity. The third dimension is decorative and distorts the read — perspective makes back items look smaller, and angle/area perception degrades further.
**Fix:** Flatten to 2D. If a third dimension matters, encode it via color or size (bubble), not via fake depth.

### 3. Pie chart with > 4 slices (or without a dominant part)
**Symptom:** Pie or donut chart with more than 4 slices, or slices of similar size.
**Principle violated:** Perceptual accuracy (Cleveland & McGill). Angle and area are decoded far less accurately than position or length; similar slices cannot be ranked by eye.
**Fix:** Horizontal bar chart sorted descending, labeled with %. If part-to-whole must be visible, a single 100% stacked bar. Pie/donut only for 2–4 parts when the message is "one part dominates".

### 4. Dual y-axis
**Symptom:** Single chart with two y-axes (left and right), each measuring a different variable (e.g., revenue $ and units sold).
**Principle violated:** Graphical integrity. The relative scaling of the two axes is arbitrary, which manufactures or hides correlation. Readers consistently misread the relationship.
**Fix:** Two separate charts (small multiples, shared x-axis). Or, if comparing trajectories, **index both series to 100 at a baseline date** and plot on one axis.
**Rare exception:** Bullet chart with target overlay, where the second "axis" is a single reference line. Even here, prefer it explicit.

### 5. Spaghetti chart
**Symptom:** Line chart with more than 5 series on one panel, lines crossing and obscuring each other.
**Principle violated:** Pre-attentive overload. Cognitive cost rises non-linearly with line count.
**Fix:** **Small multiples** (grid of mini line charts, shared y). Or **highlight + gray**: 1–3 series in saturated color, rest muted to gray as context. Or **slope chart** if only endpoint comparison matters.

### 6. Red-green color pair as sole encoding
**Symptom:** Positive/negative, good/bad, or any binary state shown only via red vs green.
**Principle violated:** Accessibility (color vision deficiency). Roughly 8% of men and 0.5% of women of Northern European ancestry have red-green deficiency; prevalence varies by population.
**Fix:** Use **blue-orange** or **blue-yellow** (CVD-safe). Add **redundant encoding**: an icon (▲/▼), a label, or position. Red and green can stay as accents *with* the redundant encoding.

### 7. More than 6 categorical colors
**Symptom:** Stacked bar, line, or scatter with 7+ categorical hues.
**Principle violated:** Color perception. Beyond ~6 hues, viewers cannot reliably map color back to label, even with a legend.
**Fix:** Group below the top N into "Other". Use small multiples (one chart per category, no color encoding needed). Or sort the stacked bar so the comparable parts are adjacent.

### 8. Chart junk
**Symptom:** Heavy gridlines, borders, backgrounds, gradients, drop shadows, decorative icons, redundant titles.
**Principle violated:** Data-ink ratio (Tufte). Every pixel not encoding data competes with the data.
**Fix:** Erase gridlines (or make them very faint). Remove borders. Replace legend with direct labels. Use plain backgrounds. Keep title concise.

### 9. Missing zero baseline marker on a deliberately-truncated line chart
**Symptom:** Line chart with non-zero y-axis baseline and no explicit indicator (no axis break symbol, no zero-reference, no caption).
**Principle violated:** Half-honest integrity. Even when truncation is justified (showing fine variation in trend), the truncation must be made explicit.
**Fix:** Add a small axis-break symbol (≈ or zigzag), or label the y-axis start value prominently, or add a faint zero-reference line at the bottom.

### 10. Misleading title
**Symptom:** Title that states a conclusion not supported by the data shown ("Sales soaring!" on a chart with a 1% increase), or a neutral title hiding the lead ("Sales by Region" when the lead is "Q3 collapsed in LATAM").
**Principle violated:** Editorial integrity + audience-centric design. The title is part of the chart and frames the read.
**Fix:** Write the title as the **takeaway**: a complete sentence stating what the chart shows. Subtitle = the metric being plotted. Source + date below.

### 11. Cherry-picked range
**Symptom:** Time series starting/ending at endpoints that exaggerate or hide a trend. E.g., "growth since 2020" when 2020 was the bottom.
**Principle violated:** Graphical integrity (lying through scope).
**Fix:** Show the full meaningful range. If a sub-range is the focus, present it as a zoom panel alongside the full series.
**Variant — single-period endpoints:** comparing one month against another month (e.g. Jan-2023 vs Dec-2025) in a noisy or seasonal series. Compare complete, equal-length periods (MAT, YTD vs prior YTD, same quarter) instead. Do not over-correct by dropping a partial latest year: that hides the most recent months.

### 12. Encoding category as ordered (or vice versa)
**Symptom:** Sequential color palette (light-to-dark) used for unordered categories (regions, products), or qualitative palette used for ordered data (years, ratings).
**Principle violated:** Encoding-to-data mismatch.
**Fix:** Categories → qualitative palette (distinct hues). Ordered → sequential (one hue, varying luminance). Diverging-around-center → diverging (two hues meeting at neutral).

### 13. Over-visualizing simple data
**Symptom:** A chart of 3 numbers ("Q1: 100, Q2: 110, Q3: 105") rendered as an animated 3D bar with a gradient background.
**Principle violated:** Form > function. Three numbers are easier to read as three numbers.
**Fix:** When n ≤ ~4 and there is no trend or shape to perceive, use a small text or table. Add a sparkline if a trend matters.

### 14. Dropdowns hiding the data
**Symptom:** Dashboard where the user must change a filter or dropdown to see each metric, with no comparison possible at a glance.
**Principle violated:** Detail-on-demand should *follow* an overview, not replace it.
**Fix:** Show the overview (all key metrics at once, summarized) on the default view. Reserve dropdowns for drilling into a specific dimension.

### 15. Unformatted or inconsistent numbers
**Symptom:** Raw values like `1234567.8`, mixed separators (`1,234.5` next to `1.234,5`), missing units or currency, too many decimals.
**Principle violated:** Readability and locale.
**Fix:** Format for the audience (pt-BR: `1.234.567,8`, `R$ 1,2 mi`), one unit per axis stated in the subtitle or axis title, decimals only where they change the reading.

### 16. Rotated or truncated category labels
**Symptom:** Vertical bar chart with long names rotated 45-90° or cut with "…".
**Principle violated:** Readability.
**Fix:** Switch to a horizontal bar chart; wrap long labels onto two lines.

## Quick critique pass

For any chart shown to you, scan in this order and name every defect found:

1. Integrity: defects 1, 2, 4, 9, 11
2. Encoding: defects 3, 5, 12, 13, 16
3. Color: defects 6, 7
4. Context: defects 8, 10, 14, 15

Report defects by name and number ("Truncated baseline (1)") with severity and fix. Do not silently rewrite — flag what changes and why.
