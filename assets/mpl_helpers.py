"""matplotlib helpers used by the data-viz skill (mode B).

- Locale formatting for Brazilian audiences without depending on OS locales
  (setlocale is unreliable across machines and containers).
- A sorted horizontal bar chart with highlight + gray and direct labels.
- A clean base style (no top/right spines, faint grid, readable sizes).

Copy this file next to the user's script or paste the functions you need.
Requires matplotlib >= 3.6. Colors come from palettes.json (verified for contrast).
"""
from __future__ import annotations

import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

HIGHLIGHT = "#D55E00"
ACCENT = "#0072B2"
CONTEXT = "#949494"
TEXT_PRIMARY = "#333333"
TEXT_SECONDARY = "#595959"
GRID = "#E5E5E5"


def fmt_br(value: float, decimals: int = 0) -> str:
    """1234567.8 -> '1.234.568' (decimals=0) or '1.234.567,8' (decimals=1)."""
    s = f"{value:,.{decimals}f}"
    return s.replace(",", "§").replace(".", ",").replace("§", ".")


def fmt_brl_compact(value: float) -> str:
    """Compact Brazilian currency: 1234567.8 -> 'R$ 1,2 mi'; 98765.4 -> 'R$ 98,8 mil'."""
    sign = "-" if value < 0 else ""
    v = abs(value)
    for limit, suffix in ((1e9, "bi"), (1e6, "mi"), (1e3, "mil")):
        if v >= limit:
            return f"{sign}R$ {fmt_br(v / limit, 1)} {suffix}"
    return f"{sign}R$ {fmt_br(v, 0)}"


def br_axis_formatter(compact_currency: bool = True) -> FuncFormatter:
    """Tick formatter for value axes."""
    if compact_currency:
        return FuncFormatter(lambda x, _pos: fmt_brl_compact(x) if x else "0")
    return FuncFormatter(lambda x, _pos: fmt_br(x, 0))


def apply_base_style(ax: plt.Axes) -> None:
    """Remove chart junk while keeping orientation cues."""
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.spines["left"].set_color(TEXT_SECONDARY)
    ax.spines["bottom"].set_color(TEXT_SECONDARY)
    ax.tick_params(colors=TEXT_SECONDARY, labelsize=11)
    ax.set_axisbelow(True)


def sorted_hbar(
    labels: list[str],
    values: list[float],
    *,
    title: str,
    subtitle: str,
    source: str,
    highlight: set[str] | None = None,
    label_fmt=fmt_brl_compact,
    figsize: tuple[float, float] = (8, 4.5),
):
    """Horizontal bars sorted descending (largest on top), zero baseline, direct labels.

    Bars in `highlight` use the highlight color, the rest gray. With no highlight,
    all bars use the accent color (single hue: color carries no meaning).
    Returns (fig, ax).
    """
    if len(labels) != len(values):
        raise ValueError("labels and values must have the same length")
    pairs = sorted(zip(labels, values), key=lambda p: p[1])  # ascending -> largest drawn on top
    labs = [p[0] for p in pairs]
    vals = [p[1] for p in pairs]
    if highlight:
        colors = [HIGHLIGHT if lab in highlight else CONTEXT for lab in labs]
    else:
        colors = [ACCENT] * len(labs)

    fig, ax = plt.subplots(figsize=figsize)
    bars = ax.barh(labs, vals, color=colors)
    ax.set_xlim(0, max(vals) * 1.18 if max(vals) > 0 else 1)  # zero baseline + room for labels
    ax.xaxis.set_visible(False)  # direct labels replace the value axis
    apply_base_style(ax)
    ax.spines["bottom"].set_visible(False)
    for bar, v in zip(bars, vals):
        ax.text(bar.get_width() + max(vals) * 0.01, bar.get_y() + bar.get_height() / 2,
                label_fmt(v), va="center", ha="left", fontsize=11, color=TEXT_PRIMARY)
    fig.suptitle(title, x=0.01, ha="left", fontsize=14, fontweight="bold", color=TEXT_PRIMARY)
    ax.set_title(subtitle, loc="left", fontsize=11, color=TEXT_SECONDARY)
    fig.text(0.01, 0.01, source, fontsize=9, color=TEXT_SECONDARY, ha="left")
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    return fig, ax


if __name__ == "__main__":
    # Smoke test with EXAMPLE DATA — replace
    assert fmt_br(1234567.8, 1) == "1.234.567,8"
    assert fmt_brl_compact(1234567.8) == "R$ 1,2 mi"
    assert fmt_brl_compact(98765.4) == "R$ 98,8 mil"
    assert fmt_brl_compact(-2500) == "-R$ 2,5 mil"
    fig, _ = sorted_hbar(["Farmácia", "Hospital", "Governo"], [1234567.8, 456789.1, 98765.4],
                         title="Farmácia concentra 69% das vendas", subtitle="Vendas por canal, R$, 2025",
                         source="Fonte: EXAMPLE DATA")
    fig.savefig("mpl_helpers_smoke.png", dpi=100)
    print("smoke test ok")
