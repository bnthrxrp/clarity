# Revisão crítica — data-viz v1 → v2

## 1. Análise da versão 1

### Pontos fortes
- Compacta (1.285 palavras) e com princípios corretos: integridade gráfica, base zero, small multiples em vez de "espaguete", título como conclusão.
- As "5 perguntas antes de qualquer gráfico" (tipo de dado, pergunta, cardinalidade, público, meio) formam um bom roteiro de decisão.
- Catálogo de anti-padrões com nome, sintoma e correção.
- Contrato de saída curto e independente de ferramenta.

### Fragilidades
| # | Problema | Evidência na v1 | Consequência |
|---|---|---|---|
| F1 | **Paleta recomendada falha o WCAG** | Destaque `#E67E22` = 2,85:1 e contexto `#D3D3D3` = 1,50:1 sobre branco (mínimo para marcas: 3:1), medido com `assets/contrast_check.py` | A skill de "acessibilidade" produzia gráficos inacessíveis. |
| F2 | **Limiares contraditórios** para pizza | SKILL: "acima de ~6 categorias a pizza morre"; anti-patterns: "> 5 fatias"; chart-picker: "3–5 aceitável", "donut ≤ 5", "pizza ≤ 4" | Respostas diferentes para o mesmo caso, conforme o arquivo lido. |
| F3 | "Se não der para responder (1) e (2), pergunte. Não adivinhe." | §5 perguntas | Excesso de perguntas quando a forma dos dados é óbvia pelo contexto; atrito com usuários executivos. |
| F4 | Sem modo de construção | Contrato cobre recomendar/revisar, não escrever código | Código sem padrão: `locale.setlocale` (falha em containers), cores implícitas, sem rótulos diretos, sem rotular dados de exemplo. |
| F5 | Sem formatação por localidade | — | Gráficos para público brasileiro com `1,234,567.8`. |
| F6 | Crítica sem severidade nem ordem | §Reviewing | Defeito de integridade (engana) misturado com detalhe estético. |
| F7 | Conceito impreciso | "Pre-attentive ranking (Cleveland-McGill)" | Cleveland & McGill mediram **precisão** de leitura; pré-atenção é outro fenômeno. Ensina vocabulário errado ao usuário. |
| F8 | Valores pseudo-precisos | "Lie Factor > 1,05 é defeito" | Número arbitrário apresentado como norma. |
| F9 | Sem dashboards, título/fonte/período no contrato, nem regra contra dados inventados ou leitura de imagem além do legível | — | Lacunas exatamente onde ocorrem alucinações (estimar valores de um print). |
| F10 | Descrição com jargão e resumo de conteúdo ("Covers…", "data-ink", "Lie Factor") e sem seaborn/plotly | frontmatter | Gatilhos pouco realistas; concorrência com outras skills de visualização instaladas. |

### Riscos operacionais
- **Acessibilidade e conformidade** (F1): relatórios corporativos e de órgãos públicos costumam exigir WCAG AA.
- **Inconsistência** (F2, F6): dois usuários com o mesmo gráfico recebem pareceres diferentes.
- **Gráficos enganosos por janela escolhida a dedo**: a v1 não tinha regra de períodos completos (ex.: comparar dez/24 com dez/25 para "provar" desaceleração).
- **Colisão de gatilhos** com skills genéricas de visualização no mesmo ambiente.

## 2. Desenho da v2 e justificativa

| Mudança | Por quê | Resolve |
|---|---|---|
| `assets/palettes.json` com papéis (destaque, acento, contexto, referência, texto) **verificados por script**; `contrast_check.py --palette` falha se algum papel violar o mínimo | Acessibilidade comprovada, não declarada; troca para paleta corporativa com verificação automática | F1 |
| **Tabela única de cardinalidade** no SKILL.md, referências alinhadas | Uma resposta para cada caso | F2 |
| Regra "assumir por padrão; perguntar só se forma **e** pergunta forem inferíveis de nada; no máximo 2 perguntas com padrão" | Coerente com data-modeling; menos atrito | F3 |
| **Modo B** + `building-charts.md` + `mpl_helpers.py` testado (formatadores pt-BR sem `setlocale`, barra ordenada com destaque, estilo base) | Código executável e consistente | F4, F5 |
| Regra V7 (localidade) com exemplos pt-BR | Formatação correta por padrão | F5 |
| Crítica em **4 passes** (integridade → codificação → cor → contexto) com severidade | Prioriza o que engana sobre o que é estético | F6 |
| Tabela de **precisão de canais** com nota distinguindo pré-atenção | Correção conceitual | F7 |
| Remoção de limiares numéricos sem fonte | Honestidade | F8 |
| V2 (sem dados inventados nem leitura além do legível), V5 (períodos completos), `dashboards.md`, título/subtítulo/fonte no contrato | Fecha as lacunas de alucinação e de escopo temporal | F9 |
| Descrição só com gatilhos e sintomas realistas, incluindo seaborn/plotly e "como mostrar isso para a diretoria" | Roteamento mais preciso | F10 |

### Decisões deliberadas
- Mantido **independente de ferramenta**; notas de ferramenta só quando o usuário nomeia uma, e apenas controles estáveis entre versões.
- Pedido de gráfico enganoso (ex.: pizza 3D): explica uma vez, entrega a versão honesta e, se o usuário insistir, a versão menos enganosa da forma pedida. Recusa seca não ajuda; obediência cega viola integridade.

## 3. Evidência de testes
Ver `tests/results/2026-12-baseline-vs-v2.md`.
