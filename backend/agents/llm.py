from langchain_ollama import ChatOllama
from backend.config import settings


def get_llm(temperature: float = 0.7) -> ChatOllama:
    return ChatOllama(
        model=settings.ollama_model,
        base_url=settings.ollama_base_url,
        temperature=temperature,
    )
