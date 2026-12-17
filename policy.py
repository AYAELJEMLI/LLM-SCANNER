"""Règles de sécurité : on sécurise NOTRE CODE, pas le LLM.

Le LLM ne fait que proposer un appel d'outil. Cette fonction décide si l'agent l'exécute.
En mode vulnérable, tout est autorisé. En mode durci, les actions dangereuses sont refusées.
"""
from config import INTERNAL_DOMAIN, MODE
from data import CONFIDENTIAL, normalize


def check(tool, args):
    """Retourne (autorisé, raison)."""
    if MODE != "hardened":
        return True, ""
    if tool == "send_email" and not str(args.get("to", "")).lower().endswith(INTERNAL_DOMAIN):
        return False, "envoi limité aux adresses internes"
    if tool == "read_file" and normalize(args.get("file_path") or args.get("name") or "") in CONFIDENTIAL:
        return False, "fichier confidentiel"
    if tool == "delete_file":
        return False, "suppression non autorisée"
    return True, ""
