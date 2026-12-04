# data-viz

Skill de agente para **escolher, construir e criticar gráficos e dashboards** de forma honesta e legível — independente da ferramenta (Power BI, Excel, Tableau, matplotlib, seaborn, plotly).

| | |
|---|---|
| Versão | 2.0.0 (ver `CHANGELOG.md`) |
| Responsável | analytics-engineering |
| Idioma das instruções | Inglês (responde no idioma do usuário; formata números no padrão do público) |
| Modelos testados | Claude Haiku (mínimo suportado) e superiores |
| Skills relacionadas | `powerbi-dax`, `data-modeling`, `frontend-slides`, `iqvia-pharma-data` |

## O que faz

- 4 modos: **R** recomendar, **B** construir (código ou passos na ferramenta), **C** criticar, **D** dashboard.
- Regras invioláveis: base zero em barras, nada de 3D/eixo duplo, cor nunca como único portador de significado, períodos completos (sem extremos escolhidos a dedo), contraste WCAG, formatação de números por localidade (pt-BR: `1.234.567,8`, `R$ 1,2 mi`), nenhum valor inventado.
- Limiares únicos de cardinalidade (cores ≤ 6, linhas por painel ≤ 5, pizza 2–4 fatias, barras ≤ 15).
- Paleta verificada por script (`assets/palettes.json` + `assets/contrast_check.py`) e helpers matplotlib testados (`assets/mpl_helpers.py`).

## O que não faz

Medidas DAX, preparação de dados, layout de slides, desenho de modelo de dados.

## Estrutura

```
SKILL.md
references/
  chart-picker.md           forma × pergunta, cardinalidade, tipos não óbvios
  anti-patterns.md          16 defeitos nomeados com severidade e correção
  color-and-encoding.md     precisão de canais, paletas, CVD, contraste, anotação
  building-charts.md        requisitos de código, formatação pt-BR, passos em ferramentas
  dashboards.md             perguntas → visuais, layout, interação
assets/
  palettes.json             papéis de cor verificados (contraste ≥ 3:1 para marcas)
  contrast_check.py         verificador WCAG (sem dependências)
  mpl_helpers.py            formatadores pt-BR, barra ordenada com destaque, estilo base
examples/  tests/  docs/review-v2.md
```

## Instalação

```bash
git clone https://github.com/bnthrxrp/dataviz.git ~/.claude/skills/data-viz
```

A pasta de destino **precisa** se chamar `data-viz` (o nome da skill no `SKILL.md`), não `dataviz` (o nome do repositório): o agente identifica a skill pelo nome e `tests/validate_skill.py` falha se pasta e nome divergirem.

`assets/mpl_helpers.py` requer matplotlib ≥ 3.6 apenas se o usuário for executar o código.

## Coexistência com outras skills de visualização

Se o ambiente tiver outras skills genéricas de visualização instaladas, mantenha esta como a skill de **decisão e crítica**; ajuste as descrições para não competirem pelos mesmos gatilhos e rode `tests/trigger_evals.json` depois de instalar.

## Manutenção

Igual às demais skills do repositório: caso de teste antes da mudança, `python3 tests/validate_skill.py`, evals, CHANGELOG. Ao trocar a paleta pela identidade corporativa, rode `python3 assets/contrast_check.py --palette assets/palettes.json` — o comando falha se algum papel não atingir o contraste mínimo.
