# Building charts (mode B)

How to turn a chart spec into code or tool steps that work the first time.

## Code requirements

1. **Complete and runnable** — imports, data, figure, save. No `...` placeholders in executable lines.
2. **Data at the top**, in one structure (`dict`, list of tuples, or `pandas.DataFrame`). If the user gave no data, mark it `# EXAMPLE DATA — replace` and keep one place to plug real data in.
3. **One function per chart** with the data as a parameter, so the chart can be regenerated.
4. **Explicit colors** from `assets/palettes.json`; never rely on library defaults for meaning.
5. **Zero baseline** set explicitly for bars (`ax.set_xlim(0, …)` / `ax.set_ylim(0, …)`).
6. **Direct labels** instead of legends when there are ≤ 6 series with room at the end.
7. **Locale formatting** through a formatter function (below), not `locale.setlocale` — OS locales are often missing in containers and CI.
8. **Text hierarchy**: title (takeaway, bold, left-aligned), subtitle (metric, unit, period), source line at the bottom.
9. **Output**: `fig.savefig(path, dpi=200, bbox_inches="tight")` for slides; SVG for web when the user wants scalable output.
10. **Verify** — if you can execute code, run it and look at the image: overlapping labels, clipped text, wrong sort, legend covering data. Fix before answering. If you cannot execute, say "not executed".

## pt-BR number formatting

```python
def fmt_br(value, decimals=0):
    s = f"{value:,.{decimals}f}"
    return s.replace(",", "§").replace(".", ",").replace("§", ".")

def fmt_brl_compact(value):
    sign, v = ("-" if value < 0 else ""), abs(value)
    for limit, suffix in ((1e9, "bi"), (1e6, "mi"), (1e3, "mil")):
        if v >= limit:
            return f"{sign}R$ {fmt_br(v / limit, 1)} {suffix}"
    return f"{sign}R$ {fmt_br(v, 0)}"
```

`fmt_br(1234567.8, 1)` → `1.234.567,8`; `fmt_brl_compact(1234567.8)` → `R$ 1,2 mi`. Full helpers (axis formatter, base style, sorted bar with highlight): `assets/mpl_helpers.py`.

Other conventions for Brazilian audiences: months as `jan/25` or `jan/2025`; percentages with comma (`12,5%`); "mil", "mi", "bi" for thousands, millions, billions. For English audiences use `1,234,567.8`, `$1.2M`.

## Minimal matplotlib skeleton

```python
import matplotlib.pyplot as plt
from mpl_helpers import sorted_hbar   # assets/mpl_helpers.py copied next to the script

data = {"Farmácia": 1234567.8, "Hospital": 456789.1, "Governo": 98765.4}  # EXAMPLE DATA — replace

fig, ax = sorted_hbar(
    list(data), list(data.values()),
    title="Farmácia concentra 69% das vendas",
    subtitle="Vendas por canal, R$, 2025",
    source="Fonte: <sistema>, extraído em <data>",
)
fig.savefig("vendas_por_canal.png", dpi=200, bbox_inches="tight")
```

When a helper file is not acceptable (the user wants one self-contained script), inline the functions you use.

## Tool steps (Power BI, Excel, Tableau)

Write numbered steps that name the visual and the setting, e.g.:

1. Insert a clustered bar chart (horizontal); Y-axis = Channel, X-axis = Sales.
2. Sort by Sales, descending.
3. X-axis: minimum = 0; turn on data labels; turn off the X-axis title if labels show values.
4. Colors: set the highlighted channel to `#D55E00`, the rest to `#949494`.

If you are not certain a setting exists under that exact name in the user's version, describe its purpose and say to confirm the location.

## Common build mistakes

| Mistake | Fix |
|---|---|
| Category order alphabetical by default | Sort by value; matplotlib `barh` draws the first item at the bottom — sort ascending before plotting |
| Overlapping tick labels | Horizontal bars, fewer ticks, or wrapped labels |
| Legend far from data | Direct labels at line ends or bar ends |
| Seaborn/plotly default palette carrying meaning | Explicit colors |
| Value labels with raw floats | Formatter function |
