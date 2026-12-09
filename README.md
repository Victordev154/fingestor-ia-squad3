# FinGestor IA — Squad 3

Assistente inteligente de gestão financeira, fluxo de caixa e acompanhamento do limite anual do MEI (R$ 81.000,00), desenvolvido em Python (FastAPI) com integração estruturada à API do Google Gemini (`gemini-2.5-flash`).

## Integrantes (Squad 3)
- Arthur Abrantes — Arquitetura & Back-end Python
- Antonio Melo — Engenharia de IA & Prompts
- Rafael Rios — Banco de Dados & Segurança
- Victor Holanda — Front-end & UX
- Luiz Filipe — Qualidade, Testes & DevOps
- Arthur Candido — Produto, Requisitos & Pitch

## Como executar localmente
1. Crie um ambiente virtual e instale as dependências:
   `pip install -r requirements.txt`
2. Copie `.env.example` para `.env` e preencha `GEMINI_API_KEY`.
3. Inicie a API:
   `uvicorn app.main:app --reload`

