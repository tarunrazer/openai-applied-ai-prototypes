import os
from dotenv import load_dotenv
from pathlib import Path

ENV_FILE = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(ENV_FILE)

print("OPENAI_API_KEY: ", os.getenv("OPENAI_API_KEY"))
print("OPENAI_API_BASE: ", os.getenv("OPENAI_API_BASE"))
print("OPENAI_API_VERSION: ", os.getenv("OPENAI_API_VERSION"))
print("OPENAI_API_MODEL: ", os.getenv("OPENAI_API_MODEL"))
print("OPENAI_API_MODEL_VERSION: ", os.getenv("OPENAI_API_MODEL_VERSION"))
print("OPENAI_API_MODEL_VERSION: ", os.getenv("OPENAI_API_MODEL_VERSION"))