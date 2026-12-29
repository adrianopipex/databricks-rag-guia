---
id: qua-clientes
titulo: "Regra de qualidade: clientes repetidos"
tipo: qualidade
versao: 1
data: 2026-04-20
situacao: vigente
---

# Regra de qualidade: clientes repetidos

Dois cadastros são tratados como a mesma pessoa quando têm o mesmo cpf_hash.

Nesse caso, fica o cadastro com a atualização mais recente, e os outros ids são guardados em prata.clientes_mapa.

Quando o cpf_hash está vazio, os cadastros não são unidos, mesmo que o nome e o e-mail sejam iguais.

A verificação roda todos os dias, depois da carga das 3h.
