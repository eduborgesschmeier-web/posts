# Calendário: 13 posts em 13 dias (01/12 a 13/12/2026)

Regras: todo número vem do repo ou dos relatórios dos agentes (fonte ao lado). Nada é publicado sem o "pode postar" do Edu,
exceto o post 1, que ele autorizou. O Composio publica só texto (não recebe arquivo): posts com mídia o Edu sobe à mão.
Estados: `publicado`, `pronto`, `depende` (falta algo antes de postar).

## Regras da rotina diária (08:23, horário de Brasília)
A rotina "Post diário no LinkedIn do Eduardo (calendário)" publica no máximo UM post por dia:
- candidato = linha da tabela com formato exatamente `texto`, estado `pronto` e data menor ou igual a hoje; vale a de data mais antiga;
- posts com mídia, com estado `depende`, `apagado` ou `publicado` nunca entram;
- depois de publicar, a rotina troca o estado para `publicado` com a data e o id, e faz commit e push;
- se não houver candidato, ela não publica nada e avisa. Ela não inventa post.
- Texto para o LinkedIn: o código do bloco, com os símbolos reservados trocados (regras no prompt da rotina).

| # | Data | Tema | Formato | Estado |
|---|---|---|---|---|
| 1 | 01/12 | Genesis Unknown: apresentação | texto | apagado a pedido do Edu em 01/12; não republicar sem ordem dele |
| 2 | 02/12 | Pré-registro: por que escrever a regra antes | texto | publicado 03/12 (urn:li:share:7534284050446925826) |
| 3 | 03/12 | A "irmã sancionada" e o que é O/E | texto + imagem | publicado 08/12 só em texto, sem imagem (urn:li:share:7536063314829950977) |
| 4 | 04/12 | O ganho que não se repetiu | texto | publicado 04/12 (urn:li:share:7534594086851223553) |
| 5 | 05/12 | Vídeo do Genesis Unknown | vídeo (à mão) | pronto (`video/genesis-unknown/genesis-unknown-v2.mp4`) |
| 6 | 06/12 | Gerador burro, avaliador exato | texto | publicado 07/12 (urn:li:share:7535680959409524736) |
| 7 | 07/12 | Licitações: o volume (52,5 mi de propostas) | carrossel (à mão) | depende: OK do Thiago (dados do Fichário, pedido dele) |
| 8 | 08/12 | Licitações: 3 lições do dado | carrossel (à mão) | depende: OK do Thiago |
| 9 | 09/12 | Power BI: taxa aparente x intervalo (dados fictícios) | carrossel (à mão) | pronto (`projetos/2026-11-06-atrasos-voos-ficticios/linkedin/carrossel.pdf`) |
| 10 | 10/12 | Power BI: 25 medidas DAX conferidas | texto | depende: montar e testar no Power BI Desktop antes |
| 11 | 11/12 | WhatsApp MCP com freios | texto | **publicado** em 01/12 (urn:li:share:7533608405765324800) |
| 12 | 12/12 | Token Optimizer: 96,5% de contexto repetido | texto | depende: confirmar números e OK do Thiago (dados da factory dele) |
| 13 | 03/01 | Balanço de dezembro + pergunta à comunidade | texto | pronto (OK do Edu em 02/01; agendado para 03/01) |
| 14 | 09/12 | SQL: a linha duplicada depois do JOIN | texto | publicado 11/12 (urn:li:share:7537136402988277760) |
| 15 | 25/12 | A média esconde quase tudo | texto | publicado 25/12 (urn:li:share:7542227007154327553) |
| 16 | 26/12 | IA como estagiário rápido | texto | publicado 26/12 (urn:li:share:7542779008032251904) |
| 17 | 14/12 | Mensagem de commit é documentação | texto | publicado 14/12 (urn:li:share:7538364850255650816) |
| 18 | 15/12 | Segredo no repositório é segredo publicado | texto | publicado 15/12 (urn:li:share:7538582699897151489) |
| 19 | 16/12 | Quando sair da planilha e ir para código | texto | publicado 16/12 (urn:li:share:7539045367703769088; ATENÇÃO: saiu "versionÃ¡vel" no lugar de "versionável", corrigir à mão) |
| 20 | 27/12 | Log útil conta o porquê | texto | publicado 27/12 (urn:li:share:7542995221765345281) |
| 21 | 28/12 | Backup que nunca foi restaurado | texto | publicado 28/12 (urn:li:share:7543290100722507777) |
| 22 | 19/12 | Prompt bom é especificação boa | texto | publicado 19/12 (urn:li:share:7540096676443783168) |
| 23 | 20/12 | Nome de teste descreve a falha | texto | publicado 20/12 (urn:li:share:7540607859689066496) |
| 24 | 21/12 | DAX: contexto de filtro | texto | publicado 21/12 (urn:li:share:7540773065526378497) |
| 25 | 29/12 | Idempotência em APIs | texto | publicado 29/12 (urn:li:share:7543774758237253632) |
| 26 | 30/12 | Projeto reproduzível vale mais que certificado | texto | publicado 30/12 (urn:li:share:7544039584452702208) |
| 27 | 02/01 | Cache: fácil de começar, difícil de acertar | texto | publicado 02/01 (urn:li:share:7545164276009869312) |
| 28 | 05/01 | 81% de chance não é certeza | texto | pronto (OK do Edu em 02/01; agendado para 05/01) |
| 29 | 07/01 | O dado que falta mudou o ranking (dados fictícios) | texto | pronto (OK do Edu em 02/01; agendado para 07/01) |
| 30 | 12/01 | O modelo maior e mais barato | texto | pronto (OK do Edu em 02/01; agendado para 12/01) |
| 31 | 14/01 | Conta certa, painel quebrado (dados fictícios) | texto | pronto (OK do Edu em 02/01; agendado para 14/01) |

---

## Post 1 · 01/12 · PUBLICADO (texto, sem mídia)
Texto no arquivo `posts/2026-11-20-genesis-unknown.md`, sem o parágrafo do vídeo. Publicado pelo Composio em 01/12/2026, visibilidade pública, id `urn:li:share:7533607605555097600`. A conferência pela API deu 403 (sem permissão de leitura), então o Edu precisa ver no perfil.

## Post 2 · 02/12 · Pré-registro
```
Por que escrever a regra de decisão antes de olhar os dados?

Porque, depois de ver o resultado, é fácil achar um motivo para ele valer.

No Genesis Unknown, o que conta como "confirmado" (amostra mínima, intervalo de confiança, p-valor) é publicado no Git antes de abrir os dados do corte. Se o resultado contraria, o registro fica.

Na rodada R3, a regra fixada antes classificou uma aprovação como frágil, e isso mudou a estratégia do projeto. Sem a regra prévia, eu teria contado como vitória.

Pré-registro não é burocracia. É o que impede você de enganar a si mesmo.

#estatística #cienciadedados #dadosabertos
```
Fonte: `apps/genesis-unknown/lab/R3/RESULTADO.md` e `lab/R4/PRE-REGISTRO.md` (branch claude/gifted-noether-xz8aor, commit 83aba7eb).

## Post 3 · 03/12 · O/E e a irmã sancionada (anexar `quadro-resultado.png`)
```
O que é "O/E" e por que ele importa mais do que a contagem de casos.

O/E é sancionadas observadas dividido por sancionadas esperadas, dado o porte, o setor, a esfera, a UF, o capital e o volume de contratos da empresa. Se uma empresa contrata muito, ela tende a ter mais problemas só por estar mais exposta. O esperado desconta isso.

No corte de 2026 do Genesis Unknown: 470 fornecedores marcados (empresa-irmã, com o mesmo sócio, já sancionada), 67 sancionados, 20,3 esperados. O/E de 3,30, com intervalo de 95% de 2,63 a 4,04.

É associação, não prova de conduta. E a marca é rara: 470 de 159.309 fornecedores (0,3%).

#estatística #dadosabertos #licitações
```
Fonte: `lab/R4/RESULTADO.md`.

## Post 4 · 04/12 · O ganho que não se repetiu
```
Um resultado que aparece uma vez ainda não é um resultado.

Na rodada R3 do Genesis Unknown, o número de sócios cadastrados de cada empresa deu +1,38 ponto percentual de precisão. Parecia um bom atributo.

No corte novo (R4), com a regra fixada de novo: −0,25 ponto percentual, com intervalo que inclui zero. Não repetiu.

O registro agora diz: esse atributo sai da lista até novo teste. Não "talvez funcione". Sai.

O resultado que se repetiu fica. O que falhou também fica registrado.

#estatística #cienciadedados #dadosabertos
```
Fonte: `lab/R3/RESULTADO.md` e `lab/R4/RESULTADO.md` (soc_n: +1,38 p.p. IC [+0,09; +2,84]; −0,25 p.p. IC [−0,94; +0,50]).

## Post 5 · 05/12 · Vídeo (subir `genesis-unknown-v2.mp4` à mão)
```
Em 46 segundos: como o Genesis Unknown pensa.

Ele cruza dados abertos, gera hipóteses e tenta refutá-las. A regra é escrita antes de ver os dados. No fim, o registro diz o que sobreviveu e o que falhou.

Em breve vou trazer essa ferramenta.

Dados públicos, só agregados, nenhum nome de empresa.

#dadosabertos #estatística #licitações #pesquisa
```
Atenção: o vídeo não tem áudio. Conferir no perfil depois de subir.

## Post 6 · 06/12 · Gerador burro, avaliador exato
```
Num motor de descoberta, quem decide a qualidade não é quem gera as ideias. É quem as testa.

Gerar hipótese é barato. A máquina propõe centenas. O que importa é o avaliador: exato, barato e reproduzível. Quase todas as hipóteses morrem ali. Achado é o que sobra.

No Genesis Unknown nenhum modelo de linguagem fica no caminho que decide. Fisher, correção de múltiplos testes, Mantel-Haenszel, placebo e réplica fazem esse papel.

Se o avaliador é fraco, o gerador mais criativo do mundo só produz ruído bonito.

#cienciadedados #estatística #dadosabertos
```
Fonte: `apps/genesis-unknown/README.md` (stack: "Nenhum LLM no caminho que decide").

## Post 7 · 07/12 · Licitações: o volume (carrossel `post2-volume.pdf`)
```
Processamos o histórico de propostas do Compras.gov.br, de jan/2022 a out/2026.

- 52,5 milhões de propostas de empresas
- 192 mil CNPJs distintos
- 5,9 milhões de vitórias
- 31 MB no total (161 bytes por empresa)

O arquivo inteiro rodou em cerca de 25 minutos, com retomada se cair no meio.

Com isso dá para responder, por CNPJ: a empresa disputou, venceu, ficou a quanto do vencedor?

Arraste para ver os números, o gráfico por ano e como foi feito.

#dadosabertos #licitações #python #govtech
```
Fonte: `apps/fichario/licitacoes/README.md`. Antes: confirmar com o Thiago que pode divulgar.

## Post 8 · 08/12 · Licitações: 3 lições (carrossel `post3-licoes.pdf`)
```
Três coisas que o dado de licitação ensina rápido:

1. "Não aparece" não prova "não participou". O dump não traz pregão de outras plataformas, nem item deserto ou cancelado.

2. Tem erro de digitação gigante. Em março/2025, 0,9% dos itens passaram de R$ 1 bi e respondiam por 99,99% da soma (um item deu R$ 3 quadrilhões). Pusemos um teto de R$ 100 mi por item na soma.

3. O dado chega atrasado. Só entram itens homologados, então os meses recentes parecem "queda". Calculamos o "completo até" a partir do próprio arquivo.

Por isso a ficha avisa o que não sabe.

#dados #licitações #qualidadededados
```
Fonte: `apps/fichario/licitacoes/README.md`. Antes: confirmar com o Thiago.

## Post 9 · 09/12 · Taxa aparente x intervalo (carrossel `carrossel.pdf`; dados fictícios)
```
Se parte do horário real não é registrado, a taxa de atraso do seu painel engana.

Num projeto com dados fictícios (6,2 milhões de voos que eu simulei, com semente fixa), uma companhia deixou de registrar o horário em 23,8% dos voos entre abr e set/2024. A taxa "aparente" ficou em 16,1%, a menor das 5. O dado só permitia dizer: entre 12,2% e 36,0%. A verdade simulada era 27,1%.

Por isso o painel mostra o intervalo, e não só a taxa.

Dados fictícios, método real. As prévias do dashboard são desenhos, ainda não capturas do Power BI.

#powerbi #dataanalytics #dax #dadosfictícios
```
Fonte: `projetos/2026-11-06-atrasos-voos-ficticios/` (`guia/numeros-post.json`). Se já montou no Power BI, trocar a última frase por capturas reais.

## Post 10 · 10/12 · 25 medidas DAX conferidas
```
Como eu confiro uma medida DAX antes de confiar no painel.

Para cada uma das 25 medidas, calculei o valor esperado de duas formas independentes: pandas sobre as tabelas do modelo e SQL direto nos 6,2 milhões de linhas brutas. 37 de 37 conferências batem.

Exemplo: taxa de atraso da faixa Noite em 2025 = 32,44% nos dois caminhos.

Isso prova que a lógica está certa. Não prova que o DAX roda sem erro no Power BI: isso só o próprio Power BI mostra, e eu confiro no Desktop.

#powerbi #dax #dataanalytics
```
Depende: só postar depois de abrir o `.pbip` no Power BI Desktop e preencher a coluna "No Power BI" de `guia/02-medidas.md`. Se a frase final não for verdade, trocar.

## Post 11 · 11/12 · WhatsApp MCP com freios
```
Dar a um agente de IA acesso ao WhatsApp exige mais freios do que código.

No MCP de WhatsApp que montei: simula por padrão; envio real só com confirmação explícita; teto diário que recusa o pedido inteiro antes de enviar; um nome que bate com dois contatos não envia nada; se der timeout depois do envio, o status é "incerto" e ele não reenvia (duplicaria a mensagem); e nunca diz "entregue", só "o WhatsApp aceitou".

105 testes passam contra uma Evolution falsa. Ainda não testei com WhatsApp real, e a ligação não é oficial: pode levar ao banimento do número. Para empresa, o caminho é a API oficial da Meta.

#ia #mcp #automação #whatsapp
```
Fonte: `ferramentas/whatsapp-mcp/` (105 testes OK; README e COMPARACAO.md). Se já testou com WhatsApp real, atualizar a frase.

## Post 12 · 12/12 · Token Optimizer
```
96,5% do contexto que meus agentes enviam é repetido.

Medi 30 dias de uso (13/11, uma máquina): 407 tarefas, US$ 476, US$ 1,17 por tarefa, 89,9% concluídas. O contexto mínimo por turno é de 135 mil tokens, só o arquivo de instruções ocupa de 35 a 40 mil. O cache de 1 hora é 37% do custo.

Meta de cortar 80% do contexto repetido: inviável com o harness atual. A alternativa é dividir as instruções em núcleo + anexos, e medir a qualidade em A/B antes de adotar.

Medir primeiro, otimizar depois.

#ia #llm #custos #agentes
```
Fonte: o relatório de contexto da sessão (Genesis Token Optimizer, `apps/genesis-tokens`). Depende: conferir os números no repo e pedir OK do Thiago (dados da factory dele).

## Post 13 · 03/01 · Balanço
```
Passei dezembro escrevendo aqui sobre dados e tecnologia. Quatro ideias voltaram várias vezes.

1. Resultado que aparece uma vez ainda não é resultado. Ele precisa se repetir em dados novos.
2. Um intervalo é mais honesto do que um número sozinho.
3. O que falhou merece registro tanto quanto o que funcionou.
4. Verificar vale para tudo: o JOIN, o backup e a resposta da IA.

Se você pudesse cruzar duas bases públicas, quais seriam e que pergunta faria a elas?

#dados #estatística #tecnologia
```

## Posts gerais de tecnologia (decisão do Edu em 08/12: assuntos gerais, não só os projetos dele)

## Post 14 · 09/12 · SQL: a linha duplicada depois do JOIN
```
O erro mais traiçoeiro em SQL: a linha duplicada depois de um JOIN.

Quando você junta duas tabelas por uma chave que não é única de um dos lados, cada linha de um lado se repete uma vez por correspondência no outro. A soma dobra, o total infla e o painel parece certo.

Antes de confiar no número, conte as linhas antes e depois do JOIN. Se o resultado tem mais linhas do que a tabela principal, a chave não é única.

Qual foi o JOIN mais traiçoeiro que você já pegou?

#sql #dados #analytics
```

## Post 15 · 25/12 · A média esconde quase tudo
```
A média esconde quase tudo.

Duas turmas com a mesma média de nota podem ser bem diferentes: uma com todos em 7, outra com metade em 10 e metade em 4. A média é 7 nas duas, a realidade não.

Antes de resumir um número, olhe a distribuição: mediana, mínimo, máximo e um histograma. Se a média e a mediana divergem muito, existe uma cauda puxando o resultado, e é ali que mora a história.

Você costuma olhar a mediana ou só a média?

#estatística #dados #analytics
```

## Post 16 · 26/12 · IA como estagiário rápido
```
Trate um modelo de linguagem como um estagiário muito rápido: ele produz bastante, não cansa e às vezes erra com confiança.

Isso muda o fluxo. Você define a tarefa com critério de aceite, ele propõe, e você verifica com algo que não depende dele: um teste, um número conferido na fonte, uma segunda leitura.

O ganho de velocidade vem de gerar. A confiança vem de verificar. Quem pula a segunda parte só automatizou o erro.

Como você verifica o que a IA te entrega?

#ia #produtividade #tecnologia
```

## Post 17 · 14/12 · Mensagem de commit é documentação
```
Mensagem de commit é documentação que viaja com o código.

Uma boa mensagem responde o porquê, não o quê. O diff já mostra o que mudou. Escreva qual problema aquela mudança resolve e o que você considerou e descartou.

Commits pequenos, cada um com um motivo só, deixam o histórico legível, o revert seguro e a revisão rápida.

Qual é a sua regra para mensagens de commit?

#git #engenharia #desenvolvimento
```

## Post 18 · 15/12 · Segredo no repositório é segredo publicado
```
Segredo no repositório é segredo publicado.

Chave de API, senha de banco e token não pertencem ao código, nem em repositório privado, nem apagados no commit seguinte: o histórico guarda tudo.

O caminho: variável de ambiente ou cofre de segredos, um arquivo de exemplo sem valores e uma varredura automática no CI. Se vazou, a ordem é revogar e trocar a chave primeiro e limpar o histórico depois.

Você já varreu os seus repositórios atrás de segredos?

#segurança #devops #desenvolvimento
```

## Post 19 · 16/12 · Quando sair da planilha e ir para código
```
Quando sair da planilha e ir para código?

Minha regra: se você fez o mesmo passo manual duas vezes, a terceira já é um script. Planilha é ótima para explorar. Quando o processo se repete, ele precisa de entrada conhecida, passos escritos e uma saída que se confere.

Um script em Python não é mais esperto que a planilha. Ele é repetível, versionável e testável, e é isso que torna o resultado confiável.

O que você ainda faz à mão toda semana?

#python #excel #automação
```

## Post 20 · 27/12 · Log útil conta o porquê
```
Um log útil conta o que aconteceu e por quê, não só que deu erro.

Erro sem contexto vira caça ao tesouro às três da manhã. Registre o identificador do pedido, a entrada que causou a falha, o que o sistema tentou fazer e o que decidiu.

Guarde um número de correlação que atravesse os serviços e nunca grave senha, token nem dado pessoal. Log vaza tanto quanto qualquer banco.

O que o seu log diria se ele pudesse falar?

#observabilidade #engenharia #devops
```

## Post 21 · 28/12 · Backup que nunca foi restaurado
```
Backup que nunca foi restaurado é esperança, não backup.

A pergunta certa não é se existe cópia. É: quanto tempo leva para voltar, quanto dado se perde no pior caso e quando foi a última vez que alguém restaurou de verdade num ambiente de teste.

Agende o teste de restauração como se agenda o backup. É o único jeito de descobrir que a chave de criptografia estava só na máquina que queimou.

Quando foi o seu último teste de restauração?

#backup #infraestrutura #segurança
```

## Post 22 · 19/12 · Prompt bom é especificação boa
```
Um bom prompt é uma boa especificação.

Dê o contexto, diga o formato da saída e escreva o critério de aceite: como você saberá que está certo. Peça exemplos de falha e de sucesso. Se a resposta pode ser verificada por um teste, melhor ainda.

Quando o resultado vem ruim, a pergunta útil não é se o modelo é fraco. É: o que faltou na especificação?

Que instrução mais melhorou as suas respostas?

#ia #prompts #produtividade
```

## Post 23 · 20/12 · Nome de teste descreve a falha
```
O nome de um teste deve descrever a falha, não a função.

Um teste chamado calcular total não diz nada quando quebra. Um chamado total não soma itens cancelados diz exatamente o que parou de funcionar e onde procurar.

Escreva o teste de forma que a mensagem de erro seja a primeira linha da investigação. É pouco esforço agora e muito tempo economizado depois.

Como você nomeia os seus testes?

#testes #qualidade #desenvolvimento
```

## Post 24 · 21/12 · DAX: contexto de filtro
```
O conceito mais importante de DAX é o contexto de filtro.

Uma medida não tem um valor fixo: ela é recalculada para cada célula do visual, com os filtros que valem naquele ponto. O mesmo total mostra números diferentes por mês, por região e por produto.

Quando uma medida dá um resultado inesperado, a primeira pergunta é: que filtros estão ativos nessa célula? A função CALCULATE existe justamente para mudar esse contexto de forma explícita.

Qual função DAX mais te surpreendeu?

#powerbi #dax #dataanalytics
```

## Post 25 · 29/12 · Idempotência em APIs
```
Em APIs, idempotência salva você de duplicar pedidos.

Se o cliente repete a mesma requisição, por timeout ou clique duplo, o servidor precisa devolver o mesmo resultado sem refazer o efeito. Cobrar duas vezes ou mandar a mesma mensagem duas vezes é o erro clássico.

A solução comum: uma chave de idempotência enviada pelo cliente e guardada pelo servidor junto do resultado. Mesma chave, mesma resposta.

Você já teve duplicidade causada por retry?

#api #engenharia #backend
```

## Post 26 · 30/12 · Projeto reproduzível vale mais que certificado
```
Na minha opinião, um projeto reproduzível diz mais sobre quem trabalha com dados do que uma lista de certificados.

Reproduzível quer dizer: pergunta clara, fonte citada, código que qualquer pessoa roda, números que batem e limites do dado escritos. Isso mostra raciocínio, não só ferramenta.

Certificado prova que você estudou. Um projeto honesto prova que você sabe responder uma pergunta com dados.

O que você colocaria num portfólio hoje?

#carreira #dados #analytics
```

## Post 27 · 02/01 · Cache: fácil de começar, difícil de acertar
```
Cache é a otimização mais fácil de começar e a mais difícil de acertar.

O ganho é óbvio: responder mais rápido e gastar menos. O custo é a invalidação: quando o dado muda, quem avisa o cache?

Defina antes o prazo aceitável de dado velho, a chave que identifica cada item e o que acontece quando o cache falha. Sem isso, você troca um problema de performance por um de consistência.

Onde o cache já te pregou uma peça?

#backend #performance #engenharia
```

## Posts com histórias e números dos projetos do Edu (escritos em 02/01; nenhum sai sem o OK dele)

## Post 28 · 05/01 · 81% de chance não é certeza
```
O Palmeiras tinha 81% de chance de ser campeão brasileiro. Perdeu o título para o Flamengo.

O modelo errou? Com um caso só, não dá para saber.

Montei um painel no Power BI com as chances de título rodada a rodada. Na 21ª, estava assim: Palmeiras 81,2%, Flamengo 14,5%. Cinco rodadas depois, o Flamengo já era o favorito, com 58,8%.

O que muita gente lê em "81%" é "já ganhou". O que o número diz é outra coisa: em cada 5 situações parecidas, mais ou menos 1 termina diferente. Essa foi a 1.

Para saber se um modelo é bom, eu juntaria todas as vezes em que ele disse 80% e contaria quantas aconteceram. Se foram perto de 80%, ele está calibrado, mesmo errando algumas.

Previsão de vendas, risco de atraso, chance de cancelamento: a mesma conta vale para todas.

Na sua empresa, alguém confere depois se as previsões acertaram?

Fonte das chances: Modelo ValorFinal, CC BY 4.0.

#powerbi #dados #estatística
```
Fonte: `projetos/2026-11-18-brasileirao-2026/dados/brutos/historico.csv`. Rodada 21 (origem "publicado"): Palmeiras 81,20, Flamengo 14,47. Rodada 26: Flamengo 58,77, Palmeiras 38,12. Título do Flamengo em 21/11/2026: Band e Wikipédia ("2026 Campeonato Brasileiro Série A"), consultadas por busca em 02/01/2027.

## Post 29 · 07/01 · O dado que falta mudou o ranking (dados fictícios)
```
Meu painel dizia 16,1% de atraso. A taxa real era 27,1%.

Nenhuma fórmula estava errada. O problema era o dado que não existia.

Fiz um projeto com 6,2 milhões de voos fictícios, simulados por mim. Uma das cinco companhias deixou de registrar o horário em 23,8% dos voos durante seis meses. E os voos atrasados eram os que mais sumiam.

Resultado: a companhia com o pior registro apareceu como a mais pontual das cinco.

Como os dados são simulados, eu conheço a resposta certa. Numa empresa de verdade, ninguém me avisaria.

Por isso o painel mostra a faixa possível, e não só um número: entre 12,2% e 36,0%. Fica menos bonito e bem mais honesto.

Quando alguém aparece muito melhor que os outros, a primeira pergunta deveria ser: quanto dado está faltando ali?

Você já viu alguém ser elogiado por causa de dado faltando?

#powerbi #dados #qualidadededados
```
Fonte: `projetos/2026-11-06-atrasos-voos-ficticios/guia/numeros-post.json` (0,1606; 0,2711; 0,2376; 0,1224; 0,3600; 6.207.271 voos; abr a set/2024). Mesmo caso do post 9 (carrossel): usar um ou outro.

## Post 30 · 12/01 · O modelo maior e mais barato
```
Coletei o preço de 314 modelos de ar-condicionado. Em alguns casos, o aparelho maior custava menos que o menor.

Comparei só modelos do mesmo tipo: split inverter, só frio.

O preço do meio entre os 48 modelos de 9.000 BTUs era R$ 1.994. Dos 42 modelos de 12.000 BTUs, 10 custavam menos do que isso.

E dentro do mesmo tamanho a distância era grande: os de 12.000 iam de R$ 1.779 a R$ 3.673. Mais que o dobro.

A diferença pode ter motivo: marca, consumo, garantia, recursos. O preço sozinho não conta. Mas quem só olha um modelo nem descobre que existe a pergunta.

A coleta foi um script em Python lendo um site comparador de preços. É uma foto de um dia, 20 de novembro de 2026, com a menor oferta de cada modelo. Não vale como preço de hoje.

Que compra você faria diferente se visse todos os preços numa tabela?

#python #dados #analytics
```
Fonte: `produtos/orcamento-ar/dados/aparelhos-2026-11-20.csv` (314 linhas; filtro inverter = 1 e ciclo = frio; 9.000: n 48, mediana 1.993,95; 12.000: n 42, mín. 1.778,56, máx. 3.672,63; 10 abaixo da mediana do 9.000).

## Post 31 · 14/01 · Conta certa, painel quebrado (dados fictícios)
```
37 de 37 cálculos conferidos. E o painel abriu quebrado.

Gerei um relatório de Power BI por código, com dados fictícios de voos. Antes de abrir, conferi as medidas por dois caminhos diferentes. Tudo batia.

Aí abri no Power BI Desktop e anotei 9 problemas. Alguns deles:

1. Os títulos estavam cortados.
2. Duas tabelas apareciam sem as colunas de números.
3. O funil estava em ordem alfabética.
4. Um cartão mostrava "6 Mi" no lugar de 6.084.871 voos.

Nenhuma conferência de cálculo pegaria isso. A conta estava certa, e mesmo assim o painel não servia para quem fosse abrir.

São duas perguntas separadas: o número está certo? E a pessoa consegue ler o número? A segunda só se responde olhando a tela.

Qual foi o erro mais bobo que você só viu depois de publicar um painel?

#powerbi #dax #dados
```
Fonte: `projetos/2026-11-06-atrasos-voos-ficticios/pbip/README-PBIP.md` (tabela "O que deu errado no teste", 9 itens; 37 de 37 conferências; 6.084.871 realizados). Parte do post 10: se este sair, o 10 perde o sentido.
