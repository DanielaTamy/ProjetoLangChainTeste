# pipeline/pdf_reader.py
from pypdf import PdfReader
from collections import Counter
import re

KEYWORDS = [
    "fornecedor", "fabricante", "manufacturer",
    "modelo", "model",
    "equipamento", "machine", "supplier", "brand"
]

MAX_PAGES_TO_RETURN = 8   # enviar até 8 páginas mais relevantes
MAX_CHARS = 14000         # limite total de chars para enviar ao LLM


def score_text(text):
    t = text.lower()
    score = 0
    for k in KEYWORDS:
        score += t.count(k)
    # pequenos ajustes: presença de "modelo" ou "model" vale mais
    if "modelo" in t or "model" in t:
        score += 2
    return score


def find_relevant_pages(pdf_path):
    reader = PdfReader(pdf_path)
    pages = []
    for idx, page in enumerate(reader.pages):
        try:
            text = page.extract_text() or ""
        except Exception:
            text = ""
        # normalize whitespace
        text = re.sub(r"\s+", " ", text).strip()
        pages.append({"page": idx + 1, "text": text, "score": score_text(text)})

    # sort by score desc, then by page asc
    pages_sorted = sorted(pages, key=lambda x: (-x["score"], x["page"]))

    # if all scores zero, fallback: take first 3 pages
    if pages_sorted and pages_sorted[0]["score"] == 0:
        fallback = [p for p in pages[: min(3, len(pages))]]
        selected = fallback
    else:
        selected = pages_sorted[: min(MAX_PAGES_TO_RETURN, len(pages_sorted))]

    # Build combined_text limited by MAX_CHARS
    combined = []
    total = 0
    for p in selected:
        chunk = f"[Página {p['page']}]\n{p['text']}\n\n"
        if total + len(chunk) > MAX_CHARS:
            break
        combined.append(chunk)
        total += len(chunk)

    return "".join(combined), [p["page"] for p in selected]

def extract_relevant_text(pdf_path):
    combined_text, pages = find_relevant_pages(pdf_path)
    return combined_text
