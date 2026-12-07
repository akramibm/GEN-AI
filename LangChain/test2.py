import gradio as gr
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

load_dotenv()  # loads GEMINI_API_KEY from .env

model = init_chat_model(
    "gemini-3.5-flash",
     model_provider="google-genai")

SYSTEM_PROMPT = (
    "You are a helpful contact centre assistant. "
    "Please provide responses in 100 words or less."
)

# Custom CSS for a sleek, centered ChatGPT-style layout
CUSTOM_CSS = """
body, .gradio-container {
    background-color: aliceblue !important;
}
.gradio-container {
    max-width: 900px !important;
    margin: auto !important;
    padding-top: 20px !important;
}
#header-banner {
    text-align: center;
    padding: 18px 20px;
    border-radius: 14px;
    background: linear-gradient(135deg, navy 0%, royalblue 100%);
    color: white;
    margin-bottom: 12px;
}
footer {
    display: none !important;
}
"""

def chat_fn(message, history):
    messages = [SystemMessage(content=SYSTEM_PROMPT)]

    for turn in history:
        if isinstance(turn, dict):
            role = turn.get("role")
            content = turn.get("content", "")
            if role == "user":
                messages.append(HumanMessage(content=content))
            elif role == "assistant":
                messages.append(AIMessage(content=content))

    messages.append(HumanMessage(content=message))

    # Stream chunks smoothly so the UI types out the reply in real time
    partial_reply = ""
    for chunk in model.stream(messages):
        if chunk.content:
            partial_reply += chunk.content
            yield partial_reply

with gr.Blocks(fill_height=True) as demo:
    gr.HTML(
        """
        <div id="header-banner">
            <h1>✨ AI Support Assistant</h1>
            <p>Powered by Gemini 2.5 Flash • Fast, concise answers in 100 words or less</p>
        </div>
        """
    )

    gr.ChatInterface(
        fn=chat_fn,
        chatbot=gr.Chatbot(
            height=500,
            show_label=False,
            placeholder="<strong>How can I help you today?</strong><br>Ask a question or pick an example below.",
            buttons=["copy"],
        ),
        textbox=gr.Textbox(
            placeholder="Type your message here and press Enter...",
            container=False,
            scale=7,
        ),
        examples=[
            "How do I reset my account password?",
            "Explain cloud auto-scaling in 3 simple bullet points.",
            "Draft a polite follow-up email for a delayed order.",
            "What is the difference between Docker and Kubernetes?",
        ],
        cache_examples=False,
    )

if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=7860,
        share=True,
        theme=gr.themes.Soft(
            primary_hue="sky",
            neutral_hue="slate",
            font=gr.themes.GoogleFont("Inter"),
        ),
        css=CUSTOM_CSS,
    )