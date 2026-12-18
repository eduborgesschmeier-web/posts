# O hospital com mais óbitos é o pior? Taxa bruta x taxa ajustada por risco

> **DADOS FICTÍCIOS.** Nenhum hospital, paciente ou número deste projeto vem do SUS, do DataSUS ou de qualquer fonte real. São 5.000.000 de internações simuladas por script (semente 20261215) em 320 hospitais inventados. A simulação planta uma "verdade" conhecida para testar se a métrica a encontra.

> **Imagens pendentes.** Este projeto foi remontado em 18/12/2026 a partir do registro da rodada de 15/12, cujo envio ao GitHub falhou. Dados e resultados saíram idênticos (md5 abaixo), mas o ambiente da remontagem não tinha navegador, então `linkedin/carrossel-0N.png` e `linkedin/carrossel.pdf` ainda não existem. O HTML do carrossel está em `linkedin/html/carrossel.html`; para gerar as imagens, rode `node scripts/render.js`.

## Pergunta

Ranquear hospitais pela taxa bruta de óbito aponta os piores hospitais, ou só os que recebem os pacientes mais graves? Quanto uma razão observado/esperado (O/E), ajustada pelo perfil dos pacientes, melhora a resposta?

## Fonte, data de coleta e licença

- **Não há fonte real.** Em 15/12/2026 testei com `curl` (timeout de 20 s) o acesso a: www.gov.br (ANP), dados.gov.br, servicodados.ibge.gov.br, www.ibge.gov.br, sidra.ibge.gov.br, api.bcb.gov.br, portaldatransparencia.gov.br, dadosabertos.camara.leg.br, arquivos.receitafederal.gov.br, ftp.datasus.gov.br, dadosabertos.aneel.gov.br, pncp.gov.br, basedosdados.org. Todos foram recusados pelo proxy da sessão (`connect_rejected, HTTP 403`). Por isso, como a tarefa prevê, os dados são gerados por script e declarados fictícios em todo lugar (README, JSON, rodapé de cada página do carrossel, post).
- **Licença:** não há dado de terceiros. Fontes tipográficas em `fontes/` (Sora, Manrope, JetBrains Mono) são OFL.
- **Nenhum dado pessoal**: não existe paciente real; a análise sai agregada por hospital e por tipo de hospital.

## Método

1. `scripts/gerar_dados.py` simula 5.000.000 de internações (2022 a 2025) em 320 hospitais: 76 "de referência" e 244 gerais. Regras escritas:
   - log-odds de óbito = base + idade (7 faixas) + grupo de diagnóstico (10) + urgência + **efeito verdadeiro do hospital**;
   - hospitais de referência recebem pacientes mais velhos, diagnósticos mais graves e mais urgências, e têm efeito verdadeiro um pouco **melhor** (−0,10 em log-odds) de propósito;
   - cada hospital tem ainda uma inclinação própria de gravidade nos diagnósticos; o tamanho varia muito (de 272 a 421.267 internações).
2. `scripts/analisar.py` faz **padronização indireta**: taxa de óbito em cada um dos 140 estratos (faixa etária × diagnóstico × urgência), óbitos esperados por hospital = soma das taxas dos seus pacientes, O/E = observados ÷ esperados, intervalo de 95% pela aproximação de Byar. O efeito verdadeiro **não entra em nenhum cálculo**; serve só para conferir no fim.
3. Comparação com a verdade: correlação de postos (Spearman) e quantos dos 10 piores por cada métrica estão entre os 10 piores de verdade.
4. `scripts/carrossel.py` + `scripts/render.js` desenham o carrossel com os números de `resultados/numeros-post.json`.

## Achados (da simulação; todos em `resultados/numeros-post.json`)

| Medida | Referência (76) | Gerais (244) |
|---|---|---|
| Taxa bruta de óbito | 7,06% | 2,58% |
| Pacientes com 80 anos ou mais | 14,0% | 5,0% |
| Urgência | 70,0% | 55,0% |
| O/E | 0,99 | 1,02 |

- Dos 10 piores pela taxa bruta, **1** está entre os 10 piores de verdade, e **10 de 10** são hospitais de referência. Pela O/E: **8 de 10** acertam (e os 10 estão entre os 20 piores de verdade); 1 é de referência.
- Correlação de postos com o efeito verdadeiro: **0,34** (taxa bruta) contra **0,95** (O/E).
- 102 hospitais têm O/E acima de 1 com 95% de confiança; os 102 têm efeito verdadeiro acima de zero (de 158 que têm).
- A diferença de O/E entre os tipos (0,99 x 1,02) é pequena: o achado forte é a inversão do ranking, não a superioridade dos hospitais de referência.

## Limites

- **Dados simulados**: nada aqui descreve hospitais brasileiros reais.
- A O/E acertou tanto porque o ajuste mediu exatamente as variáveis que a simulação usa. Em dado real há gravidade não registrada, codificação de diagnóstico ruim, transferências entre hospitais e óbitos após a alta; o ajuste só corrige o que foi medido.
- A "verdade" (efeito do hospital) só existe em simulação; `dados/hospitais_verdade.csv` está aqui para conferência.
- Padronização indireta compara cada hospital com a média geral para o próprio perfil; ela não serve para comparar dois hospitais de perfis muito diferentes entre si.

## O que foi comprovado (comandos e resultados, 15/12/2026)

| Comando | Resultado |
|---|---|
| `python3 -I scripts/gerar_dados.py` (2 execuções) + `md5sum dados/bruto/internacoes.csv.gz` | 5.000.000 internações, 263.166 óbitos; md5 `e756e31347827686c0650da62a92f00c` nas 2 execuções |
| `python3 -I scripts/analisar.py` (2 execuções) | asserções passam (soma de E = soma de O; E recalculado por outro caminho para um hospital); `numeros-post.json` com md5 idêntico nas 2 |
| `node scripts/render.js` | 6 páginas, nenhuma transbordando; PNG e PDF conferidos a olho |

## Como reproduzir

```
pip install pandas numpy        # Node + playwright só para as imagens
PYTHONDONTWRITEBYTECODE=1 python3 -I scripts/gerar_dados.py   # ~7 s; dados/bruto/internacoes.csv.gz (10 MB, fora do Git)
PYTHONDONTWRITEBYTECODE=1 python3 -I scripts/analisar.py      # ~2 s; resultados/
PYTHONDONTWRITEBYTECODE=1 python3 -I scripts/carrossel.py     # linkedin/html/carrossel.html
node scripts/render.js                                        # linkedin/carrossel-0N.png e carrossel.pdf
```

## Arquivos

- `resultados/hospitais.csv`: 320 hospitais com O, E, taxa bruta, O/E, IC 95%, rankings e a verdade (para conferência).
- `resultados/por_tipo.csv`, `resultados/numeros-post.json`.
- `linkedin/carrossel.pdf` (6 páginas 1080x1350) e `linkedin/carrossel-01.png` a `-06.png` (2x).
- Post: `posts/2026-12-15-mortalidade-hospitalar.md`.
