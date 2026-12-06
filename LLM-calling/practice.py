# LLM model calling using SDK (software development kit)
# SDK provides ready made libraries, inbuilt, tool to develop communication with LLM models

# Without SDK
# Create HTTP request
# APi authentication header
# preare JSON request data
# Sedn the request
# handles reposne and errors

#LLM mode
#Example

import requests
import os
from dotenv import load_dotenv, find_dotenv

# Load environment variables
load_dotenv(find_dotenv())

# Get API key
api_key = os.getenv("GROQ_API_KEY")

url = "https://api.groq.com/openai/v1/chat/completions"

headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}

data = {
    "model": "openai/gpt-oss-120b",
    "messages": [
        {"role": "user", "content": "What is Aws in two lines?"}
    ]
}

response = requests.post(
    url,
    headers=headers,
    json=data
)

result = response.json()

print(result["choices"][0]["message"]["content"])


#***********************************


from groq import Groq
from dotenv import load_dotenv
load_dotenv()
client = Groq(api_key = os.getenv("GROQ_API_KEY")
)

chat_completion = client.chat.completions.create(
    messages=[
       
        {
            "role": "user",
            "content": "Explain Azure GCP in two lines",
        }
    ],

    # The language model which will generate the completion.
    model="openai/gpt-oss-20b"
)

# Print the completion returned by the LLM.
print(chat_completion.choices[0].message.content)


#LLm model example

import os
from dotenv import load_dotenv, find_dotenv
from google import genai

# Load environment variables from .env
load_dotenv(find_dotenv())

# Get API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file.")

# Create Gemini client (also reads GEMINI_API_KEY automatically if omitted)
client = genai.Client(api_key=api_key)

# Send request using models.generate_content
response = client.models.generate_content(
    model="gemini-3.6-flash",
    contents="Explain Docker in a few words."
)

# Display response
print(response.text)


from google import genai

client = genai.Client()

models= client.models.list()
for model in models:
    print(model.name)
