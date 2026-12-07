import gradio as gr
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

load_dotenv()  # loads GEMINI_API_KEY from your .env file

# Initialize the model once at startup instead of on every message
model = init_chat_model(
      "gemini-3.5-flash",
        model_provider="google-genai"
)

SYSTEM_PROMPT = (
    "You are a Expert in all field. "
    "Please provide responses in 100 words or less."
)

def chat_fn(message, history):
    messages = [SystemMessage(content=SYSTEM_PROMPT)]

    # Include conversation history (Gradio messages format)
    for turn in history:
        if isinstance(turn, dict):
            role = turn.get("role")
            content = turn.get("content", "")
            if role == "user":
                messages.append(HumanMessage(content=content))
            elif role == "assistant":
                messages.append(AIMessage(content=content))

    messages.append(HumanMessage(content=message))
    response = model.invoke(messages)
    return response.content

if __name__ == "__main__":
    gr.ChatInterface(
        fn=chat_fn,
        title="This is my chatGPT UI",
        description="This is a simple chat interface built with Gradio and Gemini API.",
    ).launch(server_name="0.0.0.0", server_port=7860, share=True)