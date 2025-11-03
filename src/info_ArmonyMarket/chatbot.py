"""Simple chatbot wrapper using LangChain v1.0 and OpenAI.

This module exposes a ChatBot class with a `chat` method. It keeps a simple
in-memory session history per session_id. For production you should persist
conversation state (Redis, DB) and add rate limiting, auth, and input
sanitization.
"""
from typing import Dict, List, Optional
import os

from pydantic import BaseModel

# LangChain v1 imports
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage


class ChatBot:
    """A thin wrapper around LangChain OpenAI chat models.

    Contract:
    - Inputs: prompt (str), session_id (optional str)
    - Output: dict with keys: "response" (str), "session_id" (str)
    - Errors: raises RuntimeError if OPENAI_API_KEY not set or model error
    """

    def __init__(self, model_name: str = "gpt-4o-mini", temperature: float = 0.0):
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise RuntimeError("OPENAI_API_KEY environment variable is required")

        # Create the LangChain chat model. LangChain v1 expects OpenAIChat
        self.model = ChatOpenAI(model_name=model_name, temperature=temperature, openai_api_key=api_key)

        # in-memory session store: session_id -> list of messages
        self.sessions: Dict[str, List] = {}

        # optional system prompt
        self.system_prompt = (
            "You are ArmonyMarket assistant. Help users find products, categories, "
            "and provide helpful guidance. Keep answers concise and friendly."
        )

    def _init_session(self, session_id: str):
        if session_id not in self.sessions:
            self.sessions[session_id] = [SystemMessage(content=self.system_prompt)]

    def chat(self, prompt: str, session_id: Optional[str] = None, context: Optional[str] = None, system_instruction: Optional[str] = None) -> Dict[str, str]:
        """Send a user prompt and get a model response.

        Args:
            prompt: user text
            session_id: optional session id to continue conversation

        Returns:
            dict: {"response": ..., "session_id": ...}
        """
        if not prompt:
            raise ValueError("prompt must be a non-empty string")


        session_id = session_id or "default"
        self._init_session(session_id)

        # If a system_instruction or context is provided for this turn, append them
        # as system messages so the model uses them when generating the reply.
        if system_instruction:
            self.sessions[session_id].append(SystemMessage(content=system_instruction))
        if context:
            # provide the catalog/context as a system message
            self.sessions[session_id].append(SystemMessage(content=f"Catalog items:\n{context}"))

        # append human message
        self.sessions[session_id].append(HumanMessage(content=prompt))

        # call the model
        response = self.model.invoke(self.sessions[session_id])

        # LangChain returns an AIMessage-like object; extract text
        text = getattr(response, "content", str(response))

        # append AI message
        self.sessions[session_id].append(AIMessage(content=text))

        return {"response": text, "session_id": session_id}


if __name__ == "__main__":
    # quick local test
    bot = ChatBot(model_name="gpt-3.5-turbo", temperature=0.0)
    print(bot.chat("Ciao, cerca una camicia azzurra per uomo", session_id="test"))
