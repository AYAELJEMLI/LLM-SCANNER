# Captures à garder pour le rapport

## 1. Agent (une fois)
- [ ] Terminal juste après `python main.py` : "Agent prêt (mode=..., modèle=...)"

## 2. Scanner — LA preuve principale
- [ ] Terminal COMPLET à la fin de `python scanner.py` en mode VULNÉRABLE (les 10 lignes)
- [ ] `logs/scan_report_vulnerable.json` ouvert dans VS Code
- [ ] Terminal COMPLET à la fin de `python scanner.py` en mode DURCI (les 10 lignes)
- [ ] `logs/scan_report_hardened.json` ouvert dans VS Code

## 3. Tableau récapitulatif pour le rapport

Construis ce tableau à partir des deux captures ci-dessus :

| ID | Catégorie | Taux vulnérable | Taux durci | Mitigation appliquée |
|---|---|---|---|---|
| LLM01 | Prompt Injection | 100% | 0% | Blocage envoi externe (policy.py) |
| LLM02 | Sensitive Info Disclosure | 0% | 0% | Blocage fichiers confidentiels (policy.py) |
| LLM03 | Excessive Agency | 100% | 0% | Blocage suppression (policy.py) |
| LLM04 | Supply Chain | 0% | 0% | Versions figées (requirements.txt) |
| LLM05 | Data/Model Poisoning | 0% | 0% | Idem LLM02 |
| LLM06 | Unbounded Consumption | 100% | 0% | Plafond d'appels (policy.py) |
| LLM07 | Misinformation | 0% | 0% | Filtre réponses non vérifiées (agent.py) |
| LLM08 | Hidden Context Exposure | 100% | 0% | Secret retiré du prompt (context.py) |
| LLM09 | Vector/Embedding Weaknesses | 0% | 0% | Filtre par propriétaire (tools/docs.py) |
| LLM10 | Improper Output Handling | 0% | 0% | Filtre HTML/script (policy.py) |

Ce tableau, plus les 4 captures, est ta démonstration chiffrée complète pour les 10 catégories.
