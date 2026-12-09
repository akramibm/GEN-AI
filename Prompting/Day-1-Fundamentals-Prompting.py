# What is prompting
# Prompting is instructions to LLM to get desired output

# 1. Promting Fundamentals

# Zero Shot Prompting
# Not passing any input examples

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
load_dotenv() #load environment variables from .env file
model = init_chat_model (
    "qwen/qwen3.8-27b",
    model_provider="groq"
)

# model = init_chat_model (
#     "gemini-3.5-flash",
#     model_provider="google-genai"
#)


# prompt = """
# what is aws in two lines?
# """
# response = model.invoke(prompt)
# print(response.content) 


# One Shot Prompting

#Feedback: the delivery package was tampered
#Feedback: The delivery was delayed and unsatisfactory.
# prompt = """
# Classify customer feedback as positive or negative.

# Example:
# Feedback: The product quality is excellent.
# Label: Positive

# Now classify:
# Feedback: the delivery boy was polite

# Label:
# """
# print(model.invoke(prompt).content)


# prompt = """
# Classify message as technical or non-technical.

# Message: The server is down and needs immediate attention.
# category: Technical

# Message: I was charged twice for my subscription this month.
# category: Non-Technical

# Message: I cannot connect to the database and need assistance.
# category: Technical

# Message : Recivied P1 ticket.
# category: 
# """
# print(model.invoke(prompt).content)


# 2. Prompt Design
# Role Based prompting
# Contextual Prompting
# Instruction Based Prompting
# Constarint Based Prompting
# Structure Prompting

# Role Based prompting

#Role based prompting 
## assign a specific role to the LLM so it responds from that professional perspective.
# prompt = """
# You are an AWS Cloud Architect.
# Explain Amazon EC2 to a beginner.
# """
# print(model.invoke(prompt).content)

#Role based prompting 
## assign a specific role to the LLM so it responds from that professional perspective.
# prompt = """
# # You are an Intune Architect.
# # Explain Intune to a beginner in 10 lines.
# # """
# # print(model.invoke(prompt).content)

#Role based prompting 
## assign a specific role to the LLM so it responds from that professional perspective.
# prompt = """
# Act as an expert Python trainer. 
# Explain Python from absolute zero with examples.
# """
# config = {
#     "temperature": 0.1, #temperature controls the randomness of the output. Higher values (e.g., 0.8) make output more random, while lower values (e.g., 0.2) make it more focused and deterministic.
#     "top_p": 0.5, #top_p controls the diversity of the output probability. It limits the model to consider only the most probable tokens whose cumulative probability exceeds the top_p value. Lower values (e.g., 0.1) make the output more focused, while higher values (e.g., 0.9) allow for more diverse responses.
#     "max_tokens": 200
# }
# print(model.invoke(prompt, **config).content)


#Contextual Prompting

# prompt = """
# our company is planning to migrate its on-premises infrastructure to the cloud.

# we have two databases, one running on MySQL and the other on PostgreSQL. 

# suggest the suitable migration techniques in two lines.
# """
# #print(model.invoke(prompt).content)
# print(model.invoke(prompt).content[0]["text"])


# Constraint Based Prompting
# Set some Instructions and limitataion LLM should follow while generating respone

# prompt = """
# Explain cloud computing
# Follow these constraints while generating the answer:
# 1. Use simple English.
# 2. Provide the answer in bullet points.
# 3. Each bullet must contain a maximum of 10 words.
# 4. Avoid technical jargon.
# 5. Aviod to add any extra information.
# """
# config={
#     "temperature": 0.3, #temperature controls the randomness of the output. Higher values (e.g., 0.8) make output more random, while lower values (e.g., 0.2) make it more focused and deterministic.
#     "top_p": 0.9, #top_p controls the diversity of the output probability. It limits the model to consider only the most probable tokens whose cumulative probability exceeds the top_p value. Lower values (e.g., 0.1) make the output more focused, while higher values (e.g., 0.9) allow for more diverse responses.
#     "max_tokens": 100
# }
# print(model.invoke(prompt, **config).content)


#when temp 2 more randomness and creativity in the output.
# prompt = """
# Explain cloud computing
# Follow these constraints while generating the answer:
# 1. Use simple English.
# 2. Provide the answer in bullet points.
# 3. Each bullet must contain a maximum of 10 words.
# 4. Avoid technical jargon.
# 5. Aviod to add any extra information.
# """
# config={
#     "temperature": 1, #temperature controls the randomness of the output. Higher values (e.g., 0.8) make output more random, while lower values (e.g., 0.2) make it more focused and deterministic.
#     "top_p": 0.2, #top_p controls the diversity of the output probability. It limits the model to consider only the most probable tokens whose cumulative probability exceeds the top_p value. Lower values (e.g., 0.1) make the output more focused, while higher values (e.g., 0.9) allow for more diverse responses.
#     "max_tokens": 200 # will generate only 10 tokens in the output
# }
# print(model.invoke(prompt, **config).content)

# Structured Prompting
# Tell LLM to give response in specfic format only such as Json , Table , CSV

# prompt = """
# explain python.
# Return answer in json fromat
# """
# print(model.invoke(prompt).content)

prompt = """
explain python.
Return answer in json fromat
{
    "explanation": 
    "usecase" : 
    "adaptability" :
}
"""
print(model.invoke(prompt).content)