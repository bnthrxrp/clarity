# Dashboards (mode D)

A dashboard is a set of answers to a short list of recurring questions — not a container for every available chart.

## Plan before visuals

1. **Purpose and audience** — monitoring (daily/weekly operations), review (monthly meeting), or exploration (analysts). One page serves one purpose.
2. **Questions** — list 3-7 questions the page must answer, in priority order. Each visual maps to one question; a visual with no question is removed.
3. **Grain and period** — the default period (last closed month, MAT, YTD) and comparison (prior year, target), stated on the page.

## Layout

- **Top band — KPIs**: 3-6 cards. Each card: value, comparison with sign and ▲/▼, period. Same comparison basis across cards.
- **Middle — drivers**: trend of the main KPI (line, complete periods) and its main breakdown (sorted bar).
- **Bottom — detail**: table or small multiples for drill-down.
- Reading order follows importance (top-left first in left-to-right languages).
- Align to a grid; consistent visual sizes for comparable content.
- One global filter area (period, business unit) at the top or left; avoid per-visual hidden filters.
- Show the **data refresh date** and source on the page.

## Interaction (interactive tools)

- The **default view** must answer the top questions without clicking (overview first, details on demand).
- Cross-filtering only where it helps a question; disable it on visuals where it creates confusing partial totals.
- Drill-through / tooltips for detail rather than more visuals on the main page.
- Dropdowns should not hide the main comparison (anti-pattern 14).

## Consistency rules

- Same metric → same color and same format everywhere on the page.
- Same category → same color across visuals (e.g. the host brand is always the highlight color).
- At most ~8 visuals per page for executive review pages; more for analyst exploration pages.
- Units and periods stated once per visual (subtitle) and globally (header).

## Output for mode D

```
Purpose: <monitoring | review | exploration> — Audience: <...> — Default period: <...>
Questions → visuals:
  Q1 <question> → <chart spec, short form>
  Q2 ...
Layout: <zones in reading order>
Filters & interactions: <...>
Data notes: <refresh, source, known caveats>
```

Then give the full chart spec (SKILL §7) only for visuals that are non-obvious.
