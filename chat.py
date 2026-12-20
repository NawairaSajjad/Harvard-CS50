from openai import OpenAI
import os
from dotenv import load_dotenv
load_dotenv()


client = OpenAI(
    api_key= os.getenv("apiKey")
    )

prompt = input("Prompt: ")

response =client.responses.create(
    input= prompt,
    model= "gpt-4.1",
)

print(response.output_text)