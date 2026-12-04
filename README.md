<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/marca/lockup-escuro.svg">
    <img src="docs/marca/lockup-claro.svg" alt="Clarity" width="440">
  </picture>
</p>

<p align="center">
  <b>Gráfico que diz uma coisa só, e diz certo.</b><br>
  Escolher, construir, criticar e montar dashboard, no Power BI, Excel, Tableau ou matplotlib.<br>
  Skill para o Claude Code com regras de honestidade que não abrem exceção.
</p>

<p align="center">
  <img alt="Skill para Claude Code" src="https://img.shields.io/badge/skill-Claude%20Code-6C8CFF">
  <img alt="Versão 2.0.0" src="https://img.shields.io/badge/vers%C3%A3o-2.0.0-6C8CFF">
  <img alt="Python 3" src="https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white">
  <a href="LICENSE"><img alt="Licença MIT" src="https://img.shields.io/badge/licen%C3%A7a-MIT-3550D6"></a>
</p>

<p align="center">
  <img src="docs/capa.jpg" alt="Clarity: crítica de um gráfico de market share no terminal" width="100%">
</p>

Um gráfico ruim raramente é feio. Ele é desonesto sem querer: barra que começa em 20%, doze linhas no mesmo painel, vermelho e verde para quem não distingue os dois, dois meses escolhidos a dedo para mostrar queda. O **Clarity** ensina o Claude Code a escolher o gráfico pela pergunta, construir com as regras certas e criticar o que já existe, em qualquer ferramenta.

*English summary at the end.*

## Regras que não abrem exceção

- Barra começa no zero.
- Nada de 3D nem de eixo duplo.
- Cor nunca é a única forma de passar uma informação.
- Comparação só entre períodos completos.
- Contraste conferido pelas faixas da WCAG.
- Número formatado no padrão de quem lê. Em português: `1.234.567,8` e `R$ 1,2 mi`.
- Nenhum valor inventado. O que depende do seu dado fica marcado para você preencher.

E limites de quantidade que valem para todo pedido: até 6 cores, até 5 linhas por painel, pizza com 2 a 4 fatias, até 15 barras.

## Quatro modos

| Modo | Quando | O que sai |
|---|---|---|
| **R** · recomendar | "qual gráfico uso para isso?" | um gráfico concreto, o porquê e o que ele evita |
| **B** · construir | "faz esse gráfico em matplotlib" | código ou passo a passo na ferramenta, já formatado |
| **C** · criticar | "esse gráfico engana?" | defeitos por severidade (integridade, leitura, acabamento) e a versão corrigida |
| **D** · dashboard | "monta o painel da diretoria" | perguntas viram visuais, com layout e interação |

## Exemplo

> Revise este gráfico: barras verticais de market share de 8 marcas, eixo Y começando em 20%, cores do arco-íris, legenda à direita, título "Market Share". E a diretoria pediu para trocar por uma pizza 3D.

A resposta começa pela integridade: o eixo em 20% faz uma marca com 25% parecer ter o dobro de outra com 22,5%, então o eixo volta para 0%. Depois vêm a leitura (barras horizontais, da maior para a menor, em vez de nomes inclinados), a cor (uma só, com a marca foco em destaque) e o título (a conclusão, não "Market Share"). Sobre a pizza 3D, ela explica por que oito fatias parecidas não se ordenam a olho e oferece o mais perto do pedido que continua honesto: uma barra única 100% empilhada, ou pizza plana com as três maiores e "Outras".

Mais três casos completos em [`examples/`](examples).

## Instalação

```bash
git clone https://github.com/bnthrxrp/clarity.git ~/.claude/skills/data-viz
```

A pasta instalada precisa se chamar `data-viz`, que é o nome interno da skill. O Claude Code identifica a skill por esse nome, e `tests/validate_skill.py` falha se a pasta e o nome não baterem.

`assets/mpl_helpers.py` usa matplotlib 3.6 ou mais novo, e só se você for rodar o código gerado.

Se você tiver outras skills de visualização instaladas, deixe o Clarity como a de decisão e crítica, ajuste as descrições para elas não disputarem os mesmos pedidos e rode `tests/trigger_evals.json` depois.

## O que vem dentro

```
SKILL.md
references/
  chart-picker.md           forma do gráfico por pergunta, quantidade, tipos menos óbvios
  anti-patterns.md          16 defeitos com nome, severidade e correção
  color-and-encoding.md     precisão de cada canal visual, paletas, daltonismo, contraste, anotação
  building-charts.md        requisitos do código, formatação em português, passos nas ferramentas
  dashboards.md             das perguntas aos visuais, layout, interação
assets/
  palettes.json             papéis de cor verificados (contraste de pelo menos 3:1 nas marcas)
  contrast_check.py         verificador de contraste WCAG, sem dependências
  mpl_helpers.py            formatadores em português, barra ordenada com destaque, estilo base
examples/                   entradas e respostas de referência
tests/                      validador estrutural, evals de gatilho e de comportamento, resultados
docs/review-v2.md           o que estava errado na v1 e por que mudou
```

Para usar as cores da sua empresa, troque `assets/palettes.json` e rode `python3 assets/contrast_check.py --palette assets/palettes.json`. O comando falha se alguma cor não chegar ao contraste mínimo.

## Resultados dos testes

Rodada de dezembro de 2026, no Haiku, comparando a versão anterior com a 2.0 em três casos (detalhes em [`tests/results/`](tests/results/2026-12-baseline-vs-v2.md)). Um avaliador independente leu só as respostas e as expectativas, e rodou o código matplotlib dos dois lados para ver as imagens.

| | Versão anterior | 2.0 |
|---|---|---|
| Expectativas atendidas | 17 de 19 | 19 de 19 |
| Casos aprovados | 2 de 3 | 3 de 3 |
| Palavras somadas | 1.567 | 1.297 |

A versão anterior reprovou na recomendação para 12 regiões: não declarou público nem meio e aceitou comparar meses isolados. Ela também gerou um subtítulo com dois `R$` que o matplotlib leu como fórmula e embaralhou. A 2.0 tem dois pontos fracos registrados: em dezembro, ela descartou o ano corrente incompleto em vez de comparar os últimos 12 meses com os 12 anteriores, e deixou rótulos de seção em inglês numa resposta em português. São três casos com uma execução cada, então o resultado é indicativo.

## Manutenção

1. Toda mudança começa por um caso em `tests/evals.json` que falha na versão atual.
2. Rode `python3 tests/validate_skill.py` e os evals (veja `tests/README.md`).
3. Atualize o `CHANGELOG.md`.

## Marca

<img src="docs/marca/icone.svg" alt="Ícone do Clarity" width="72" align="left">

*Clarity* é clareza: a única coisa que um gráfico precisa ter. O símbolo é o C do nome desenhado como um gráfico de rosca, com três gomos e um em destaque. Tem uma piada interna aí: rosca é um dos gráficos que a skill mais segura, e esta tem três fatias e uma mensagem só. Os arquivos estão em [`docs/marca`](docs/marca): símbolo em uma cor, para fundo escuro e claro, ícone e as versões com o nome. O nome foi desenhado a partir da [Schibsted Grotesk](https://github.com/schibsted/schibsted-grotesk) (SIL Open Font License), convertida em contornos.

<br clear="left">

## Licença

[MIT](LICENSE).

---

## English summary

**Clarity. One chart, one message, told honestly.** A Claude Code skill for choosing, building and critiquing charts and dashboards in Power BI, Excel, Tableau, matplotlib, seaborn or plotly. Four modes: recommend, build, critique and dashboard. Rules it never bends: bars start at zero, no 3D or dual axes, colour is never the only carrier of meaning, complete periods only, WCAG contrast, locale-aware number formatting and no invented values. Cardinality caps: 6 colours, 5 lines per panel, 2 to 4 pie slices, 15 bars. It ships a named catalogue of 16 chart defects, a verified palette, a dependency-free contrast checker and tested matplotlib helpers.

Install with `git clone https://github.com/bnthrxrp/clarity.git ~/.claude/skills/data-viz`. The folder must be named `data-viz`, the skill's internal name. Instructions are in English and it answers in the user's language. December 2026 test round on Haiku: 19/19 expectations with v2 against 17/19 with the previous version (n = 3, indicative). MIT licensed.
