---
id: dic-itens-pedido
titulo: "Dicionário: prata.itens_pedido"
tipo: dicionario
versao: 1
data: 2026-03-10
situacao: vigente
---

# Dicionário: prata.itens_pedido

A tabela prata.itens_pedido tem uma linha por produto dentro de cada pedido. A chave é formada por id_pedido e numero_item.

A coluna preco_unitario guarda o preço no momento da compra, e não o preço atual do catálogo.

A coluna desconto_item vem em reais, e não em porcentagem.

Brindes aparecem com preco_unitario igual a zero e brinde igual a verdadeiro.

Para ligar com os pedidos, use id_pedido. Quem cuida dela é o time Dados de Vendas.
