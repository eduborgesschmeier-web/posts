O hospital com mais óbitos é o pior hospital? Montei um teste em que eu sei a resposta, e a taxa bruta errou feio.

Simulei 5.000.000 de internações em 320 hospitais e plantei, no gerador, o quanto cada hospital piora ou melhora o risco de óbito. Os dados são fictícios: nenhum hospital ou número aqui é real.

Os hospitais de referência recebem os casos graves: 14,0% dos pacientes com 80 anos ou mais (contra 5,0% nos gerais) e 70,0% de urgências (contra 55,0%). A taxa bruta de óbito deles fica em 7,06%, contra 2,58%. Ajustando pelo perfil dos pacientes, a razão óbitos observados ÷ esperados fica em 0,99 contra 1,02.

Resultado no ranking: dos 10 piores pela taxa bruta, só 1 estava entre os 10 piores de verdade, e os 10 eram hospitais de referência. Pela razão ajustada, 8 de 10 acertaram. A correlação com a verdade foi de 0,34 (bruta) para 0,95 (ajustada).

Método: padronização indireta em 140 perfis (idade × diagnóstico × urgência), com intervalo de 95% para não punir hospital pequeno por acaso.

Limite: o ajuste acertou porque mediu exatamente o que a simulação usa. Em dado real há gravidade que não vai para o registro, e o ajuste só corrige o que foi medido. Antes de ranquear, pergunte: comparando o quê com o quê?

Código, dados e método reproduzíveis no projeto (semente fixa).

#AnaliseDeDados #Estatistica #SaudeDigital #DataScience

<!-- Fontes: todos os números saem de projetos/2026-12-15-mortalidade-hospitalar-ficticia/resultados/numeros-post.json, gerado por scripts/analisar.py a partir de dados/bruto/internacoes.csv.gz (recriável com scripts/gerar_dados.py, semente 20261215). DADOS FICTÍCIOS: os hosts oficiais (.gov.br, IBGE, BCB, DataSUS, Portal da Transparência, dados.gov.br) deram 403 no proxy em 15/12/2026; ver README do projeto.
 - 5.000.000 = internacoes; 320 = hospitais (76 hospitais_referencia, 244 hospitais_gerais)
 - 14,0% e 5,0% = ref_pct_80_mais (0,14008) e geral_pct_80_mais (0,04981)
 - 70,0% e 55,0% = ref_pct_urgencia (0,70015) e geral_pct_urgencia (0,55012)
 - 7,06% e 2,58% = ref_taxa_bruta (0,070596) e geral_taxa_bruta (0,025754)
 - 0,99 e 1,02 = ref_oe (0,99415) e geral_oe (1,02476)
 - "só 1" = top10_bruta_acertos_top10_verdade; "os 10 eram de referência" = top10_bruta_referencia (10)
 - "8 de 10" = top10_oe_acertos_top10_verdade
 - 0,34 e 0,95 = spearman_bruta_verdade (0,33835) e spearman_oe_verdade (0,94942)
 - 140 perfis = estratos
 - Imagens: projetos/2026-12-15-mortalidade-hospitalar-ficticia/linkedin/carrossel.pdf (6 páginas, 1080x1350; rodapé "Dados fictícios" em todas) ou os PNG carrossel-01 a -06 em ordem.
 - Antes de pôr link para o projeto no post, confira que o repositório está público e o link abre. -->
