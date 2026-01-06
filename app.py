from dotenv import load_dotenv
import os

# Load .env before anything else
load_dotenv()

if not os.getenv("OPENAI_API_KEY"):
    raise RuntimeError("OPENAI_API_KEY is not set in .env file")

from pipeline import pipeline
import json
from langchain_core.documents import Document
import numpy as np

def to_json_safe(obj):
    if isinstance(obj, Document):
        return obj.page_content

    if isinstance(obj, np.generic):  # catches float32, int64, etc.
        return obj.item()

    if isinstance(obj, list):
        return [to_json_safe(o) for o in obj]

    if isinstance(obj, dict):
        return {k: to_json_safe(v) for k, v in obj.items()}

    return obj

if __name__ == "__main__":
    result = pipeline.invoke({
        "pdf_path": "60_day_genai_plan.pdf",
        "site_url": "https://codebasics.io"
    })

    safe_result = to_json_safe(result)
    print(json.dumps(safe_result, indent=2))

