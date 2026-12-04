import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)

response = client.chat.completions.create(
    model="openrouter/auto",
    messages=[{"role": "user", "content": "Waht is AWS in 2 lines"}],
    #max_tokens=100,
)

print(response.choices[0].message.content)


from google import genai
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Get API key
api_key = os.getenv("GEMINI_API_KEY")

# Create client
client = genai.Client(api_key=api_key)

# Call Gemma model
response = client.models.generate_content(
    model="gemma-4-26b-a4b-it",
    contents="Explain Generative AI in 2 lines"
)

print(response.text)