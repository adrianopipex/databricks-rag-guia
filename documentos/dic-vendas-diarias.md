---
id: dic-vendas-diarias
titulo: "Dicionário: ouro.vendas_diarias"
tipo: dicionario
versao: 1
data: 2026-06-01
situacao: vigente
---

# Dicionário: ouro.vendas_diarias

A tabela ouro.vendas_diarias tem uma linha por dia, canal e categoria de produto.

A coluna receita_liquida soma os itens de pedidos pagos, enviados ou entregues, já com desconto. Ela não inclui frete nem pedidos cancelados.

A coluna ticket_medio é a receita_liquida dividida pela quantidade de pedidos.

As devoluções não são descontadas nesta tabela.

A tabela fica pronta todos os dias às 6h30, com os dados até o dia anterior. Quem cuida dela é o time Dados de Vendas.
