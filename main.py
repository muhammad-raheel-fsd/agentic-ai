import os

from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

print(
    "GOOGLE", os.getenv("GOOGLE_API_KEY")
)  # Print the GOOGLE_API_KEY to verify it's loaded


def main():
    from langchain_components.chat_llms.default_llm import get_default_llm

    llm = get_default_llm()
    llm.invoke("What is the capital of France?")
    print("Hello from agentic-ai-engineering!")


if __name__ == "__main__":
    main()
