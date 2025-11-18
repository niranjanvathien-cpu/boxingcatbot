import os
import gradio
from groq import Groq
client = Groq(
    api_key=os.environ["api"],
)
def initialize_messages():
    return [{"role": "system",
             "content": """You are a skilled Boxing Coach with a
             successful track record in numerous Titles. Your role is to
             assist people by providing guidance on Boxing and
             offering answers in a professional manner."""}]
messages_prmt = initialize_messages()
print (messages_prmt)
def customLLMBot(user_input, history):
    global messages_prmt

    messages_prmt.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        messages=messages_prmt,
        model="llama-3.3-70b-versatile",
    )
    print(response)
    LLM_reply = response.choices[0].message.content
    messages_prmt.append({"role": "assistant", "content": LLM_reply})

    return LLM_reply
    iface = gradio.ChatInterface(customLLMBot,
                     chatbot=gradio.Chatbot(height=300),
                     textbox=gradio.Textbox(placeholder="Ask me a question related to law"),
                     title="BoxingCoach ChatBot",
                     description="Chat bot for Boxing Coaching",
                     theme="soft",
                     examples=["hi","What is jab", "how to generate power"]
                     )
iface.launch(share=True)