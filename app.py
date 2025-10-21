from langchain_classic.chains import ConversationChain
from langchain_classic.memory import ConversationBufferMemory
from transformers import pipeline
from langchain_community.llms import HuggingFacePipeline  # This is the Runnable wrapper

pipe = pipeline("text-generation", model="distilgpt2", max_new_tokens=50)
llm = HuggingFacePipeline(pipeline=pipe)  # wrapping

memory = ConversationBufferMemory()
chatbot = ConversationChain(llm=llm, memory=memory)  # pass wrapped llm, not pipe

def chat(input_text):
    return chatbot.run(input_text)

if __name__ == "__main__":
    import gradio as gr
    iface = gr.Interface(fn=chat,
    inputs=gr.Textbox(lines=2, label="Chat Input", scale=2),  # bigger input box
    outputs=gr.Textbox(lines=10, label="Chatbot Response", scale=2),  # bigger output box
    title="LangChain Chatbot")
    iface.launch(share=True)
