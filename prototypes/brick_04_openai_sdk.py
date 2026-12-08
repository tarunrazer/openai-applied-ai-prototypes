from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI()

response = client.responses.create(
    model="gpt-4o-mini",
    input="What is the capital of France?",
)

#print("Response: ", response.text)
print("output: ", response.output)