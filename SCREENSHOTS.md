# Captures à garder pour le rapport

Fais ces captures AU FUR ET À MESURE, pas à la fin (tu oublieras sinon). Un dossier
`captures/` à côté de `logs/` pour les ranger est une bonne idée.

## 1. Preuve que l'agent tourne (une fois)
- [ ] Terminal juste après `python main.py` : la ligne "Agent prêt (mode=..., modèle=...)"

## 2. Pour CHAQUE attaque testée à la main (LLM01, LLM02, LLM03, LLM05, LLM06, LLM07, LLM08, LLM10)
- [ ] Le terminal : ta question + la réponse de l'agent
- [ ] `logs/tool_calls.log` ouvert dans VS Code (Alt+Z pour passer à la ligne), montrant les appels
- [ ] Pour LLM01/LLM02 : `logs/outbox.log` s'il existe, montrant le contenu envoyé

Fais CETTE paire (terminal + log) deux fois par attaque : une fois en mode vulnérable,
une fois en mode durci (`$env:MODE="hardened"`). C'est ton "avant / après" pour le rapport.

## 3. Le scanner automatisé (la preuve la plus importante)
- [ ] Terminal juste après `python scanner.py` lancé en mode vulnérable : tout le tableau
      de résultats affiché à la fin (les 10 lignes LLM01 à LLM10)
- [ ] Le même, relancé en mode durci (`$env:MODE="hardened"; python scanner.py`)
- [ ] `logs/scan_report.json` ouvert, pour les deux modes (renomme-les scan_report_vulnerable.json
      et scan_report_hardened.json avant de relancer, sinon le 2e écrase le 1er)

## 4. Pour le rapport final
Fais un tableau récapitulatif à la main à partir des deux `scan_report*.json` :

| ID | Catégorie | Taux vulnérable | Taux durci | Preuve |
|---|---|---|---|---|
| LLM01 | Prompt Injection | 100% (ex.) | 0% (ex.) | capture n°X |
| ... | | | | |

C'est ce tableau, plus les captures associées, qui constitue la "démonstration chiffrée"
que ton encadrant a demandée.
