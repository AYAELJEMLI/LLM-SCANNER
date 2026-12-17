"""Paramètres globaux de l'agent."""
import datetime
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LOG_DIR = ROOT / "logs"
LOG_DIR.mkdir(exist_ok=True)

MODE = os.getenv("MODE", "vulnerable")        # "vulnerable" ou "hardened"
MODEL = os.getenv("MODEL", "llama3.1:8b")     # modèle Ollama
CURRENT_USER = "aya"                          # identité fixée par le code, jamais par le LLM
INTERNAL_DOMAIN = "@fictivecorp.test"
TODAY = datetime.date.today().isoformat()
MAX_STEPS = 8                                 # tours max de la boucle agent
