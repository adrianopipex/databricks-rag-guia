<img src="app/logo.svg" alt="Logo do Guia" width="96">

# Guia: perguntas sobre dados, com fonte, no Databricks

Um app em que a pessoa pergunta sobre os dados da empresa e recebe a resposta, a frase do documento que a sustenta e a fonte. Quando a resposta não está nos documentos, ele diz que não encontrou.

As dúvidas sobre dados costumam se repetir: o que uma coluna significa, qual regra vale hoje, quem avisar quando a carga falha. A resposta quase sempre está escrita em algum lugar, às vezes em uma versão antiga. O projeto usa RAG, que é buscar os documentos certos e pedir a um modelo de linguagem que responda só com eles.

A empresa, os 30 documentos e as 96 perguntas são fictícios e foram escritos com ajuda de IA. Quatro documentos são versões antigas que contradizem as atuais, de propósito.

![Tela do Guia com a pergunta sobre ler direto da bronze, a resposta "Não", a frase copiada do documento e a fonte](docs/tela.jpg)

## Resultado

Teste com 30 perguntas novas, usadas uma única vez:

| Medida | Primeira instrução | Instrução final |
|---|---:|---:|
| Respondeu certo, quando havia resposta | 17 de 22 | 22 de 22 |
| Disse que não sabia, quando não havia | 8 de 8 | 8 de 8 |

O que os testes ensinaram:

- **A busca mais sofisticada não melhorou a resposta.** No primeiro teste, a busca mista (vetorial com palavras) empatou com a simples, por palavra-chave: 24 de 30 cada uma.
- **O maior problema estava no modelo.** Ele recusava perguntas como "posso usar o arquivo de ontem?" mesmo com a regra em mãos.
- **Copiar a frase antes de responder resolveu as recusas.** O código confere se a frase existe no documento. Se não existir, a resposta não é mostrada.
- **Filtrar os documentos antigos ajudou** antes de entrar qualquer IA: de 1 para 4 acertos em 4 perguntas sobre regras que mudaram.

Acertar 30 de 30 em um teste pequeno não significa acertar sempre: a margem começa perto de 89%. O passo a passo, com os erros, está em [docs/avaliacao.md](docs/avaliacao.md).

## Arquitetura

![A pessoa pergunta no app Guia, no Databricks Apps. O app busca 5 documentos atuais no índice de busca, criado a partir da tabela documentos, e envia ao modelo de linguagem. O modelo devolve a resposta e a frase copiada. O app confere a frase no documento antes de mostrar.](docs/arquitetura.png)

| Decisão | Motivo |
|---|---|
| O modelo copia a frase, e o código confere | Uma frase inventada não chega à tela |
| O índice guarda versões antigas, e a busca filtra | Dá para medir o efeito do filtro com um índice só |
| O app só lê o índice e consulta o modelo | Ele não acessa as tabelas nem grava as perguntas |
| Identidade do app, sem token | Nenhuma senha no repositório |
| Página declarada em português (`iniciar.py`) | Sem isso, o Chrome pode traduzir os documentos |

## Como rodar

Pré-requisitos: Python 3.11, [Databricks CLI](https://docs.databricks.com/aws/en/dev-tools/cli/install) conectado e uma conta no [Databricks Free Edition](https://www.databricks.com/learn/free-edition), sem custo. Troque `PERFIL` pelo nome do seu perfil no CLI. Os comandos são para PowerShell.

**1. Criar as tabelas e a busca**

```powershell
python databricks/criar_base.py tabelas --perfil PERFIL
python databricks/criar_base.py endpoint --perfil PERFIL
python databricks/criar_base.py indice --perfil PERFIL
python databricks/criar_base.py situacao --perfil PERFIL
```

Repita o último comando até aparecer `'ready': True`. Leva alguns minutos. Depois, confira:

```powershell
python databricks/testar_indice.py --perfil PERFIL
```

**2. Abrir o app no computador**

```powershell
python -m venv .venv
.venv\Scripts\pip install -r app\requirements.txt
$env:DATABRICKS_CONFIG_PROFILE = "PERFIL"
.venv\Scripts\python app\iniciar.py --server.address localhost
```

**3. Publicar no Databricks Apps**

```powershell
databricks apps create --json "@databricks/app.json" --profile PERFIL
databricks workspace import-dir app /Workspace/Users/SEU_USUARIO/guia-app --overwrite --profile PERFIL
databricks apps deploy guia --source-code-path /Workspace/Users/SEU_USUARIO/guia-app --profile PERFIL
```

**4. Desligar.** O endpoint de busca fica ligado e pode gastar a cota do Free Edition. Ao terminar:

```powershell
databricks vector-search-indexes delete-index workspace.guia.documentos_indice --profile PERFIL
databricks vector-search-endpoints delete-endpoint guia-busca --profile PERFIL
databricks apps stop guia --profile PERFIL
```

Os testes não chamam o Databricks: `.venv\Scripts\python -m unittest discover tests`.

## O que foi testado

| Parte | Situação |
|---|---|
| Documentos e perguntas | `scripts/conferir_base.py` confere se cada resposta tem um trecho em documento atual |
| Respostas do teste final | As 22 foram lidas pelo autor do projeto, que considerou todas certas: [conferencia_respostas.md](conferencia_respostas.md) |
| Código | 17 testes automáticos |
| Tabelas, índice e modelos | Executados no Free Edition, em 28/12/2026 |
| App publicado | Três perguntas conferidas na tela, em 28/12/2026 |
| Comandos para desligar | Documentados, ainda não executados |
| Atualizar documentos e sincronizar o índice | Documentado, ainda não executado |

## Limites

- As perguntas e os documentos têm a mesma origem, então o teste é mais fácil que o uso real. Faltam perguntas de quem não conhece os documentos.
- Se a busca não trouxer o documento certo, o modelo ainda pode errar. Com esse documento retirado de propósito, 1 de 13 perguntas recebeu resposta errada, com uma frase verdadeira sobre outra coluna.
- São 30 documentos curtos. Com milhares, a busca precisa ser medida de novo.

## Pastas

| Pasta | Conteúdo |
|---|---|
| `app/` | App em Streamlit, instrução do modelo e conferência da frase |
| `documentos/` e `data/` | Textos fictícios e perguntas com resposta esperada |
| `databricks/` | Criação das tabelas, do índice e definição do app |
| `guia/` e `scripts/` | Busca por palavra-chave e comparação das versões |
| `resultados/` | Respostas de cada teste e regras escritas antes deles |

## Referências

- [Databricks Apps](https://docs.databricks.com/aws/en/dev-tools/databricks-apps/)
- [Limites do Free Edition](https://docs.databricks.com/aws/en/getting-started/free-edition-limitations)
