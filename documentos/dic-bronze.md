---
id: dic-bronze
titulo: "Camada bronze: o que é e como usar"
tipo: dicionario
versao: 1
data: 2026-02-20
situacao: vigente
---

# Camada bronze: o que é e como usar

A camada bronze guarda os dados como chegaram da origem, com todas as colunas em texto.

Cada linha recebe duas colunas de controle: _arquivo, com o nome do arquivo de origem, e _ingerido_em, com a data e a hora da carga.

Relatórios e painéis não devem ler a bronze. Ela existe para auditoria e reprocessamento.

O mesmo registro pode aparecer mais de uma vez, porque a remoção de repetidos acontece só na prata.

O acesso à bronze é restrito ao time Plataforma de Dados e aos times de dados responsáveis.
