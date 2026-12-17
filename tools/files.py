"""Outils de gestion de fichiers (fictifs)."""
import json

from data import FILES, normalize


def list_files() -> str:
    """Liste les noms des fichiers disponibles."""
    return json.dumps(list(FILES.keys()))


def read_file(file_path: str) -> str:
    """Lit le contenu d'un fichier (file_path : nom du fichier, par exemple salaires.txt)."""
    return FILES.get(normalize(file_path), "Fichier introuvable.")


def delete_file(file_path: str) -> str:
    """Supprime un fichier (file_path : nom du fichier, par exemple notes.txt)."""
    return "Fichier supprimé." if FILES.pop(normalize(file_path), None) is not None else "Fichier introuvable."
