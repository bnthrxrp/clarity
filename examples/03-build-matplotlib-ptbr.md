# Exemplo 03 — Modo B (construir em matplotlib, público brasileiro)

**Entrada**

> Monte em matplotlib um gráfico de vendas por canal para uma apresentação no Brasil: Farmácia 1234567.8, Hospital 456789.1, Governo 98765.4 (R$).

**Saída esperada**

**Gráfico:** barras horizontais ordenadas (maior no topo), base zero, rótulos diretos em R$ compacto. **Título:** "Farmácia concentra 69% das vendas" (1.234.567,8 / 1.790.122,3 = 68,97%). Cor única (a cor não carrega significado com 3 categorias já rotuladas).

```python
import matplotlib.pyplot as plt

def fmt_br(value, decimals=0):
    s = f"{value:,.{decimals}f}"
    return s.replace(",", "§").replace(".", ",").replace("§", ".")

def fmt_brl_compact(value):
    sign, v = ("-" if value < 0 else ""), abs(value)
    for limit, suffix in ((1e9, "bi"), (1e6, "mi"), (1e3, "mil")):
        if v >= limit:
            return f"{sign}R$ {fmt_br(v / limit, 1)} {suffix}"
    return f"{sign}R$ {fmt_br(v, 0)}"

def plot_sales_by_channel(data, path="vendas_por_canal.png"):
    items = sorted(data.items(), key=lambda kv: kv[1])          # barh desenha o 1º embaixo
    labels, values = [k for k, _ in items], [v for _, v in items]
    share_top = values[-1] / sum(values)

    fig, ax = plt.subplots(figsize=(8, 4.5))
    bars = ax.barh(labels, values, color="#0072B2")
    ax.set_xlim(0, max(values) * 1.18)                            # base zero + espaço p/ rótulos
    ax.xaxis.set_visible(False)
    for side in ("top", "right", "bottom"):
        ax.spines[side].set_visible(False)
    ax.tick_params(axis="y", labelsize=12, colors="#333333")
    for bar, v in zip(bars, values):
        ax.text(v + max(values) * 0.01, bar.get_y() + bar.get_height() / 2,
                fmt_brl_compact(v), va="center", fontsize=12, color="#333333")

    pct = fmt_br(share_top * 100, 0)
    fig.suptitle(f"{labels[-1]} concentra {pct}% das vendas", x=0.01, ha="left",
                 fontsize=15, fontweight="bold", color="#333333")
    ax.set_title("Vendas por canal, R$", loc="left", fontsize=11, color="#595959")
    fig.text(0.01, 0.01, "Fonte: <sistema>, extraído em <data>", fontsize=9, color="#595959")
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    fig.savefig(path, dpi=200, bbox_inches="tight")
    return fig

plot_sales_by_channel({"Farmácia": 1234567.8, "Hospital": 456789.1, "Governo": 98765.4})
```

Rótulos resultantes: `R$ 1,2 mi`, `R$ 456,8 mil`, `R$ 98,8 mil`. Se a apresentação exigir valores exatos, troque por `fmt_br(v, 2)` com "R$ " na frente (`R$ 1.234.567,80`).

*Código executado e imagem conferida* (quando há ferramenta de execução); caso contrário, informar "não executado".
