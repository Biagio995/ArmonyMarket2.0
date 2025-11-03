ArmonyMarket ChatBot (Python service)
====================================

This small FastAPI service uses LangChain v1 + OpenAI to provide chat replies.

Environment
-----------
Create a `.env` file in the project root (or export environment variables) with the following keys:

- `OPENAI_API_KEY` - your OpenAI API key (required)
- `CHATBOT_API_URL` - URL where the FastAPI `/chat` endpoint will be reachable (used by the Laravel proxy). Default: `http://127.0.0.1:8000/chat`

There is a `.env.example` at the project root you can copy:

```bash
cp .env.example .env
# then edit .env and paste your OPENAI_API_KEY
```

Running the service
-------------------
Activate your python virtualenv and install dependencies (from pyproject.toml or using pip).

Start the server:

```bash
export OPENAI_API_KEY="sk-..."
uvicorn info_ArmonyMarket.api:app --reload
```

The service will automatically load `.env` if `python-dotenv` is installed (the FastAPI module attempts to load it).
