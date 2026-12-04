# Exemplo 04 — Modo D (dashboard)

**Entrada**

> Preciso de um dashboard mensal de vendas para o comitê comercial no Power BI.

**Saída esperada (condensada)**

```
Propósito: revisão mensal — Público: comitê comercial — Período padrão: último mês fechado, com YTD e comparação vs ano anterior e vs meta
Perguntas → visuais:
  Q1 Estamos na meta? → 4 cartões KPI: Receita, Volume, Margem %, Atingimento % (valor, ▲/▼ vs AA, período)
  Q2 Qual a tendência? → linha da receita mensal 24 meses, meses completos, linha de meta tracejada #767676
  Q3 Onde ganhamos/perdemos? → barras horizontais ordenadas da variação vs AA por região (divergente: azul queda / laranja alta, com sinal no rótulo)
  Q4 Quais produtos explicam? → tabela top 10 produtos com sparkline e variação
Layout: faixa de KPIs no topo → tendência (esq.) + variação por região (dir.) → tabela
Filtros e interações: período e unidade de negócio no topo; drill-through de região para produto
Notas de dados: data de atualização e fonte no cabeçalho; meta mensal vem de fato própria (grain mês × região)
```

Premissas: público executivo, uso em reunião (projetado). Medidas DAX → `powerbi-dax`; modelo de metas vs realizado → `data-modeling`.
