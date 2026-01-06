from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from config import EMBEDDING_MODEL

def build_site_vectorstore(site_clauses: list[str]):
    embeddings = OpenAIEmbeddings(model=EMBEDDING_MODEL)
    return FAISS.from_texts(site_clauses, embeddings)
