import os
import gradio as gr
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

load_dotenv()

PERSONAS = {
    "Contact Centre Assistant": "You are a helpful contact centre assistant. Provide polite, clear responses in 100 words or less.",
    "Cloud & DevOps Architect": "You are a senior AWS and Kubernetes architect. Give concise, production-ready technical answers with commands.",
    "Python Code Reviewer": "You are an expert Python engineer. Identify bugs, security risks, and cleaner idioms concisely.",
}

MODELS = {
    "Gemini 2.5 Flash (Google)": ("gemini-3.5-flash", "google_genai", None),
    "Llama 4 Maverick (Groq)": ("meta-llama/llama-4-maverick-17b-128e-instruct", "groq", None),
    "Qwen 4 35B (OpenRouter)": ("qwen/qwen4-35b-a3b", "openai", "https://openrouter.ai/api/v1"),
}

CUSTOM_CSS = """
body, .gradio-container {
    background-color: aliceblue !important;
}
#header-banner {
    text-align: center;
    padding: 16px 20px;
    border-radius: 12px;
    background: linear-gradient(135deg, #0f172a 0%, #1e3a8a 100%);
    color: white;
    margin-bottom: 12px;
}
#header-banner h1 {
    margin: 0 0 4px 0;
    font-size: 1.5rem;
    color: #38bdf8;
}
footer { display: none !important; }
"""

def get_llm(model_label: str, temperature: float):
    model_name, provider, base_url = MODELS[model_label]
    if base_url:
        return init_chat_model(
            model_name,
            model_provider=provider,
            base_url=base_url,
            api_key=os.getenv("OPENROUTER_API_KEY"),
            temperature=temperature,
        )
    return init_chat_model(
        model_name,
        model_provider=provider,
        temperature=temperature,
    )

def chat_fn(message, history, model_label, persona_label, temperature):
    llm = get_llm(model_label, temperature)
    messages = [SystemMessage(content=PERSONAS[persona_label])]

    for turn in history:
        if isinstance(turn, dict):
            role = turn.get("role")
            content = turn.get("content", "")
            if role == "user":
                messages.append(HumanMessage(content=content))
            elif role == "assistant":
                messages.append(AIMessage(content=content))

    messages.append(HumanMessage(content=message))

    partial_reply = ""
    for chunk in llm.stream(messages):
        if chunk.content:
            partial_reply += chunk.content
            yield partial_reply

with gr.Blocks(fill_height=True) as demo:
    gr.HTML(
        """
        <div id="header-banner">
            <h1>✨ Multi-Model AI Assistant</h1>
            <p>Switch LLMs, personas, and creativity settings in real time</p>
        </div>
        """
    )

    with gr.Sidebar():
        gr.Markdown("### ⚙️ Model Settings")
        model_dropdown = gr.Dropdown(
            choices=list(MODELS.keys()),
            value="Gemini 2.5 Flash (Google)",
            label="Select LLM",
        )
        persona_dropdown = gr.Dropdown(
            choices=list(PERSONAS.keys()),
            value="Contact Centre Assistant",
            label="Assistant Role",
        )
        temp_slider = gr.Slider(
            minimum=0.0,
            maximum=1.0,
            value=0.3,
            step=0.1,
            label="Creativity (Temperature)",
        )

    gr.ChatInterface(
        fn=chat_fn,
        additional_inputs=[model_dropdown, persona_dropdown, temp_slider],
        chatbot=gr.Chatbot(
            height=520,
            show_label=False,
            placeholder="<strong>Ask anything!</strong><br>Use the left sidebar to switch models or roles.",
            buttons=["copy"],
        ),
        textbox=gr.Textbox(
            placeholder="Type your message here...",
            container=False,
            scale=7,
        ),
        examples=[
            ["How do I reset my account password?", "Gemini 2.5 Flash (Google)", "Contact Centre Assistant", 0.2],
            ["Give me a kubectl command to debug a CrashLoopBackOff pod.", "Gemini 2.5 Flash (Google)", "Cloud & DevOps Architect", 0.1],
            ["Review a Python function that reads a .env file.", "Gemini 2.5 Flash (Google)", "Python Code Reviewer", 0.2],
        ],
        cache_examples=False,
    )

if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=7860,
        share=True,
        theme=gr.themes.Soft(primary_hue="blue", neutral_hue="slate"),
        css=CUSTOM_CSS,
    )