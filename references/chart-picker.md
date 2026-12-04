# Chart picker — decision tree

Use this when the user's data shape + question does not have an obvious answer, or when you suspect there is a better-fitting form than what was requested.

The picker is 2-level: **data type** first, then **question (function)**. Read both axes before recommending.

## Level 1 — Data type

| Data type | What it looks like | Most common chart families |
|---|---|---|
| **Numeric (single continuous)** | One number per row: salaries, prices, response times | Histogram, density plot, box plot, violin |
| **Numeric (multiple continuous)** | Two or more numbers per row: height vs weight, ad spend vs revenue | Scatter, bubble, hexbin, 2D density, parallel coords |
| **Categorical** | One or more category columns, possibly with a count | Bar (horizontal/vertical), dot plot, lollipop, treemap |
| **Numeric + Categorical** | Category + value per row: sales by region, score by team | Bar, dot plot, box plot per group, ridgeline |
| **Time series** | Value(s) indexed by date/time | Line, area, slope, sparkline, calendar heatmap, gantt |
| **Geographic** | Values tied to places (country, region, point) | Choropleth, dot map, hex map, cartogram, flow map |
| **Network / relational** | Nodes + edges (people, accounts, flows) | Node-link, adjacency matrix, sankey, chord, arc |
| **Hierarchy / part-to-whole** | Nested categories summing to a whole | Treemap, sunburst, icicle, stacked bar, mosaic |

## Level 2 — Function (the user's question)

| Function | The user is asking… | Default chart | Alternatives |
|---|---|---|---|
| **Compare / rank** | "Which is biggest? Order them." | **Bar (horizontal, sorted desc)** | Dot plot, lollipop, slope (2 points), bullet (vs target) |
| **Distribute** | "What's the shape/spread of this number?" | **Histogram** | Density, box plot, violin, strip plot, ridgeline |
| **Relate / correlate** | "Do these two numbers move together?" | **Scatter** | Hexbin (>5k points), 2D density, connected scatter (time) |
| **Part-to-whole** | "How does the whole break down?" | **Sorted bar** (shares) or **100% stacked bar** | Treemap (many parts, hierarchy), waffle, marimekko; pie/donut only for 2-4 parts when one dominates |
| **Trend / change-over-time** | "Where is this going?" | **Line** | Area (cumulative), slope (2 points), sparkline (compact), small multiples |
| **Composition over time** | "How does the breakdown evolve?" | **Stacked area (normalized)** or **stream graph** | Stacked bars (discrete periods), 100% stacked bar |
| **Flow / transition** | "Where does what go?" | **Sankey** | Chord, alluvial, network arc |
| **Spatial** | "Where on the map?" | **Choropleth** (region) or **dot map** (point) | Hex map (avoids area distortion), cartogram, isarithm |
| **Specialized** | Multivariate, dense, or non-standard | Parallel coordinates, bullet, marimekko, heatmap | Radar only for 3-6 dimensions on a shared scale and a familiar audience |

## Picking the chart in 30 seconds

1. Find the row in Level 1 that matches the data.
2. Find the column in Level 2 that matches the question.
3. The intersection gives a default. The "alternatives" column tells you when to deviate.

If two functions apply ("compare and show change over time"), pick the *primary* question and accept that the other will be secondary. Trying to encode both in one chart is how dual-axis happens.

## Cardinality cheat sheet

| Cardinality | What works | What breaks |
|---|---|---|
| 2 categories | Anything | — |
| 3–4 categories | Bar, stacked bar; pie/donut only if one part dominates | — |
| 5 categories | Bar, stacked bar | Pie/donut |
| 6–10 categories | Bar (sorted), dot plot, lollipop | Pie (illegible), stacked area (color confusion) |
| 11–15 categories | Bar (sorted desc), dot plot | Pie, stacked anything, line per category |
| 16–20 categories | "Top N + Other" bar, dot plot, treemap | Single bar chart with all labels, any color-per-category |
| > 20 categories | Treemap, heatmap, "Top N + Other" grouping, faceted bar | Single-panel anything with category-as-color |
| 2 series over time | Line, slope | — |
| 3–5 series | Line with direct labels | — |
| 6–10 series | Small multiples, or 2–3 highlighted + rest in gray | Single-panel line (= spaghetti) |
| > 10 series | Small multiples, heatmap (series × time), top-N + aggregate | Any overlay |

## Non-obvious chart types worth knowing

These show up rarely but are *the right answer* in their niche. Recognize the trigger.

- **Slope chart** — Two time points, many series, "who changed and by how much?" Both endpoints visible. Use complete, equal-length periods (MAT, YTD vs prior YTD, full years only if the latest year is closed) as endpoints, never two single months picked from a noisy series.
- **Bullet chart** — Single value vs target with qualitative bands (poor/ok/good). Replaces gauges in dashboards. Designed by Stephen Few.
- **Dot plot (Cleveland)** — Comparison of values across categories. Reads cleaner than bars when the variation is small relative to the magnitudes (no truncation needed).
- **Lollipop chart** — Visual variant of bar: a line + dot. Lower data-ink than full bars; works well for ranking lists with many items.
- **Small multiples** — Grid of mini charts with shared axes. The single best fix for "too many series" and "too many categories".
- **Marimekko / mosaic** — Two-dimensional part-to-whole: width = one breakdown, height = another. Useful for portfolio analysis (segment × product).
- **Sankey** — Flow between states or stages. Powerful for funnels, energy flow, money flow. Requires analyst audience.
- **Sparkline** — Line chart inside a table cell. Compact trend next to a value.
- **Calendar heatmap** — Daily values in a year-grid layout. Reveals weekly/seasonal patterns.
- **Parallel coordinates** — Many continuous dimensions on parallel vertical axes, one line per record. For finding multivariate patterns in moderate-size datasets.
- **Ridgeline (joyplot)** — Stacked density plots. Good for showing how a distribution shifts across groups (e.g., income by year).
- **Hexbin** — Replaces scatter when points > ~5000. Bins points into hexagonal cells colored by count.
- **Connected scatter** — Two numeric variables over time, with a line connecting the points in chronological order. Shows trajectory, not just correlation.

## When the user requests a specific chart that doesn't fit

Don't silently substitute; and don't refuse. State that the requested chart has a problem for this case, name the problem (e.g., "pie chart with 12 slices fails Cleveland-McGill ranking for angle perception"), and offer the better-fitting alternative with a one-line justification. Let them override if they have a constraint you don't know about (e.g., "the team standard is pie charts").

## Single numbers and small tables

- One number that matters → a KPI card: value, comparison (vs target or prior period, with ▲/▼ and sign), period, and an optional sparkline.
- 2-4 numbers with no trend to perceive → a short table or text. A chart adds nothing.
- Many exact values to look up → a table with conditional formatting or sparklines, not a chart.
