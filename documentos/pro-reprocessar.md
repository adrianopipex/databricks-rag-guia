---
id: pro-reprocessar
titulo: "Procedimento: reprocessar um dia de vendas"
tipo: procedimento
versao: 1
data: 2026-05-12
situacao: vigente
---

# Procedimento: reprocessar um dia de vendas

Use este procedimento quando um dia já publicado precisa ser recalculado.

1. Confirme com o time Dados de Vendas qual dia será refeito.

2. Execute o job recalcular_vendas com o parâmetro data_referencia no formato AAAA-MM-DD.

3. O job apaga e grava de novo só aquele dia. Ele pode ser repetido sem duplicar linhas.

4. Confira o resultado em controle.conferencia_totais.

Para refazer mais de 7 dias de uma vez, peça autorização ao time Plataforma de Dados, porque o custo é maior.
