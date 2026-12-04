# Changelog — data-viz

Formato: [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/) · Versionamento: [SemVer](https://semver.org/lang/pt-BR/).

## [2.0.0] — 2026-12-04

### Quebras de compatibilidade
- **4 modos de resposta** (R recomendar, B construir, C criticar, D dashboard) com formato de saída próprio cada.
- **Regras invioláveis V1–V7** (base zero, sem dados inventados, sem 3D/eixo duplo, cor nunca sozinha, períodos completos, contraste, localidade) acima de qualquer pedido do usuário.
- **Paleta substituída**: a laranja de destaque anterior (`#E67E22`, contraste 2,85:1) e o cinza de contexto (`#D3D3D3`, 1,50:1) falhavam o WCAG para marcas (3:1). Nova paleta em `assets/palettes.json`, todos os papéis verificados.

### Adicionado
- Tabela única de limites de cardinalidade (antes havia 3 valores diferentes para pizza e linhas em arquivos distintos).
- Crítica em 4 passes com severidade (Integridade / Legibilidade / Acabamento).
- Formatação pt-BR sem `locale.setlocale` (não portável) e helpers testados (`assets/mpl_helpers.py`).
- `assets/contrast_check.py`: verificador WCAG que falha o build se a paleta violar o mínimo.
- Referências novas: `building-charts.md`, `dashboards.md`.
- Anti-padrões 15 (formatação numérica) e 16 (rótulos rotacionados); variante "extremos de período único".
- `examples/` (4), `tests/` (lint, 8 evals de comportamento, 20 de gatilho).

### Alterado
- Tabela de Cleveland & McGill substituída por ranking de precisão de canais com a distinção correta entre "precisão" e "pré-atenção".
- Bullet chart creditado a Stephen Few; prevalência de daltonismo com nuance (≈8% homens / 0,5% mulheres, ascendência europeia).
- Notas de ferramentas (Power BI/Excel/Tableau) reduzidas ao que é estável entre versões.

### Corrigido durante o ciclo de testes
- Após a avaliação independente: V5 exige períodos completos **de mesmo tamanho** (MAT, YTD vs YTD) e proíbe descartar meses recentes para obter anos fechados; rótulos do template traduzidos.

### Removido
- Afirmações absolutas sem fonte; duplicação de regras entre SKILL.md e referências.

## [1.x] — legado
Ver `docs/review-v2.md`.
