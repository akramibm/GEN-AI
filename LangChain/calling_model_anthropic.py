#python -m pip install langchain-anthropic

from langchain.chat_models import init_chat_model

model = init_chat_model (
    "claude-sonnet-5.5",
    model_provider="anthropic"
)

response=model.invoke("explain Docker in 2 lines")
#print(response)
print(response.content)