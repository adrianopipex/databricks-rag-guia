---
id: pro-coluna-nova
titulo: "Procedimento: a origem mudou uma coluna"
tipo: procedimento
versao: 1
data: 2026-07-10
situacao: vigente
---

# Procedimento: a origem mudou uma coluna

Coluna nova na origem entra na bronze automaticamente, mas não aparece na prata até alguém aprovar.

Coluna removida ou renomeada faz a carga da prata parar.

1. Compare o arquivo novo com o contrato de dados da tabela.

2. Combine a mudança com o time responsável pela tabela.

3. Atualize o contrato e o código no mesmo pull request.

Mudanças que quebram relatórios precisam ser avisadas com 10 dias úteis de antecedência.
