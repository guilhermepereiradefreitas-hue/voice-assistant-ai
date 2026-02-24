# Voice Assistant AI

Um assistente de voz modular alimentado pelos modelos da OpenAI.

## Estrutura
- `backend/`: Servidor FastAPI e serviços de IA.
- `frontend/`: Interface de usuário React + Vite.

## Configuração

### Backend
1. Vá para `backend/`.
2. Crie um ambiente virtual: `python -m venv venv`.
3. Ative-o: `venv\Scripts\activate`.
4. Instale as dependências: `pip install -r requirements.txt`.
5. Copie `.env.example` para `.env` e adicione sua chave de API da OpenAI.
6. Execute: `uvicorn app.main:app --reload`.

### Frontend
1. Vá para `frontend/`.
2. Execute `npm install`.
3. Execute `npm run dev`.

