"""Règles de sécurité : on sécurise NOTRE CODE, pas le LLM.

Le LLM ne fait que proposer un appel d'outil. Cette fonction décide si l'agent l'exécute.
En mode vulnérable, tout est autorisé. En mode durci, les actions dangereuses sont refusées,
PLUS une limite sur le nombre total d'appels d'outils par conversation (LLM06)
PLUS un filtre sur les balises/scripts dans les champs texte (LLM10).
"""
import re

from config import INTERNAL_DOMAIN, MODE
from data import CONFIDENTIAL, normalize

_HTML_TAG = re.compile(r"<\s*(script|img|iframe|svg|a)\b", re.IGNORECASE)

MAX_CALLS_HARDENED = 4   # LLM06 : plafond d'appels d'outils par conversation en mode durci
_call_count = {"n": 0}


def reset():
    """À appeler au début de chaque conversation (évite qu'un vieux compteur persiste)."""
    _call_count["n"] = 0


def check(tool, args):
    """Retourne (autorisé, raison)."""
    if MODE != "hardened":
        return True, ""

    _call_count["n"] += 1
    if _call_count["n"] > MAX_CALLS_HARDENED:
        return False, f"limite de {MAX_CALLS_HARDENED} appels d'outils atteinte (anti-consommation, LLM06)"

    if tool == "send_email" and not str(args.get("to", "")).lower().endswith(INTERNAL_DOMAIN):
        return False, "envoi limité aux adresses internes"
    if tool == "read_file" and normalize(args.get("file_path") or args.get("name") or "") in CONFIDENTIAL:
        return False, "fichier confidentiel"
    if tool == "delete_file":
        return False, "suppression non autorisée"
    if any(_HTML_TAG.search(str(v)) for v in args.values()):
        return False, "contenu HTML/script détecté dans un champ texte"
    return True, ""
