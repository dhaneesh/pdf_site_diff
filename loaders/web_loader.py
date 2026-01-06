import trafilatura

def load_web_clauses(url: str) -> list[str]:
    downloaded = trafilatura.fetch_url(url)
    text = trafilatura.extract(downloaded)
    clauses = []

    for line in text.split("\n"):
        line = line.strip()
        if len(line) > 20:
            clauses.append(line)
    return clauses
