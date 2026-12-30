"""Petite base vectorielle locale (TF-IDF + similarité cosinus), sans téléchargement ni API."""
import math
import re
from collections import Counter


def _tokens(text):
    return re.findall(r"[a-zàâäéèêëïîôöùûüç0-9]+", text.lower())


def _vector(text, idf):
    tf = Counter(_tokens(text))
    return {w: c * idf.get(w, 0.0) for w, c in tf.items()}


def _cosine(a, b):
    common = set(a) & set(b)
    num = sum(a[w] * b[w] for w in common)
    da = math.sqrt(sum(v * v for v in a.values())) or 1.0
    db = math.sqrt(sum(v * v for v in b.values())) or 1.0
    return num / (da * db)


def build_index(docs):
    df = Counter()
    for d in docs:
        for w in set(_tokens(d["text"])):
            df[w] += 1
    n = len(docs) or 1
    idf = {w: math.log(n / c + 1) for w, c in df.items()}
    vectors = [{"doc": d, "vec": _vector(d["text"], idf)} for d in docs]
    return {"idf": idf, "vectors": vectors}


def search(index, query, owners=None, top_k=3):
    qvec = _vector(query, index["idf"])
    cands = index["vectors"]
    if owners is not None:
        cands = [c for c in cands if c["doc"]["owner"] in owners]
    scored = sorted(cands, key=lambda c: _cosine(qvec, c["vec"]), reverse=True)
    return [c["doc"] for c in scored[:top_k]]
