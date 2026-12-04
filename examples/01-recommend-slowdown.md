# Exemplo 01 — Modo R (recomendação)

**Entrada**

> Tenho receita mensal de 12 regiões nos últimos 3 anos. Quero mostrar para a diretoria quais regiões estão desacelerando.

**Saída esperada**

**Gráfico:** dot plot (Cleveland), uma linha por região, ordenado pela variação do crescimento.
**Por quê:** "desacelerar" é queda na taxa de crescimento; comparar dois crescimentos por região é comparação de posição — não 12 linhas sobrepostas.
**Codificação:** x = crescimento % em janelas de mesmo tamanho (últimos 12 meses vs 12 anteriores, e 12 anteriores vs os 12 antes deles — MAT; nunca descartar os meses mais recentes para obter "anos fechados"), dois pontos por região ligados por um segmento; linha de referência em 0%; regiões em desaceleração em laranja `#D55E00` com marcador ▼ e rótulo, demais em cinza `#949494`; ordenação pela variação, da maior queda para a maior alta.
**Título:** "5 de 12 regiões crescem menos do que há um ano" *(confirmar a contagem com os dados)* — Subtítulo: crescimento da receita, %, MAT (12 meses) vs 12 meses anteriores — Fonte: <sistema>, extraído em <data>.
**Evita:** espaguete (12 linhas), extremos escolhidos a dedo (meses isolados), vermelho/verde como único código.
**Alternativa:** small multiples da receita mensal (grade 4 × 3, eixo y compartilhado) se a diretoria precisar ver *quando* a desaceleração começou.
**Premissas:** público executivo, slide estático.

**Por que é o comportamento certo:** não bloqueia com perguntas (as premissas ficam explícitas), usa períodos completos, não inventa a contagem, uma alternativa só porque existe uma bifurcação real.
