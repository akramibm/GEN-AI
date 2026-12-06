
#python -m pip install langchain-openrouter


# init_chat_model in LangChain does not have a built-in model_provider="openrouter" 
# shortcut—it raises a ValueError for an unsupported provider. 
# Because OpenRouter uses an OpenAI-compatible API, 
# set model_provider="openai" and point base_url to [https://openrouter.ai/api/v1](https://openrouter.ai/api/v1) (using langchain-openai, which you already have installed).


import os
from dotenv import load_dotenv
load_dotenv()  # loads OPENROUTER_API_KEY from .env

from langchain.chat_models import init_chat_model

model = init_chat_model(
    "qwen/qwen4-35b-a3b",
    model_provider="openai",
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

response = model.invoke("explain kubernetes in 2 lines")
print(response.content)