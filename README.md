# 💳 Digital Wallet API

API RESTful de carteira digital e transferências financeiras desenvolvida com **Python**, **FastAPI**, **SQLAlchemy** e **PostgreSQL**, empacotada com **Docker** e hospedada na nuvem.

## 🔗 Teste ao Vivo (Documentação Interativa)
Acesse o Swagger UI para testar os endpoints em tempo real:
👉 **[Acessar API Online](https://onrender.com)**

*(Nota: Como a API está hospedada em plano gratuito, a primeira requisição pode levar cerca de 30 segundos para "acordar" o servidor).*

## 🚀 Funcionalidades
- **Criação de Contas (`POST /users/`):** Cadastro de usuários com validação de e-mail único e saldo inicial zerado.
- **Consulta de Saldo (`GET /users/{id}`):** Visualização dos dados e saldo atual da carteira.
- **Depósitos (`POST /deposit/`):** Adição de valores maiores que zero com registro automático no histórico.
- **Transferências Seguras (`POST /transfer/`):** Validação de saldo suficiente, bloqueio de transferência para a própria conta e atualização consistente entre remetente e destinatário.
- **Extrato Financeiro (`GET /users/{id}/transactions`):** Listagem de todas as movimentações (entradas e saídas) de um usuário.

## 🛠 Tecnologias Utilizadas
- **Linguagem:** Python 3.11
- **Framework Web:** FastAPI + Uvicorn
- **Banco de Dados & ORM:** PostgreSQL (Neon) + SQLAlchemy
- **Validação de Dados:** Pydantic
- **Infraestrutura & Deploy:** Docker, Docker Compose e Render
