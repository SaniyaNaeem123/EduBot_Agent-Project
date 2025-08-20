# app.py

import os
import chainlit as cl
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate
from dotenv import load_dotenv

# ---------------------------
# 1. Load environment variables
# ---------------------------
load_dotenv()  # Loads from .env

os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")
llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash",)

# ---------------------------
# 2. Prompt Template
# ---------------------------
prompt = PromptTemplate(
    input_variables=["topic"],
    template="""
You are EduBot, a helpful AI tutor. Break down the topic "{topic}" into simple, clear explanations 10th grade student. Include 3 parts:

1. Easy Definition

2. Real-life Example

3. Summary in one line

Fact-check your response before answering.
"""
)

chain = LLMChain(llm=llm, prompt=prompt)

# ---------------------------
# 3. Chainlit App
# ---------------------------
@cl.on_message
async def handle_msg(message: cl.Message):
    topic = message.content.strip()
    response = chain.run({"topic": topic})
    await cl.Message(content=response).send()
