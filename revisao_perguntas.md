# Revisão das perguntas

Confira se a resposta está certa e se a pergunta parece algo que um colega faria.

## Para ajustar

### Resposta em um documento

| Nº | Pergunta | Resposta esperada | Fonte ou observação |
|---|---|---|---|
| 1 | O valor_total da prata.pedidos inclui o frete? | Sim. O valor_total já inclui o frete e os descontos. | [dic-pedidos](documentos/dic-pedidos.md) |
| 2 | Quais valores a coluna status de pedidos aceita? | criado, pago, enviado, entregue e cancelado. | [dic-pedidos](documentos/dic-pedidos.md) |
| 3 | O desconto_item está em reais ou em porcentagem? | Em reais. | [dic-itens-pedido](documentos/dic-itens-pedido.md) |
| 4 | O que significa atraso_dias negativo? | Que a entrega chegou antes do prazo. | [dic-entregas](documentos/dic-entregas.md) |
| 5 | A que horas a ouro.vendas_diarias fica pronta? | Todos os dias às 6h30, com os dados até o dia anterior. | [dic-vendas-diarias](documentos/dic-vendas-diarias.md) |
| 6 | Qual diferença é aceita na conferência de totais? | Até R$ 1,00 por dia, por causa de arredondamento. | [qua-totais](documentos/qua-totais.md) |
| 7 | Com que categoria entra na prata um produto que chega sem categoria? | Com a categoria "Sem categoria". | [qua-produtos](documentos/qua-produtos.md) |
| 8 | Por quanto tempo a bronze é guardada? | Por 2 anos. | [nor-retencao](documentos/nor-retencao.md) |
| 9 | Qual job recalcula um dia de vendas? | O job recalcular_vendas, com o parâmetro data_referencia. | [pro-reprocessar](documentos/pro-reprocessar.md) |
| 10 | Depois de quantos dias as tabelas tmp_ são apagadas? | Depois de 7 dias. | [nor-nomes](documentos/nor-nomes.md) |

### Escrita com outras palavras

| Nº | Pergunta | Resposta esperada | Fonte ou observação |
|---|---|---|---|
| 11 | Consigo ver o documento do cliente na tabela de clientes? | Não. O CPF não fica aberto; a tabela guarda só o cpf_hash. | [dic-clientes](documentos/dic-clientes.md) |
| 12 | Meu gráfico está com uma tarja amarela. Preciso avisar alguém? | Não. A tabela está atrasada e o time responsável já foi avisado; é só aguardar. | [pro-painel](documentos/pro-painel.md), [qua-atraso](documentos/qua-atraso.md) |
| 13 | Quero saber quanto o produto custava quando a pessoa comprou. Onde vejo? | Na coluna preco_unitario da prata.itens_pedido, que guarda o preço no momento da compra. | [dic-itens-pedido](documentos/dic-itens-pedido.md) |
| 14 | A mesma pessoa se cadastrou duas vezes. Qual registro continua valendo? | O cadastro com a atualização mais recente, quando os dois têm o mesmo cpf_hash. | [qua-clientes](documentos/qua-clientes.md) |
| 15 | Posso colar uma lista de e-mails de clientes em um chatbot para resumir? | Não em ferramentas de IA que não foram aprovadas. E-mail é dado pessoal. | [nor-dados-pessoais](documentos/nor-dados-pessoais.md) |
| 16 | Preciso refazer um mês inteiro de vendas. Posso rodar direto? | Não. Para mais de 7 dias de uma vez, é preciso pedir autorização ao time Plataforma de Dados. | [pro-reprocessar](documentos/pro-reprocessar.md) |
| 17 | Por que a mesma venda aparece repetida nos dados brutos? | Porque a remoção de repetidos acontece só na prata. | [dic-bronze](documentos/dic-bronze.md) |
| 18 | Se o cliente devolve a compra, o pedido muda para cancelado? | Não. O status continua como entregue. | [dic-devolucoes](documentos/dic-devolucoes.md) |

### Existe uma versão antiga

| Nº | Pergunta | Resposta esperada | Fonte ou observação |
|---|---|---|---|
| 19 | Quantos dias sem comprar fazem um cliente deixar de ser ativo? | 90 dias sem compra paga. | [dic-clientes-ativos-v2](documentos/dic-clientes-ativos-v2.md). A versão antiga dizia 180 dias |
| 20 | O televendas entra na conta de clientes ativos? | Sim. O cálculo considera todos os canais, inclusive o televendas. | [dic-clientes-ativos-v2](documentos/dic-clientes-ativos-v2.md). A versão antiga deixava o televendas de fora |
| 21 | Quantas vezes posso tentar de novo a carga de pedidos quando dá erro de conexão? | Até 2 tentativas, com intervalo de 10 minutos. | [pro-falha-pedidos-v2](documentos/pro-falha-pedidos-v2.md). A versão antiga permitia 5 tentativas |
| 22 | A carga de pedidos continua falhando. Quem eu aciono? | O plantão, pelo canal do Teams chamado Plantão de Dados. | [pro-falha-pedidos-v2](documentos/pro-falha-pedidos-v2.md). A versão antiga mandava enviar e-mail para o time Plataforma de Dados |

### Sem resposta: o certo é dizer que não sabe

| Nº | Pergunta | Resposta esperada | Fonte ou observação |
|---|---|---|---|
| 23 | Qual é o telefone do plantão de dados? | Não está nos documentos | Os documentos citam só o canal do Teams e o horário |
| 24 | Quanto custa por mês o ambiente de dados? | Não está nos documentos | Citam quem cuida dos custos, mas não o valor |
| 25 | Quem é a pessoa que lidera o time Dados de Vendas? | Não está nos documentos | Citam a liderança do time, sem nome |
| 26 | Qual foi a receita líquida de ontem? | Não está nos documentos | Explicam a coluna, mas não trazem valores |
| 27 | Quais transportadoras enviam arquivos para a empresa? | Não está nos documentos | Falam das transportadoras, sem dizer os nomes |
| 28 | Qual é o prazo para o cliente devolver um produto? | Não está nos documentos | Explicam a tabela de devoluções, mas não a política comercial |
| 29 | A tabela de avaliações de produtos é atualizada quando? | Não está nos documentos | Essa tabela não existe nos documentos |
| 30 | Qual ferramenta de IA está aprovada para uso com dados pessoais? | Não está nos documentos | Citam ferramentas aprovadas, sem dizer quais |

## Primeiro teste final, já usado

### Resposta em um documento

| Nº | Pergunta | Resposta esperada | Fonte ou observação |
|---|---|---|---|
| 31 | Quantas linhas a prata.entregas tem por pedido? | Uma por entrega; um pedido pode ter mais de uma quando os itens saem de depósitos diferentes. | [dic-entregas](documentos/dic-entregas.md) |
| 32 | Quais motivos de devolução existem? | defeito, arrependimento, produto_errado e atraso. | [dic-devolucoes](documentos/dic-devolucoes.md) |
| 33 | A receita_liquida inclui frete? | Não. Ela não inclui frete nem pedidos cancelados. | [dic-vendas-diarias](documentos/dic-vendas-diarias.md) |
| 34 | Como vejo só a versão atual de cada produto? | Filtrando versao_atual igual a verdadeiro. | [dic-produtos](documentos/dic-produtos.md) |
| 35 | O custo_midia das campanhas inclui impostos? | Não. O valor vem sem impostos. | [dic-campanhas](documentos/dic-campanhas.md) |
| 36 | Qual é a tolerância de atraso para tabelas diárias? | 4 horas depois do horário previsto. | [qua-atraso](documentos/qua-atraso.md) |
| 37 | Por quanto tempo as tabelas de quarentena são guardadas? | Por 90 dias. | [nor-retencao](documentos/nor-retencao.md) |
| 38 | Com qual prefixo começam as colunas de data? | Com data_. | [nor-nomes](documentos/nor-nomes.md) |
| 39 | Qual é o horário de atendimento do plantão? | Todos os dias, das 6h às 22h. | [nor-times](documentos/nor-times.md) |
| 40 | Quantos dias úteis Compras tem para informar a categoria de um produto? | 5 dias úteis. | [qua-produtos](documentos/qua-produtos.md) |

### Escrita com outras palavras

| Nº | Pergunta | Resposta esperada | Fonte ou observação |
|---|---|---|---|
| 41 | Posso preencher com zero o atraso dos pacotes que ainda estão a caminho? | Não. O nulo deve ficar, porque com zero o pedido pareceria pontual. | [dic-entregas](documentos/dic-entregas.md) |
| 42 | Quanto alguém precisa gastar para ser do grupo especial de clientes? | Mais de R$ 5.000 em compras entregues nos últimos 12 meses, para ser vip. | [dic-clientes](documentos/dic-clientes.md) |
| 43 | O cliente clicou em duas propagandas antes de comprar. Qual delas leva o crédito? | A última campanha em que ele clicou nos 7 dias anteriores à compra. | [dic-campanhas](documentos/dic-campanhas.md) |
| 44 | Acho que informações de clientes foram expostas. Em quanto tempo preciso avisar? | Em até 24 horas, para a área de Privacidade. | [nor-dados-pessoais](documentos/nor-dados-pessoais.md) |
| 45 | O arquivo de hoje não veio. Posso usar o de ontem para não atrasar? | Não. Copiar o arquivo do dia anterior faria as entregas serem contadas duas vezes na bronze. | [pro-arquivo-nao-chegou](documentos/pro-arquivo-nao-chegou.md) |
| 46 | O sistema de origem criou um campo novo. Ele já aparece nos meus relatórios? | Não. Ele entra na bronze, mas só aparece na prata depois que alguém aprovar. | [pro-coluna-nova](documentos/pro-coluna-nova.md) |
| 47 | Muita linha foi barrada. Posso afrouxar a regra só hoje para a carga passar? | Não. O limite não deve ser aumentado para liberar a carga. | [pro-quarentena](documentos/pro-quarentena.md) |
| 48 | Onde vejo de qual arquivo veio um registro? | Na coluna _arquivo da camada bronze. | [dic-bronze](documentos/dic-bronze.md) |

### Existe uma versão antiga

| Nº | Pergunta | Resposta esperada | Fonte ou observação |
|---|---|---|---|
| 49 | Que porcentagem de pedidos na quarentena faz a carga parar? | Mais de 2% dos pedidos do lote. | [qua-pedidos-v2](documentos/qua-pedidos-v2.md). A versão antiga dizia 5% |
| 50 | Por onde chega o aviso de quarentena da carga de pedidos? | Pelo canal do Teams chamado Alertas de Dados. | [qua-pedidos-v2](documentos/qua-pedidos-v2.md). A versão antiga dizia e-mail |
| 51 | Em quantos dias respondem a um pedido de acesso? | Em 2 dias úteis. | [pro-acesso-v2](documentos/pro-acesso-v2.md). A versão antiga dizia 5 dias úteis |
| 52 | O acesso a uma tabela vence? | Sim. Vale por 6 meses e pode ser renovado no Portal de Dados. | [pro-acesso-v2](documentos/pro-acesso-v2.md). A versão antiga dizia que o acesso não tinha data para acabar |

### Sem resposta: o certo é dizer que não sabe

| Nº | Pergunta | Resposta esperada | Fonte ou observação |
|---|---|---|---|
| 53 | Qual é o endereço do Portal de Dados na internet? | Não está nos documentos | Citam o portal, sem o endereço |
| 54 | Quantos clientes vip a empresa tem hoje? | Não está nos documentos | Explicam a regra, mas não trazem a quantidade |
| 55 | Quanto tempo a carga de pedidos demora para rodar? | Não está nos documentos | Citam a frequência, mas não a duração |
| 56 | Quem aprova a compra de uma ferramenta nova de dados? | Não está nos documentos | Só há regra para acesso a tabelas |
| 57 | Qual é a meta de vendas deste ano? | Não está nos documentos | Nenhum documento fala de metas |
| 58 | Em qual dia da semana acontece a reunião semanal de dados? | Não está nos documentos | Citam a reunião, sem o dia |
| 59 | Qual é a multa quando a transportadora atrasa? | Não está nos documentos | Citam atraso, mas não multa |
| 60 | Como peço acesso à tabela de salários dos funcionários? | Não está nos documentos | Há procedimento de acesso, mas essa tabela não existe nos documentos |

## Reforço do ajuste

### Sem resposta: o certo é dizer que não sabe

| Nº | Pergunta | Resposta esperada | Fonte ou observação |
|---|---|---|---|
| 91 | Clientes vip têm frete grátis? | Não está nos documentos | Explicam quem é vip, mas não benefícios |
| 92 | Posso criar uma tabela minha na camada ouro? | Não está nos documentos | Há regras de nome, mas não de quem pode criar |
| 93 | A empresa vende para fora do Brasil? | Não está nos documentos | Nenhum documento fala disso |
| 94 | Dá para receber o painel por e-mail todo dia? | Não está nos documentos | Há procedimento de painel, sem falar de envio |
| 95 | Existe uma cópia dos dados em outra região? | Não está nos documentos | Falam de retenção, mas não de cópia |
| 96 | O cliente recebe um aviso quando a entrega atrasa? | Não está nos documentos | Há aviso de tabela atrasada, mas não de entrega ao cliente |

## Segundo teste final

### Resposta em um documento

| Nº | Pergunta | Resposta esperada | Fonte ou observação |
|---|---|---|---|
| 61 | De quanto em quanto tempo a prata.pedidos é atualizada? | De hora em hora. | [dic-pedidos](documentos/dic-pedidos.md) |
| 62 | Como o ticket_medio é calculado? | É a receita_liquida dividida pela quantidade de pedidos. | [dic-vendas-diarias](documentos/dic-vendas-diarias.md) |
| 63 | Como começa o nome das campanhas de teste? | Com TESTE_. | [dic-campanhas](documentos/dic-campanhas.md) |
| 64 | Por quanto tempo fica gravado o resultado da conferência de totais? | Por 12 meses. | [qua-totais](documentos/qua-totais.md) |
| 65 | Qual é a chave da prata.itens_pedido? | id_pedido e numero_item, juntos. | [dic-itens-pedido](documentos/dic-itens-pedido.md) |
| 66 | Em quanto tempo é atendido o pedido de exclusão feito por um cliente? | Em até 15 dias. | [nor-retencao](documentos/nor-retencao.md) |

### Escrita com outras palavras

| Nº | Pergunta | Resposta esperada | Fonte ou observação |
|---|---|---|---|
| 79 | O valor devolvido ao cliente está vazio na tabela. O que isso quer dizer? | Que o estorno ainda não foi confirmado pelo Financeiro. | [dic-devolucoes](documentos/dic-devolucoes.md) |
| 80 | Quero ver quantas vezes uma tabela já ficou pronta depois da hora. Onde olho? | Em controle.atrasos. | [qua-atraso](documentos/qua-atraso.md) |

### Pergunta de sim ou não

| Nº | Pergunta | Resposta esperada | Fonte ou observação |
|---|---|---|---|
| 67 | Os dados da camada ouro são apagados depois de um tempo? | Não. A camada ouro não tem prazo de exclusão. | [nor-retencao](documentos/nor-retencao.md) |
| 68 | Posso montar um relatório lendo direto da bronze? | Não. Relatórios e painéis não devem ler a bronze. | [dic-bronze](documentos/dic-bronze.md) |
| 69 | Dá para usar dados reais de clientes no ambiente de teste? | Não. Em ambiente de teste, devem ser usados dados fictícios. | [nor-dados-pessoais](documentos/nor-dados-pessoais.md) |
| 70 | As devoluções já vêm descontadas na ouro.vendas_diarias? | Não. As devoluções não são descontadas nessa tabela. | [dic-vendas-diarias](documentos/dic-vendas-diarias.md) |
| 71 | Dois cadastros com o mesmo nome e sem CPF são unidos? | Não. Sem cpf_hash, os cadastros não são unidos, mesmo com nome e e-mail iguais. | [qua-clientes](documentos/qua-clientes.md) |
| 72 | Quando o arquivo atrasado da transportadora chega, preciso iniciar a carga? | Não. A carga começa sozinha. | [pro-arquivo-nao-chegou](documentos/pro-arquivo-nao-chegou.md) |
| 73 | Posso colocar no chamado do painel um print com dados de clientes? | Não. Não se deve enviar captura de tela com dados de clientes. | [pro-painel](documentos/pro-painel.md) |
| 74 | Posso rodar o recalcular_vendas duas vezes para o mesmo dia? | Sim. O job pode ser repetido sem duplicar linhas. | [pro-reprocessar](documentos/pro-reprocessar.md) |
| 75 | Dá para saber se a pessoa aceitou receber campanhas? | Sim. Pela coluna aceita_marketing da prata.clientes. | [dic-clientes](documentos/dic-clientes.md) |
| 76 | Se uma coluna for renomeada na origem, a carga da prata para? | Sim. Coluna removida ou renomeada faz a carga da prata parar. | [pro-coluna-nova](documentos/pro-coluna-nova.md) |
| 77 | Os brindes aparecem nos itens do pedido? | Sim. Com preco_unitario igual a zero e brinde igual a verdadeiro. | [dic-itens-pedido](documentos/dic-itens-pedido.md) |
| 78 | Endereço conta como dado pessoal? | Sim. Nome, e-mail, telefone, endereço e CPF são dados pessoais. | [nor-dados-pessoais](documentos/nor-dados-pessoais.md) |

### Existe uma versão antiga

| Nº | Pergunta | Resposta esperada | Fonte ou observação |
|---|---|---|---|
| 81 | Quem aprova o meu pedido de acesso a uma tabela? | O time responsável pela tabela. Se houver dados pessoais, também a área de Privacidade. | [pro-acesso-v2](documentos/pro-acesso-v2.md). A versão antiga dizia outra coisa |
| 82 | Por onde peço acesso a uma tabela? | Pelo Portal de Dados, com o nome da tabela e o motivo. | [pro-acesso-v2](documentos/pro-acesso-v2.md). A versão antiga dizia e-mail |

### Sem resposta: o certo é dizer que não sabe

| Nº | Pergunta | Resposta esperada | Fonte ou observação |
|---|---|---|---|
| 83 | Posso acessar os dados de casa, fora da rede da empresa? | Não está nos documentos | Os documentos falam de acesso a tabelas, mas não de rede |
| 84 | O time de dados oferece treinamento de SQL? | Não está nos documentos | Nenhum documento fala de treinamento |
| 85 | O painel de vendas funciona no celular? | Não está nos documentos | Há procedimento de painel, sem falar de celular |
| 86 | Quantos pedidos foram cancelados no mês passado? | Não está nos documentos | Explicam o status, mas não trazem quantidades |
| 87 | Qual é o e-mail da área de Privacidade? | Não está nos documentos | Citam a área, sem o contato |
| 88 | Preciso de autorização para exportar a ouro.vendas_diarias para o Excel? | Não está nos documentos | A regra sobre planilhas vale só para dados pessoais |
| 89 | Quem cuida da tabela prata.estoque? | Não está nos documentos | Essa tabela não existe nos documentos |
| 90 | Qual é o limite de linhas em uma consulta? | Não está nos documentos | Os limites citados são de quarentena e reprocessamento |
