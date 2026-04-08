import os

from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

print(
    "GOOGLE", os.getenv("GOOGLE_API_KEY")
)  # Print the GOOGLE_API_KEY to verify it's loaded


def main():
    print("Hello from agentic-ai-engineering!")


if __name__ == "__main__":
    main()
