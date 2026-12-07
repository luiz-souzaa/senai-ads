**Alterações:**



Antes, possuía apenas as entidades: 

* Cliente
* Pedido
* Item\_Pedido
* Produto
* Funcionário



Agora, possui as entidades:

* Endereco\_Cliente
* Contato\_Cliente
* Pedido
* Item\_Pedido
* Produto
* Característica\_Produto
* Funcionário
* Dados
* Enderecos



Quanto às variáveis que as entidades do banco de dados irá aportar, as mudanças se concentraram em:



* As entidades Cliente e Funcionario tiveram a quantidade de informações reduzidas, agora as informações pessoais e de endereço serão armazenadas nas tabelas Dados e Enderecos de forma a unir ambas, diminuindo a necessidade de tabelas separadas para guardar os dados de cada uma das entidades.
* A entidade produto teve a quantidade de informações reduzidas, agora as características do produto serão armazenadas na tabela Caracterisitica\_Produto.
* A entidade Item\_Pedido teve uma nova variável adicionada: quant\_Produto.

