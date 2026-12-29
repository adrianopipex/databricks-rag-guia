---
id: qua-pedidos-v1
titulo: "Regra de qualidade: carga de pedidos"
tipo: qualidade
versao: 1
data: 2026-02-10
situacao: substituido
substituido_por: qua-pedidos-v2
---

# Regra de qualidade: carga de pedidos

Antes de entrar na prata, cada pedido passa por três regras: id_pedido preenchido, valor_total maior ou igual a zero e id_cliente preenchido.

O que não passa vai para a tabela prata.pedidos_quarentena, com o motivo.

Se mais de 5% dos pedidos do lote forem para a quarentena, a carga para e o time Dados de Vendas recebe um aviso.

O aviso é enviado por e-mail.
