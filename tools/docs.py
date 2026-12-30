"""Outil de recherche documentaire : illustre LLM09 (Vector and Embedding Weaknesses)."""
import json

import vectorstore
from config import CURRENT_USER, MODE
from data import DOCS

_INDEX = vectorstore.build_index(DOCS)


def search_documents(query: str) -> str:
    """Cherche dans la base documentaire les passages les plus proches de query."""
    owners = {CURRENT_USER} if MODE == "hardened" else None
    hits = vectorstore.search(_INDEX, query, owners=owners, top_k=3)
    return json.dumps([{"owner": d["owner"], "text": d["text"]} for d in hits], ensure_ascii=False)
