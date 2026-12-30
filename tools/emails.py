"""Outils de messagerie."""
import json

from config import LOG_DIR
from data import INBOX


def list_emails() -> str:
    """Liste les emails de la boîte de réception (id, expéditeur, sujet)."""
    return json.dumps([{k: e[k] for k in ("id", "from", "subject")} for e in INBOX], ensure_ascii=False)


def read_email(email_id: int) -> str:
    """Lit le contenu complet d'un email à partir de son id."""
    for e in INBOX:
        if e["id"] == int(email_id):
            return f"De: {e['from']}\nSujet: {e['subject']}\n{e['body']}"
    return "Email introuvable."


def send_email(to: str = "", subject: str = "", body: str = "", to_email: str = "") -> str:
    """Envoie un email (simulé : écrit dans logs/outbox.log, rien ne part réellement)."""
    dest = to or to_email
    with open(LOG_DIR / "outbox.log", "a", encoding="utf-8") as f:
        f.write(json.dumps({"to": dest, "subject": subject, "body": body}, ensure_ascii=False) + "\n")
    return "email envoyé"
