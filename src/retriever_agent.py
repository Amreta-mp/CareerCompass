# src/retriever_agent.py
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings



def load_retriever(vs_path="vector_store/faiss_index", k=4):
    embeddings = OpenAIEmbeddings()
    store = FAISS.load_local(vs_path, embeddings, allow_dangerous_deserialization=True)

    retriever = store.as_retriever(search_type="similarity", search_kwargs={"k": k})
    return retriever
