# Color, encoding, and accessibility

This reference covers the visual channels that encode data (color, position, length, angle, area) and the accessibility rules that bind them.

## Channel accuracy (Cleveland & McGill 1984; Mackinlay 1986)

For **quantitative** values, people decode visual channels with decreasing accuracy roughly in this order:

| Rank | Channel | Example |
|---|---|---|
| 1 | Position on a common aligned scale | Bars or dots on one shared axis |
| 2 | Position on identical but non-aligned scales | Same axis repeated across small multiples |
| 3 | Length, direction, angle | Bar length without common baseline; slope; pie angle |
| 4 | Area | Bubble size, treemap rectangle |
| 5 | Volume, curvature | 3D bars (avoid) |
| 6 | Shading, color saturation / lightness | Heatmap intensity |

Hue is not a quantitative channel at all — use it for categories.

**Rule:** put the most important quantity on the highest-ranked channel available. Bars and dots beat pies because they use position/length rather than angle and area. Note: these channels are often called "pre-attentive", but pre-attentive processing (pop-out of a different color or shape) is a separate idea — use it for highlighting, not for quantitative ranking.

## Palette types — pick the right one

| Palette type | Use for | Example | Examples of palette |
|---|---|---|---|
| **Sequential** | Ordered or magnitude data: low → high | Population density, age, time | `viridis`, `Blues`, `YlOrRd` |
| **Diverging** | Data with meaningful midpoint, deviation from a center | Profit/loss, change vs target, hot/cold relative to zero | `RdBu`, `BrBG`, `PiYG` |
| **Qualitative (categorical)** | Unordered groups | Region, product, team | `Set2`, `Tab10`, `Dark2` |
| **Single-hue muted (gray)** | Context / background data | Other items behind 2–3 highlights | Gray ramp |

**Mismatch is a defect.** A sequential ramp on regions looks like a ranking ("dark = best"). A qualitative palette on a magnitude implies wrong order. See `anti-patterns.md` defect 12.

## Color vision deficiency (CVD)

~8% of men and ~0.5% of women have some form of CVD. The most common is deuteranomaly (red-green confusion).

**Safe categorical pairs:**
- Blue / orange
- Blue / yellow
- Black / orange
- Purple / yellow

**Avoid as sole encoding:**
- Red / green
- Red / brown
- Green / brown
- Light blue / pink

**CVD-safe sequential palettes:**
- `viridis` (purple → yellow, perceptually uniform, CVD-safe, grayscale-safe)
- `cividis` (blue → yellow, designed for CVD)
- `inferno`, `magma`, `plasma` (perceptually uniform)

**CVD-safe diverging:**
- `RdBu` (red-blue, midpoint white) — usable because the contrast is blue/red, not red/green
- `BrBG` (brown-teal)
- `PuOr` (purple-orange)

**Test before shipping:** simulate CVD with a simulator (e.g. Coblis, or the CVD emulation in browser devtools) and check contrast with `assets/contrast_check.py`.

## Redundant encoding rule

Critical state (positive/negative, alert/ok, increase/decrease) must use **at least two** encodings, not color alone:

- Color + icon (▲ green, ▼ red)
- Color + label ("(+5%)" "(-3%)")
- Color + position (above/below a baseline)
- Color + pattern (solid/hatched in print)

A bar chart that uses red for "below target" and green for "above target" is not enough. Add the label or the directional symbol.

## Highlight + gray — concrete recipe

Use the verified roles in `assets/palettes.json` (all pass WCAG 3:1 for marks on white):

| Element | Color | Contrast on white |
|---|---|---|
| Highlighted series (1-3) | `#D55E00` (vermillion) | 3.9:1 |
| Second focus / comparator | `#0072B2` (blue) | 5.2:1 |
| Context series | `#949494` (gray) | 3.0:1 |
| Reference line (target, mean), dashed | `#767676` | 4.5:1 |
| Axis labels, subtitle, source | `#595959` | 7.0:1 |
| Titles, data labels, annotations | `#333333` | 12.6:1 |

Lighter grays (e.g. `#D3D3D3`, 1.5:1) make context lines nearly invisible and fail WCAG for meaningful marks; use them only for decorative gridlines. Verify any custom color with `python3 assets/contrast_check.py "<fg>" "<bg>"`.

For a report about one "host" product (e.g. the client's brand): host in the highlight color, named comparators in the accent color, all others in context gray.

## Color count limits

| Number of categories | Approach |
|---|---|
| 2 | Two contrasting hues from a qualitative palette |
| 3–5 | Full qualitative palette, distinct hues |
| 6 | Last comfortable upper limit for categorical color |
| 7+ | **Stop.** Either group below top N into "Other", or switch to small multiples (one panel per category, color no longer encodes the category) |

## Contrast and accessibility

| Standard | Minimum ratio | Applies to |
|---|---|---|
| WCAG AA — body text | 4.5 : 1 | Normal text against background |
| WCAG AA — large text | 3.0 : 1 | Text ≥ 18pt or ≥ 14pt bold |
| WCAG AAA — body text | 7.0 : 1 | High-accessibility contexts |
| WCAG AA — graphical objects | 3.0 : 1 | Chart elements vs adjacent color |

**Practical defaults:**
- Body text on white: gray no lighter than `#595959`
- Axis labels: not lighter than `#666666`
- Gridlines: `#E5E5E5` or lighter (they should recede)

Test with the Contrast tool in browser devtools or the WebAIM contrast checker.

## Direct labels vs legends

A legend is a separator that adds a lookup step. Direct labels (label placed near the data) remove the lookup. Use direct labels when:

- Lines/bars have enough space at their end
- Categories are stable across views (not filtered)
- Print or static export

Use a legend when:
- Series are densely packed and can't be labeled at the end
- The chart is interactive and hover reveals identity
- There are many small categories

## Sort order encodes meaning

Sorting is an encoding decision, not a default.

| Data shape | Best sort |
|---|---|
| Comparison / ranking | **By value, descending** (largest at top in horizontal bar, leftmost in vertical) |
| Ordinal categories (Mon–Fri, Q1–Q4, S–XL) | **By natural order** |
| Stable groupings (regions of a country) | **Alphabetical** or **geographic** (north-south) |
| Part-to-whole stacked | **Stable across panels**, important segment at the base |
| Multi-panel comparison | **Same sort across panels**, so eye can scan |

Default alphabetical sort by category name is almost always wrong for comparison charts.

## Annotation strategy

The chart is not the conclusion. Annotation makes the conclusion explicit:

- **Title:** state the takeaway as a sentence ("Sales declined 12% in Q3"), not the metric ("Sales by Quarter").
- **Subtitle:** the metric being plotted, units, denominator.
- **Source + date:** below the chart, small.
- **Callout:** an arrow or label pointing at the relevant point (the anomaly, the inflection, the comparison target).
- **Reference line/band:** target value, mean, prior period — labeled where it sits.
- **Units on axis:** "$M", "%", "units", "days". Always.

A great chart is readable in 3 seconds without the surrounding text. If yours needs prose to be understood, more annotation will help more than more chart.

## Tool-specific notes (only when the user named the tool)

Keep tool notes to settings you are sure exist; otherwise describe the setting generically and ask the user to confirm it in their version.

- **Power BI:** theme JSON (View → Themes → Customize / Browse) to set a CVD-safe palette once; conditional formatting rules for redundant status encoding; check "Show items with no data" when categories silently disappear.
- **Excel:** set axis bounds explicitly (Format Axis → Bounds → Minimum = 0) — automatic bounds can truncate bar charts; remove default gridlines and chart borders.
- **matplotlib / seaborn:** use explicit hex colors from `assets/palettes.json`; `seaborn.color_palette("colorblind")` is an acceptable categorical default; sequential `cividis` or `viridis`.
- **Tableau:** the built-in "Color Blind" palette is a CVD-friendly categorical set; diverging palettes are set in Edit Colors with a chosen center.
- **plotly:** `template="simple_white"` as a clean base; set `separators=",."` in the layout for pt-BR number formatting.

When the user did not name a tool, stay tool-agnostic.
