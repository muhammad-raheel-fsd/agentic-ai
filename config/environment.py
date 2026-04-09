from dotenv import load_dotenv
import os

load_dotenv()  # Load environment variables from .env file


def get_env_variable(var_name):
    value = os.getenv(var_name)
    if value is None:
        raise ValueError(f"Environment variable '{var_name}' is not set.")
    return value
