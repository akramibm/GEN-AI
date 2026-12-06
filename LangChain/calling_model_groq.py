# LangChain
# LC is open source fram work used to develope Generative AI applications by connecting LLM models
# LC helps to intercat API's and DB's etc.. Prompting and memory concepts
# init_chat_model
# by usbing init_chat_model() is function used to intialise diffferent LLM models using common method
# instaed of using different SDK'd we can simply use this framework to call maultipl LLM models
# Basic syntax

# from langchain.chat_models import init_chat_model 
# model = init_chat_model( 
#       "model-name" "model-provider" = "provdername",
#   )
# response = model.invoke("what is aws") 
# print(response)

### Installations ###
# %pip install langchain
# %pip install langchain-google-genai 
# %pip install langchain-openai
# %pip install langchain-groq 
#python -m pip install langchain-nvidia-ai-endpoints

#python -m pip list | grep langchain

from urllib import response

from dotenv import load_dotenv
load_dotenv()

from langchain.chat_models import init_chat_model

model = init_chat_model (
    "openai/gpt-oss-20b" ,
    model_provider="groq",
    )
response = model.invoke("explain AWS in 2 lines")
#print(response)
print(response.content)
