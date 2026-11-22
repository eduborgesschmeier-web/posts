# Loja de drop 100% automática

Ideia vinda do áudio de 22/11/2026. Resumo do que foi dito:

- Uma loja de dropshipping que roda sozinha: o cliente compra, o fornecedor envia direto pra casa dele, o sistema cuida da comunicação com o fornecedor, de cupons, descontos e de buscar fornecedores novos.
- Duas frentes de venda:
  1. **Drop próprio**: produtos físicos (camisa, boné, smartwatch, o que for) vendidos na nossa loja.
  2. **Loja automática como produto**: vender a loja pronta e automatizada pra outras pessoas. Tem gente no Instagram vendendo loja de drop por R$ 50; a nossa custa mais por ser 100% automatizada. Dá pra vender consultoria junto.
- **Comissão de fornecedores**: embutir fornecedores parceiros nas lojas vendidas. Cada loja que opera gera volume pra eles, e eles repassam um percentual. Com ~150 lojas vendidas isso vira receita recorrente.

## O que precisa existir (MVP)

| Peça | O que faz | Observação |
|---|---|---|
| Loja | Catálogo, carrinho, pagamento | Nuvemshop (já temos acesso) ou site próprio |
| Pedido -> fornecedor | Quando o pagamento aprova, manda o pedido pro fornecedor com endereço do cliente | começar por e-mail/WhatsApp, depois API |
| Rastreio | Puxa código do fornecedor e avisa o cliente | |
| Cupons e descontos | Regras automáticas (carrinho abandonado, primeira compra) | |
| Busca de fornecedor | Rotina que compara preço e prazo de fornecedores novos | semi-automática no começo |
| Pacote "loja pronta" | Modelo clonável + fornecedores embutidos + link de afiliado/comissão | é a segunda frente |

## Decisões em aberto (precisam do Eduardo e do Felipe)

1. ~~Nicho do drop próprio~~ — decidido em 22/11: **camisas e bonés**. Catálogo piloto de 10 itens em `catalogo_piloto.csv` (custos e fornecedores ainda vazios).
2. Preço da loja pronta (acima de R$ 50, quanto?).
3. Quais fornecedores já existem em conversa e que condição de comissão eles dão.
4. Plataforma: Nuvemshop ou construir.

## Riscos a tratar logo

- Prazo de entrega de fornecedor internacional (reclamação e chargeback).
- Obrigação fiscal e CDC: quem vende é responsável pela entrega, mesmo com o fornecedor enviando.
- Comissão de fornecedor só vale se estiver em contrato escrito.

## Próximos passos

1. Validar nicho e 3 fornecedores candidatos com preço, prazo e política de comissão.
2. Montar a loja piloto (frente 1) com 10 produtos.
3. Automatizar o fluxo pedido -> fornecedor -> rastreio.
4. Empacotar como loja pronta (frente 2) depois que a piloto vender.
