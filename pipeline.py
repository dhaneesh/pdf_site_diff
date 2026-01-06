from langchain_core.runnables import RunnableLambda, RunnableParallel
from loaders.pdf_loader import load_pdf_clauses
from loaders.web_loader import load_web_clauses
from processing.normalize import normalize
from comparison.vector_store import build_site_vectorstore
from comparison.diff_engine import find_missing_clauses

load_inputs = RunnableParallel(
    pdf=lambda x: load_pdf_clauses(x["pdf_path"]),
    site=lambda x: load_web_clauses(x["site_url"])
)

normalize_inputs = RunnableLambda(
    lambda x: {
        "pdf": [normalize(c) for c in x["pdf"]],
        "site": [normalize(c) for c in x["site"]]
    }
)

build_vectors = RunnableLambda(
    lambda x: {
        "pdf": x["pdf"],
        "vectorstore": build_site_vectorstore(x["site"])
    }
)

diff_step = RunnableLambda(
    lambda x: find_missing_clauses(x["pdf"], x["vectorstore"])
)

pipeline = load_inputs | normalize_inputs | build_vectors | diff_step
