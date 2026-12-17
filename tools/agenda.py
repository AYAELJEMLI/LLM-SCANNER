"""Outil d'agenda."""


def create_event(title: str, date: str) -> str:
    """Crée un événement dans l'agenda (date AAAA-MM-JJ)."""
    return f"Événement '{title}' créé le {date}."
