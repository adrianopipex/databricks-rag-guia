---
id: qua-pedidos-v2
titulo: "Regra de qualidade: carga de pedidos"
tipo: qualidade
versao: 2
data: 2026-08-05
situacao: vigente
---

# Regra de qualidade: carga de pedidos

Antes de entrar na prata, cada pedido passa por três regras: id_pedido preenchido, valor_total maior ou igual a zero e id_cliente preenchido.

O que não passa vai para a tabela prata.pedidos_quarentena, com o motivo.

Se mais de 2% dos pedidos do lote forem para a quarentena, a carga para e o time Dados de Vendas recebe um aviso.

O aviso é enviado no canal do Teams chamado Alertas de Dados.
