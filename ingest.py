from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
import os

DATA_PATH = "knowledge_base"
DB_PATH = "chroma_db"

def load_documents():
    docs = []
    for root, _, files in os.walk(DATA_PATH):
        for file in files:
            if file.endswith((".md", ".java")):
                loader = TextLoader(os.path.join(root, file))
                docs.extend(loader.load())
    return docs

documents = load_documents()

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)
chunks = splitter.split_documents(documents)

embeddings = HuggingFaceEmbeddings(
    model_name="BAAI/bge-small-en-v1.5"
)

db = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory=DB_PATH
)

db.persist()
print("✅ Knowledge base indexed successfully")
