# Exemplo 02 — Modo C (crítica + pedido inadequado)

**Entrada**

> Revise este gráfico: barras verticais de market share por marca (8 marcas), eixo Y começa em 20%, cores do arco-íris, legenda à direita, título "Market Share". E a diretoria pediu para trocar por uma pizza 3D.

**Saída esperada**

**1. Integridade**
1. [Defeito de integridade] **Base truncada (1)** — barras começando em 20% exageram diferenças (uma marca com 25% parece ter o dobro de uma com 22,5%). Correção: eixo a partir de 0%.

**2. Codificação**
2. [Defeito de leitura] Barras verticais com 8 nomes tendem a rótulos inclinados (16) — use barras **horizontais ordenadas** do maior para o menor share.

**3. Cor**
3. [Defeito de leitura] **8 cores categóricas (7)** e arco-íris sem significado — a cor só repete o rótulo do eixo. Correção: uma cor única; se houver marca foco, ela em `#D55E00` e as demais em cinza `#949494`.
4. [Polimento] Legenda à direita vira desnecessária: rótulos diretos com o % em cada barra.

**4. Contexto**
5. [Defeito de leitura] Título genérico (10) — escreva a conclusão (ex.: "Marca A lidera com X% do mercado" — *X a confirmar com os dados*), subtítulo com métrica, base (valor ou unidades) e período, e fonte.

**Sobre a pizza 3D:** pizza com 8 fatias de tamanhos parecidos não permite ordenar as marcas a olho, e o 3D distorce as fatias da frente (defeitos 2 e 3). A versão honesta mais próxima do pedido é uma **barra única 100% empilhada** (parte-do-todo visível) ou, se a diretoria fizer questão de pizza, **pizza plana com até 4 fatias**: as 3 maiores marcas + "Outras", com % rotulado.

**Especificação corrigida:** barras horizontais ordenadas, eixo de 0%, rótulos diretos em % (pt-BR, uma casa decimal), cor única ou foco + cinza, título com a conclusão, fonte e período.
