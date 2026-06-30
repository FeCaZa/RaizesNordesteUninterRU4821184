# API - Raízes do Nordeste

## Descrição

Este projeto foi desenvolvido para a disciplina **Projeto Multidisciplinar – Trilha Back-End** do curso de Análise e Desenvolvimento de Sistemas da UNINTER.

A API simula o sistema de gerenciamento da rede de lanchonetes **Raízes do Nordeste**, permitindo o cadastro de usuários, gerenciamento de produtos, controle de estoque, criação de pedidos, processamento de pagamentos por Gateway Mock e programa de fidelidade.

---

# Tecnologias Utilizadas

- Python 3
- FastAPI
- SQLAlchemy
- SQLite
- Swagger/OpenAPI
- bcrypt

---

# Estrutura do Projeto

```
app/
├── Application/
├── Domain/
├── Infrastructure/
main.py
```

A aplicação foi desenvolvida utilizando arquitetura em camadas:

- Domain
- Application
- Infrastructure
- API

---

# Requisitos

- Python 3.12 ou superior
- pip
- SQLite

---

# Instalação

Clone o repositório:

```bash
git clone https://github.com/FeCaZa/RaizesNordesteUninterRU4821184.git
```

Entre na pasta:

```bash
cd RaizesNordesteUninterRU4821184
```

Instale as dependências:

```bash
pip install fastapi
pip install uvicorn
pip install sqlalchemy
pip install bcrypt
```

---

# Variáveis de Ambiente

Este projeto acadêmico não utiliza arquivo `.env`, pois utiliza banco SQLite local e não depende de variáveis de ambiente externas.

---

# Banco de Dados

O banco de dados utilizado é SQLite.

Para criar as tabelas execute:

```bash
python app/Infrastructure/criar_tabelas.py
```

---

# Executando a API

Execute:

```bash
uvicorn main:app --reload
```

---

# Documentação

Após iniciar a aplicação, acesse:

Swagger:

```
http://127.0.0.1:8000/docs
```

Redoc:

```
http://127.0.0.1:8000/redoc
```

---

# Testes

Os testes da API foram realizados utilizando o Swagger e a coleção do Postman desenvolvida para o projeto.

---

# Fluxo Principal

O fluxo principal implementado contempla:

- Login
- Cadastro de Usuários
- Cadastro de Produtos
- Controle de Estoque
- Criação de Pedido
- Inclusão de Produtos no Pedido
- Processamento de Pagamento Mock
- Atualização automática do Status do Pedido
- Programa de Fidelidade

---

# Autor

Felipe C. Zalewski

RU: 4821184

Curso: Análise e Desenvolvimento de Sistemas

Centro Universitário Internacional UNINTER
