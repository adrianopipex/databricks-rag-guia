---
id: dic-pedidos
titulo: "Dicionário: prata.pedidos"
tipo: dicionario
versao: 1
data: 2026-03-10
situacao: vigente
---

# Dicionário: prata.pedidos

A tabela prata.pedidos tem uma linha por pedido feito no site, no aplicativo ou no televendas. A chave é id_pedido.

A coluna valor_total é DECIMAL(12,2) e já inclui o frete e os descontos. Para analisar receita sem frete, use ouro.vendas_diarias.

A coluna status aceita cinco valores: criado, pago, enviado, entregue e cancelado.

A coluna canal aceita site, app e televendas.

A tabela é atualizada de hora em hora. Quem cuida dela é o time Dados de Vendas.
