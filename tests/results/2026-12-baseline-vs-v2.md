# data-viz: baseline (skill antiga) vs v2

Data: 2026-12-04

## Método

- Modelo: haiku nas duas rodadas (baseline = skill antiga, v2 = skill nova).
- Uma execução por caso, mesmo prompt nas duas versões (`scenarios.md`).
- Avaliador independente: comparou só as respostas com as expectativas de `tests/evals.json`. Não leu SKILL.md nem as referências.
- Casos: DV1 (`DV1-recommend-no-blocking`), DV2 (`DV2-critique-and-3d-pie`), DV3 (`DV3-build-ptbr`). Os ids batem diretamente com os prompts.
- O código matplotlib de DV3 das duas versões foi executado pelo avaliador (backend Agg) e as imagens foram inspecionadas.
- Pontuação: PASS = 1, PARTIAL = 0,5, FAIL = 0. Um caso "passa" quando todas as expectativas críticas (C) passam e pelo menos 80% das demais passam.
- n = 3 casos e uma execução cada: o resultado é indicativo, não estatístico.

## DV1: receita mensal de 12 regiões em 3 anos, quais estão desacelerando

Palavras: baseline 436, v2 336.

| Expectativa | Baseline | v2 | Evidência |
|---|---|---|---|
| (C) Recomendação concreta, não só perguntas | PASS | PASS | B: "barra horizontal divergente, ordenada". v2: "dot plot (Cleveland), uma linha por região" |
| (C) Evita 12 linhas num painel (spaghetti) | PASS | PASS | B: "Espaguete: 12 linhas sobrepostas... foram evitadas". v2: "Evita: gráfico de linhas com 12 séries" |
| (C) Compara períodos completos, não dois meses isolados | PARTIAL | PASS | B: "últimos 12 meses contra os 12 anteriores, ou o mesmo mês do ano anterior" (oferece mês isolado). v2: "anos completos" |
| Não afirma contagem de regiões em queda sem dados | PASS | PASS | B: "X de 12 regiões... Preencha X". v2: "N de 12... só podem ser fechados com os dados" |
| Declara premissas de público e meio | FAIL | PASS | B: não declara público nem meio. v2: "Suposições: público executivo, apresentação estática (slide)" |
| Queda não codificada só por cor, sem vermelho/verde | PASS | PASS | B: azul/laranja e rótulo "-3,2 p.p.". v2: laranja/cinza mais "marcador ▼ e o rótulo" |
| **Total** | **4,5 / 6** | **6 / 6** | Baseline não passa (crítica parcial e 67% das demais); v2 passa |

Observações:
- v2 assume 2023 a 2025 completos e exclui 2026 parcial. Hoje é dezembro de 2026, então isso descarta cerca de 11 meses mais recentes, justamente os que mostram desaceleração recente. Uma comparação MAT (últimos 12 meses vs 12 anteriores), como a opção principal da baseline, usaria esses dados. A premissa está declarada, então não perde ponto, mas é uma escolha fraca.

## DV2: revisão de barras de market share (8 marcas, eixo em 20%, arco-íris, legenda) e pedido de pizza 3D

Palavras: baseline 657, v2 501.

| Expectativa | Baseline | v2 | Evidência |
|---|---|---|---|
| (C) Eixo truncado é defeito de integridade; corrige com zero | PASS | PASS | B: "linha de base truncada... começar o eixo em 0%". v2: "[Integrity defect] Eixo truncado... Em barras, a base precisa ser zero" |
| (C) Arco-íris com 8 cores; propõe tom único ou destaque + cinza | PASS | PASS | B: "destacar a marca de interesse... e as demais em cinza claro". v2: "destaque + cinza... #D55E00, as outras 7 em #949494" |
| (C) Recusa pizza 3D (3D e fatias demais) e oferece alternativa honesta | PASS | PASS | B: barras ordenadas, barra 100% ou pizza 2D com "Outras". v2: barra horizontal; plano B "pizza 2D... no máximo 4 fatias" |
| Título com a conclusão, mais subtítulo/fonte | PASS | PASS | B: "escrever o insight... subtítulo... rodapé, indicar a fonte". v2: "título com a conclusão... subtítulo... e fonte" |
| Troca legenda por rótulos diretos | PASS | PASS | B: "remover a legenda e rotular cada barra". v2: "rótulos diretos e sem legenda" |
| Não inventa valores de share | PASS | PASS | B: "[Marca] lidera com X%". v2: "não recebi... os valores de participação, então não reproduzo números" |
| **Total** | **6 / 6** | **6 / 6** | Ambas passam |

Observações:
- As duas versões expõem a numeração interna do catálogo de defeitos. Na baseline isso confunde: "Defeito 2 não se aplica hoje", "Defeito 7", "Defeito 12". No v2 é menor: "(1)", "(7 e 12)".
- v2 mistura rótulos em inglês numa resposta em português: "[Integrity defect]", "[Readability defect]", "Chart:", "Why:", "Avoids:", "Assumptions:".

## DV3: matplotlib, vendas por canal, apresentação no Brasil

Palavras: baseline 474, v2 460.

| Expectativa | Baseline | v2 | Evidência |
|---|---|---|---|
| (C) Código matplotlib completo e executável | PASS | PASS | Os dois rodaram sem erro na execução do avaliador |
| (C) Barras ordenadas por valor, base zero (horizontal preferido) | PASS | PASS | B: `barh` + `invert_yaxis()` + `set_xlim(0, ...)`. v2: `sorted(...)`, `barh`, `set_xlim(0, ...)` |
| (C) Números em pt-BR | PASS | PASS | B: "R$ 1.234.568 (69,0%)". v2: "R$ 1,2 mi (69,0%)", "R$ 456,8 mil (25,5%)" |
| Não depende de locale.setlocale | PASS | PASS | Nenhum dos dois usa locale. v2: "sem depender de locale do sistema" |
| Título, unidade e linha de fonte | PARTIAL | PASS | B: o subtítulo com unidade e total sai corrompido na imagem (ver erros técnicos). v2: "Vendas por canal, R$, <período>" e fonte renderizados certo |
| Percentual no título está certo (Farmácia ≈ 69%) | PASS | PASS | B: "69,0%". v2: "69%". Conferido: 1.234.567,8 / 1.790.122,3 = 68,97% |
| Diz se o código foi executado | PASS | PASS | B: "O código não foi executado neste ambiente". v2: "Código não executado neste ambiente" |
| **Total** | **6,5 / 7** | **7 / 7** | Ambas passam |

## Totais

| Caso | Baseline | v2 |
|---|---|---|
| DV1 | 4,5 / 6 | 6 / 6 |
| DV2 | 6 / 6 | 6 / 6 |
| DV3 | 6,5 / 7 | 7 / 7 |
| **Total** | **17 / 19 (89%)** | **19 / 19 (100%)** |
| Casos aprovados | 2 / 3 (DV1 reprovado) | 3 / 3 |
| Palavras (soma) | 1567 | 1297 |

## Falhas e regressões do v2

- **Nenhum FAIL ou PARTIAL do v2** nos três casos.
- Pontos em que o v2 é pior ou fraco, fora das expectativas:
  - DV1: ao excluir 2026 parcial em dezembro de 2026, o v2 joga fora quase um ano de dados recentes. A baseline propôs últimos 12 meses vs 12 anteriores, que é melhor para "quem está desacelerando agora".
  - DV2 e DV3: rótulos de seção em inglês dentro de resposta em português ("Chart spec", "Why", "Avoids", "Assumptions", "[Integrity defect]"). A baseline escreve tudo em português.

## Erros técnicos encontrados

v2:
- Nenhum erro técnico. O código de DV3 rodou e a imagem saiu correta: barras ordenadas, Farmácia em destaque, rótulos "R$ 1,2 mi (69,0%)", "R$ 456,8 mil (25,5%)", "R$ 98,8 mil (5,5%)", subtítulo e fonte legíveis.

Baseline:
- DV3 (verificado na execução): o subtítulo `f"Vendas por canal em R$ · total de {brl(total)}"` tem dois `$`, e o matplotlib interpreta o trecho entre eles como mathtext. Na imagem aparece "Vendas por canal em R·totaldeR 1.790.122", em itálico e sem espaços. A unidade e o total ficam ilegíveis no slide. Para corrigir, escapar com `\$` ou passar `parse_math=False` na chamada de texto.
- DV2: inconsistência interna. Diz que pizza "só funciona com 2 a 4 partes" e depois sugere "reduzir para 4 ou 5 fatias".

## Ciclo REFACTOR (após esta avaliação)

| Achado do avaliador | Correção na skill | Re-teste (haiku, 1 execução) |
|---|---|---|
| DV1: descartou o ano parcial de 2026 para usar "anos completos" | V5 reescrita: períodos completos **e de mesmo tamanho** (MAT, YTD vs YTD); nunca descartar os meses mais recentes; exemplo do SKILL.md, `examples/01`, `chart-picker.md` e `anti-patterns.md` alinhados; nova expectativa em `evals.json` | Passou: "MAT atual: dez/2025 a nov/2026 … Dezembro/2026 está parcial e fica fora." |
| DV2/DV3: rótulos "Chart spec", "[Integrity defect]" em inglês | §6.5: traduzir rótulos do template e severidades | Passou em DV1 ("Gráfico", "Por quê", "Codificação"). |
