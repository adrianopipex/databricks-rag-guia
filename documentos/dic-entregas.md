---
id: dic-entregas
titulo: "Dicionário: prata.entregas"
tipo: dicionario
versao: 1
data: 2026-05-06
situacao: vigente
---

# Dicionário: prata.entregas

A tabela prata.entregas tem uma linha por entrega. Um pedido pode ter mais de uma, quando os itens saem de depósitos diferentes.

A coluna atraso_dias é a diferença entre data_entrega e data_prometida. Valor negativo significa que chegou antes do prazo.

Enquanto o pacote não é entregue, data_entrega e atraso_dias ficam nulos. Não troque esse nulo por zero, porque o pedido pareceria pontual.

Os dados vêm das transportadoras duas vezes por dia, às 8h e às 20h. Quem cuida dela é o time Dados de Logística.
