from dotenv import load_dotenv
import os

load_dotenv()

from langchain_groq import ChatGroq
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from prompts import SYSTEM_PROMPT

assert os.getenv("GROQ_API_KEY"), "GROQ_API_KEY not loaded!"

# 1️⃣ Groq LLM
llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0.2
)

# 2️⃣ Embeddings
embeddings = HuggingFaceEmbeddings(
    model_name="BAAI/bge-small-en-v1.5"
)

# 3️⃣ Vector DB
db = Chroma(
    persist_directory="chroma_db",
    embedding_function=embeddings
)

retriever = db.as_retriever(search_kwargs={"k": 3})

def run_agent(api_requirement: str):
    docs = retriever.invoke(api_requirement)  # ✅ FIXED
    context = "\n\n".join(doc.page_content for doc in docs)

    prompt = f"""
{SYSTEM_PROMPT}

Context:
{context}

API Requirement:
{api_requirement}
"""

    response = llm.invoke(prompt)
    return response.content
