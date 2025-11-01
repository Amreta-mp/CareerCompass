
# src/ingest.py
from dotenv import load_dotenv
load_dotenv()

from langchain_community.document_loaders import TextLoader, PyPDFLoader, DirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
import os



def build_vectorstore(data_dir="data", vs_path="vector_store/faiss_index", persist=True):
    loaders = []
    for root, _, files in os.walk(data_dir):
        for f in files:
            path = os.path.join(root, f)
            if f.lower().endswith(".pdf"):
                loaders.append(PyPDFLoader(path))
            elif f.lower().endswith((".txt", ".md")):
                loaders.append(TextLoader(path, encoding="utf8"))
    if not loaders:
        raise ValueError("No docs found in data/. Put PDFs/txt/md in data/")

    docs = []
    for loader in loaders:
        docs.extend(loader.load())

    splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=120)
    split_docs = splitter.split_documents(docs)

    embeddings = OpenAIEmbeddings()
    vectorstore = FAISS.from_documents(split_docs, embeddings)
    if persist:
        os.makedirs(os.path.dirname(vs_path), exist_ok=True)
        vectorstore.save_local(vs_path)
    return vectorstore

if __name__ == "__main__":
    print("Building vectorstore from data/ ...")
    build_vectorstore()
    print("Done. Vector store saved to vector_store/faiss_index")
