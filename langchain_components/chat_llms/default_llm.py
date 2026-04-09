from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_ollama import ChatOllama
import os
from config.environment import get_env_variable

api_keys = {
    "google": get_env_variable("GOOGLE_API_KEY"),
}

# print("API_KEYS", api_keys)

llms = {
    "google": ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0.7,
        api_key=api_keys["google"],
    ),
    "ollama": ChatOllama(
        model="gemma3:4b",
        temperature=0,
    ),
}


def get_default_llm(provider="ollama"):
    return llms[provider]


__all__ = ["get_default_llm"]
