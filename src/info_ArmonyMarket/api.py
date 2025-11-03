from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from .chatbot import ChatBot

# 1️⃣ Crea l'app
app = FastAPI(title="ArmonyMarket ChatBot API")

# 2️⃣ Abilita CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In sviluppo, permette tutte le origini
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 3️⃣ Pydantic models
class ChatRequest(BaseModel):
    prompt: str
    session_id: str | None = None
    context: str | None = None
    system_instruction: str | None = None

class ChatResponse(BaseModel):
    response: str
    session_id: str

# 4️⃣ Singleton ChatBot
def get_bot() -> ChatBot:
    if not hasattr(app.state, "bot"):
        app.state.bot = ChatBot()
    return app.state.bot

# 5️⃣ Endpoint POST corretto
@app.post("/chatbot/message", response_model=ChatResponse)
def chat_endpoint(req: ChatRequest):
    try:
        bot = get_bot()
        result = bot.chat(req.prompt, req.session_id, context=req.context, system_instruction=req.system_instruction)
        return ChatResponse(response=result["response"], session_id=result["session_id"])
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))
