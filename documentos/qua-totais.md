---
id: qua-totais
titulo: "Regra de qualidade: conferência de totais"
tipo: qualidade
versao: 1
data: 2026-06-01
situacao: vigente
---

# Regra de qualidade: conferência de totais

Todos os dias, a soma de receita da ouro.vendas_diarias é comparada com a soma calculada a partir da prata.

A diferença aceita é de até R$ 1,00 por dia, por causa de arredondamento.

Acima disso, a tabela ouro não é publicada e continua com os dados do dia anterior.

O resultado de cada conferência fica gravado em controle.conferencia_totais por 12 meses.
