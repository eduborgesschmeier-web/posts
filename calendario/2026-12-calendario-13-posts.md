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
| 13 | 13/12 | Balanço de 13 dias + pergunta à comunidade | texto | pronto |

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

## Post 13 · 13/12 · Balanço
```
13 posts em 13 dias. O que aprendi.

1. Resultado que aparece uma vez não é resultado: precisa se repetir em corte independente.
2. Intervalo é mais honesto do que número único.
3. O registro do que falhou vale tanto quanto o do que funcionou.
4. Dado público é cheio de buracos: avise onde ele termina.

Qual base pública você cruzaria primeiro, e que pergunta faria a ela?

#dadosabertos #cienciadedados #estatística
```
