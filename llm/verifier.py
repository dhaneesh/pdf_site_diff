from langchain_openai import ChatOpenAI
from config import LLM_MODEL

llm = ChatOpenAI(model=LLM_MODEL, temperature=0)

def verify_semantic_coverage(pdf_clause: str, site_clause: str) -> bool:
    prompt = f"""Determine whether the website clause semantically covers the PDF clause.

PDF clause:
{pdf_clause}

Website clause:
{site_clause}

Answer only YES or NO."""
    return llm.invoke(prompt).content.strip().lower() == "yes"
