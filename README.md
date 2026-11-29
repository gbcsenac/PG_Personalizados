# PG_Personalizados

**Sistema de gerenciamento de produtos personalizados**

## 1. Apresentação

O PG_Personalizados é um sistema desenvolvido em Python para gerenciar clientes, produtos personalizados, estoque e encomendas.

Utiliza PostgreSQL para armazenamento dos dados e Tkinter para a interface gráfica, com organização modular entre regras de negócio, acesso aos dados e apresentação.

## 2. Objetivo

Desenvolver uma aplicação que facilite o gerenciamento de produtos personalizados, garantindo a organização das informações, o controle de estoque e a integridade dos dados.

O sistema busca:

- Gerenciar clientes e produtos.
- Controlar o estoque de camisetas e canecas.
- Registrar e acompanhar encomendas.
- Relacionar clientes, produtos e itens das encomendas.
- Impedir encomendas com quantidades superiores ao estoque disponível.
- Garantir a confiabilidade das operações por meio de testes automatizados.

## 3. Funcionalidades

**Clientes**

- Cadastro, consulta, atualização e exclusão.

**Produtos**

- Cadastro de camisetas e canecas.
- Registro de preços.
- Controle de quantidade disponível.
- Gerenciamento dos produtos.

**Encomendas**

- Registro de encomendas e identificação dos clientes.
- Gerenciamento dos itens.
- Controle de quantidades e disponibilidade em estoque.

**Interface gráfica**

- Janela principal com abas de Clientes, Produtos e Encomendas.
- Formulários para entrada e gerenciamento de informações.

## 4. Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python | Linguagem de programação |
| PostgreSQL | Banco de dados |
| Tkinter | Interface gráfica |
| Psycopg2 | Conexão com PostgreSQL |
| Peewee | Mapeamento objeto-relacional |
| Pytest | Testes automatizados |
| MagicMock | Simulação de dependências |
| python-dotenv | Variáveis de ambiente |
| Git e GitHub | Controle de versão e hospedagem |
| VS Code | Ambiente de desenvolvimento |

## 5. Estrutura do projeto

O projeto está dividido em módulos para organizar a aplicação, os dados, as regras de negócio, a interface, os testes e a documentação.

```text
PG_Personalizados/
│
├── README.md
├── main.py
├── conexao.py
├── regras.py
├── cliente.py
├── crud_produto.py
├── encomenda.py
├── item_encomenda.py
│
├── dados/
│   ├── __init__.py
│   ├── dados.py
│   └── dados_peewee.py
│
├── banco/
│   ├── criar_tabelas.sql
│   └── diagrama_banco_dados.md
│
├── docs/
│   ├── PLANO.md
│   └── RECUPERACAO.md
│
├── tests/
│   ├── conftest.py
│   ├── test_regras.py
│   ├── test_dados.py
│   ├── test_regras_encomenda.py
│   ├── test_produto.py
│   ├── test_encomenda.py
│   └── ...
│
└── interface/
    ├── __init__.py
    ├── janela.py
    ├── menu.py
    ├── aba_clientes.py
    ├── aba_produtos.py
    ├── aba_encomendas.py
    ├── Intens_encomenda.py
    └── estilo.py
```

## 6. Instalação e configuração

**Pré-requisitos:**

- Python.
- PostgreSQL.
- Git.
- VS Code (recomendado).

**Clonar o repositório:**

```bash
git clone https://github.com/gbcsenac/PG_Personalizados.git
cd PG_Personalizados
```

**Criar e ativar o ambiente virtual:**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Instalar as dependências:**

```bash
pip install -r requirements.txt
```

**Configurar o ambiente:**

Criar o arquivo `.env` na raiz do projeto, utilizando `.env.exemplo` como referência.

Criar os bancos PostgreSQL:

- `pavane_greyce`
- `pavane_greyce_teste`

Executar os scripts SQL disponíveis na pasta `banco/`, conforme a configuração do ambiente.

## 7. Como executar o sistema

Com o ambiente configurado, executar na raiz do projeto:

```bash
python main.py
```

O comando inicia a janela principal do PG_Personalizados.

## 8. Plano e estratégia de testes

Os testes verificam as regras de negócio, as operações CRUD e a integração com PostgreSQL.

**O que será testado:**

- Classes Cliente, Produto, Encomenda e ItemEncomenda.
- Cadastro, consulta, atualização e exclusão.
- Validação de dados e regras de estoque.
- Integridade dos relacionamentos e integração com PostgreSQL.

**O que fica de fora nesta etapa:**

Os testes automatizados da interface gráfica, navegação entre abas, usabilidade, testes completos de sistema, desempenho e segurança avançada ainda não foram contemplados.

**Níveis de teste:**

- Unidade.
- Unidade com dublês (`MagicMock`).
- Integração com PostgreSQL.
- Testes de sistema e exploratórios previstos para etapas posteriores.

**Dados e ambiente:**

Os testes de integração utilizam o banco exclusivo `pavane_greyce_teste`. Os dados devem ser preparados e limpos entre as execuções, por meio de transações com `rollback` ou exclusão controlada dos registros.

**Critérios de aprovação:**

- Aceitar dados válidos e rejeitar dados inválidos.
- Executar corretamente as operações CRUD.
- Respeitar as regras de negócio.
- Preservar a integridade dos dados e relacionamentos.

**Responsável e momento:**

A própria desenvolvedora executa os testes com Python, Pytest, VS Code, PostgreSQL e MagicMock, durante o desenvolvimento, após implementações, alterações e correções.

Os testes de unidade de Produto e Encomenda e os testes de integração já iniciados fazem parte da evolução da validação do sistema.

## 9. Como executar os testes

**Executar todos os testes:**

```bash
python -m pytest -v
```

**Testar produtos:**

```bash
python -m pytest tests/test_produto.py -v
```

**Testar encomendas:**

```bash
python -m pytest tests/test_encomenda.py -v
```

**Legenda dos resultados:**

| Resultado | Significado |
|---|---|
| PASSED | Teste aprovado |
| FAILED | Teste falhou |
| ERROR | Erro durante a execução |
| SKIPPED | Teste ignorado |

## 10. Interface gráfica

A interface foi desenvolvida com Tkinter e organizada na pasta `interface/`.

**Principais arquivos:**

- `janela.py`: janela principal.
- `menu.py`: menu e navegação.
- `aba_clientes.py`: cadastro de clientes.
- `aba_produtos.py`: cadastro de produtos.
- `aba_encomendas.py`: gerenciamento de encomendas.
- `Intens_encomenda.py`: módulo relacionado aos itens das encomendas.
- `estilo.py`: organização visual.

A interface permite navegar entre as abas de Clientes, Produtos e Encomendas, utilizando formulários para interagir com o sistema.

A conexão com o PostgreSQL é disponibilizada pela aplicação principal (`main.py`), permitindo a integração entre a interface, as regras de negócio e os módulos de dados.

As próximas melhorias incluem a padronização visual, o aprimoramento dos formulários e os testes automatizados da interface.

## Considerações finais

O PG_Personalizados está sendo desenvolvido de forma incremental, buscando organização, modularidade, integridade dos dados e confiabilidade.

O projeto reúne conhecimentos de Python, PostgreSQL, CRUD, testes automatizados, Git, GitHub e desenvolvimento de interfaces gráficas, com o objetivo de construir um sistema funcional para o gerenciamento de produtos personalizados, clientes, estoque e encomendas.