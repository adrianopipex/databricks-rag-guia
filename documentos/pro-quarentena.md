---
id: pro-quarentena
titulo: "Procedimento: quarentena acima do limite"
tipo: procedimento
versao: 1
data: 2026-08-20
situacao: vigente
---

# Procedimento: quarentena acima do limite

1. Consulte prata.pedidos_quarentena e agrupe por motivo.

2. Se um único motivo concentrar a maior parte das linhas, avise o time do sistema de origem com três exemplos.

3. Não aumente o limite para liberar a carga.

4. Depois da correção na origem, execute o job carga_pedidos de novo. As linhas corrigidas saem da quarentena sozinhas.

Quem decide liberar uma carga parada é a liderança do time Dados de Vendas.
