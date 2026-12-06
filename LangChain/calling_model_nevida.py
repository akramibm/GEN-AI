from dotenv import load_dotenv
load_dotenv() #load environment variables from .env file

from langchain.chat_models import init_chat_model

model = init_chat_model (
    "thinkingmachines/inkling-2-small",
    model_provider="nvidia"
)

response=model.invoke("explain GCP in 2 lines")
#print(response)
print(response.content)