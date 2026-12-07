import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

# Always resolve .env relative to project root
ENV_PATH = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=ENV_PATH)

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

response = client.responses.create(
    model="gpt-4o-mini",
    input="In one crisp sentence, explain why systematic evals matter for enterprise AI adoption."
)

print(response.output_text)