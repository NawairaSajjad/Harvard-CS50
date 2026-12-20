from openai import OpenAI
import os
from dotenv import load_dotenv
load_dotenv()
client = OpenAI(
    api_key= os.getenv("apiKey")
    )
response =client.responses.create(
    input= "In one sentence, what is cs50?",
    model= "gpt-4.1",
)

print(response.output_text)