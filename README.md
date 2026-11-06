# 📚 FindMyBook

**Encontre seu próximo livro pelo melhor preço!**

O FindMyBook é uma plataforma web desenvolvida para facilitar a busca e a comparação de preços de livros em diferentes lojas online. 
A proposta é ajudar leitores a encontrarem seus livros favoritos, comparando valores e informações em um único lugar, tornando a 
experiência de compra mais prática e econômica.

## 🎯 Objetivo do projeto

O objetivo do FindMyBook é oferecer uma solução que permita aos usuários pesquisar livros e comparar preços entre diferentes lojas virtuais, 
facilitando a identificação das melhores oportunidades de compra.

## ✨ Funcionalidades

- **Cadastro de usuários:** criação de contas para acessar a plataforma.
- **Login:** autenticação de usuários.
- **Busca de livros:** pesquisa por título.
- **Comparação de preços:** consulta de preços disponíveis em diferentes lojas.
- **Informações dos livros:** visualização de título, autor, preço e disponibilidade.
- **Lojas:** identificação das lojas que disponibilizam os livros e seus respectivos links de compra.

## 🛠️ Tecnologias utilizadas

O projeto utiliza as seguintes tecnologias:

| Tecnologia | Utilização |
|---|---|
| Python | Linguagem principal do projeto |
| Flask | Desenvolvimento da aplicação web |
| Flask-SQLAlchemy | Integração com o banco de dados |
| Flask-Login | Autenticação e gerenciamento de sessões |
| PostgreSQL | Banco de dados relacional |
| SQLAlchemy | Mapeamento objeto-relacional (ORM) |
| Requests | Comunicação com APIs externas |
| HTML5 | Estrutura das páginas |
| CSS3 | Estilização das interfaces |

## 📁 Estrutura do projeto

```text
FindMyBook/
│
├── controllers/
│   ├── livro_controller.py
│   └── login_controller.py
│
├── models/
│   └── usuarios_model.py
│
├── repositories/
│
├── services/
│
├── static/
│   ├── css/
│   ├── js/
│   └── imagens/
│
├── templates/
│
├── app.py
├── config.py
├── pyproject.toml
├── requiriments.txt
└── uv.lock
```

**Organização da aplicação:**

- `controllers/`: responsável por receber as requisições e controlar as funcionalidades.
- `models/`: contém as classes que representam as entidades do sistema.
- `repositories/`: responsável pelas operações de acesso e manipulação de dados.
- `services/`: concentra regras de negócio e integrações com serviços externos.
- `static/`: armazena arquivos estáticos, como CSS, JavaScript e imagens.
- `templates/`: contém as páginas HTML renderizadas pelo Flask.
- `app.py`: arquivo principal, responsável pela inicialização e configuração da aplicação.
- `config.py`: concentra as configurações do banco de dados.

## ⚙️ Como executar o projeto

### 1. Clone o repositório

```bash
git clone https://github.com/AndreynaM0/FindMyBook.git
```

### 2. Entre na pasta do projeto

```bash
cd FindMyBook
```

### 3. Crie um ambiente virtual

```bash
python -m venv .venv
```

### 4. Ative o ambiente virtual

**Windows:**

```bash
.venv\Scripts\activate
```

### 5. Instale as dependências

Utilizando o arquivo de dependências:

```bash
pip install -r requiriments.txt
```

### 6. Configure o banco de dados

É necessário ter o PostgreSQL instalado e em execução.

Crie um banco de dados chamado `findmybook` e configure os dados de conexão no arquivo `config.py`.

### 7. Execute a aplicação

```bash
python app.py
```

Após iniciar o servidor, acesse:

```text
http://127.0.0.1:5000/
```

## 🚀 Melhorias futuras

Algumas funcionalidades que podem ser implementadas para ampliar o projeto:

- Histórico de variação de preços dos livros.
- Alertas de redução de preços.
- Consulta de valores de frete.
- Identificação de cupons de desconto.
- Avaliação das lojas disponíveis.
- Lista de livros favoritos.

## 👩‍💻 Desenvolvedores

Projeto acadêmico desenvolvido como parte das atividades de desenvolvimento de software.

**Repositório:** [FindMyBook no GitHub](https://github.com/AndreynaM0/FindMyBook)

<p align="center">
  📖 <strong>FindMyBook — Seu próximo livro pelo melhor preço!</strong>
</p>
