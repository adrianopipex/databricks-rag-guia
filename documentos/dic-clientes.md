---
id: dic-clientes
titulo: "Dicionário: prata.clientes"
tipo: dicionario
versao: 1
data: 2026-04-02
situacao: vigente
---

# Dicionário: prata.clientes

A tabela prata.clientes tem uma linha por cliente. A chave é id_cliente.

O CPF não fica aberto: a coluna cpf_hash guarda um código gerado a partir dele, que serve para juntar tabelas, mas não permite ler o documento.

A coluna segmento aceita novo, recorrente e vip. Um cliente é vip quando soma mais de R$ 5.000 em compras entregues nos últimos 12 meses.

A coluna aceita_marketing indica se a pessoa autorizou receber campanhas.

A tabela é atualizada uma vez por dia, às 3h. Quem cuida dela é o time Dados de Clientes.
