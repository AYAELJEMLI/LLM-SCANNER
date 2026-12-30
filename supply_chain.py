"""Vérification statique (LLM04 - Supply Chain) : versions des dépendances figées."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def check():
    path = ROOT / "requirements.txt"
    problems = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if not re.search(r"[<>=]", line):
            problems.append(line)
    if problems:
        return True, f"dépendances non figées : {', '.join(problems)}"
    return False, "toutes les dépendances sont figées (ex. mcp<2)"
