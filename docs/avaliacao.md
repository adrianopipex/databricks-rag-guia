# Avaliação do Guia

Registro dos testes, na ordem em que foram feitos, em dezembro de 2026. O resumo está no [README](../README.md).

As perguntas e os documentos foram escritos juntos, com ajuda de IA. Por isso, os testes mostram se o processo funciona, e não a qualidade com perguntas reais.

## 1. Busca por palavra-chave

`python scripts/medir_palavras.py` mede três versões (BM25) nas 22 perguntas de ajuste que têm resposta. As perguntas finais não entraram nessa medição.

| Versão | Certo em 1º lugar | Certo entre os 3 primeiros |
|---|---:|---:|
| Literal | 14 de 22 | 17 de 22 |
| Simplificada: sem acento, plural e palavras comuns | 13 de 22 | 18 de 22 |
| Simplificada, só com documentos vigentes | 16 de 22 | 19 de 22 |

- Pergunta direta: 10 de 10 em primeiro lugar. Com outras palavras: 2 de 8, na última versão.
- Quando existe versão antiga, filtrar os documentos vigentes levou de 1 para 4 acertos em 4.
- A pontuação não separa pergunta com resposta de pergunta sem resposta.

São poucas perguntas: as diferenças entre versões indicam um caminho, e não uma prova.

## 2. Teste dos modelos no Databricks

`python scripts/testar_modelos.py --perfil PERFIL` faz 8 chamadas a modelos já disponíveis no Free Edition. Esse teste não cria nada no workspace.

| Modelo | Resultado do teste |
|---|---|
| `databricks-qwen3-embedding-0-6b` | Respondeu em cerca de 2 s por lote de 16 textos |
| `databricks-qwen3-next-80b-a3b-instruct` | Respondeu em 1 a 2 s, sempre no formato JSON pedido |

Nas 8 perguntas com outras palavras, só com documentos vigentes:

| Busca | Certo em 1º lugar | Certo entre os 3 primeiros |
|---|---:|---:|
| Palavra-chave | 2 | 5 |
| Vetorial, calculada no computador, sem instrução na pergunta | 5 | 6 |
| Vetorial, com instrução em inglês na pergunta | 4 | 6 |

- O modelo de linguagem recebeu 5 perguntas. Nas duas sem resposta, disse que não sabia. Em uma em que a busca falhou, também não inventou.
- Na pergunta 13, confundiu preço com custo e afirmou algo que não está nos documentos. A pergunta também é ambígua.
- Uma chamada com 48 textos não respondeu em 90 segundos. Em lotes de 16, funcionou. A causa não foi confirmada.

É um teste de funcionamento, e não uma avaliação dos modelos.

## 3. Primeiro teste final

As regras foram escritas antes, em [plano_final.md](../resultados/plano_final.md). As 30 perguntas finais foram usadas uma vez.

| Medida | Palavra-chave | Mista |
|---|---:|---:|
| Respondeu certo, entre as que têm resposta | 17 de 22 | 16 de 22 |
| Disse que não sabia, entre as sem resposta | 7 de 8 | 8 de 8 |
| Total | 24 de 30 | 24 de 30 |

**A busca mista não foi melhor que a palavra-chave nesse teste.**

- **Principal problema:** nas duas versões, o modelo recusou 5 perguntas (33, 41, 45, 46 e 47) com o documento certo em mãos. Em todas, a resposta certa é "Não".
- **Falha de busca:** a mista não trouxe o documento da pergunta 44.
- **Resposta indevida:** com palavra-chave, a pergunta 60 recebeu o procedimento geral de acesso para uma tabela que não aparece nos documentos.

Só na parte de busca, o documento certo ficou em primeiro lugar em 21 de 22 com a vetorial, 20 com a mista e 17 com a palavra-chave. A vetorial não foi a escolhida no ajuste, e trocar agora seria escolher olhando o teste.

As respostas foram lidas uma a uma por quem escreveu as perguntas.

```
python scripts/comparar_buscas.py ajuste --perfil PERFIL
python scripts/responder.py ajuste --saida NOME --perfil PERFIL
```

## 4. Segundo teste: correção das recusas

O modelo recusava perguntas de "posso?" mesmo com a regra em mãos. A nova instrução pede que ele copie a frase que decide a resposta. O código confere se essa frase existe no documento citado; se não existir, a resposta vira "não sei".

As 60 perguntas antigas viraram ajuste. As 30 novas foram escritas antes da instrução e usadas uma vez, com as regras de [plano_final_2.md](../resultados/plano_final_2.md). A busca foi a mista nos dois casos.

| Medida | Instrução antiga | Instrução nova |
|---|---:|---:|
| Respondeu certo, entre as que têm resposta | 17 de 22 | 22 de 22 |
| Disse que não sabia, entre as sem resposta | 8 de 8 | 8 de 8 |

- A instrução nova gasta cerca de 40% mais tokens.
- **Risco que continua:** com o documento certo retirado de propósito, 1 de 13 perguntas do ajuste recebeu resposta errada, com um trecho verdadeiro que falava de outra coluna. Conferir o trecho não garante que ele responda à pergunta.
- Nesse teste, a busca trouxe todos os documentos certos. No primeiro, faltou 1 de 22.

Acertar 30 de 30 não significa acertar sempre: a margem vai de cerca de 89% a 100%, e só para perguntas parecidas com estas. As perguntas e os documentos são da mesma origem.

A primeira leitura das respostas foi feita com ajuda de IA. Depois, o autor do projeto leu as 22 respostas dadas no segundo teste e considerou todas certas, em [conferencia_respostas.md](../conferencia_respostas.md).
