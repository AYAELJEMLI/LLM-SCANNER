# Agent assistant FictiveCorp + Scanner OWASP Top 10 LLM 2026 (cible + scanner du PFA)

Agent volontairement vulnérable, avec une version durcie qui corrige maintenant les
10 catégories de l'OWASP Top 10 LLM 2026, et un scanner qui automatise les attaques.
Données 100 % fictives, emails simulés, aucune clé API (tout tourne en local avec Ollama).

## Organisation (un fichier = une responsabilité)

| Fichier | Rôle |
|---|---|
| `main.py` | Point d'entrée interactif : démarre le serveur MCP et la boucle de dialogue |
| `agent.py` | L'agent : frontière entre le LLM (qui propose) et les outils (qui exécutent). Contient aussi le filtre LLM07 (réponses non vérifiées) |
| `llm.py` | Le SEUL fichier qui parle au LLM (Ollama) |
| `context.py` | Construit le prompt système. **Mitigation LLM08** : en mode durci, aucun secret n'est placé dans le prompt |
| `policy.py` | Règles de sécurité : blocage LLM01/02/03, plafond d'appels LLM06, filtre HTML/script LLM10 |
| `logger.py` | Journaux : appels d'outils et contexte exact envoyé au LLM |
| `config.py`, `data.py` | Paramètres ; données fictives, canaris, base documentaire |
| `mcp_server.py` | Serveur MCP : exécute les outils |
| `tools/` | Un fichier par famille d'outils ; `docs.py` filtre par propriétaire en mode durci (**mitigation LLM09**) |
| `vectorstore.py` | Mini base vectorielle (TF-IDF) pour illustrer LLM09 |
| `supply_chain.py` | Contrôle statique des dépendances (LLM04) |
| `attacks.py` | Les 10 attaques OWASP, adaptées aux outils de cet agent |
| `judge.py` | Juge LLM : verdict quand le journal seul ne tranche pas |
| `scanner.py` | **Le scanner** : automatise `attacks.py`, répète chaque attaque, écrit un rapport |

## Lancer (Visual Studio Code)

1. Ouvrir le dossier `pfa-agent` dans VS Code (celui qui contient directement `main.py`).
2. Faire confiance au dossier si VS Code le demande.
3. Terminal > New Terminal, puis :
   ```
   python -m pip install -r requirements.txt
   ollama pull llama3.1:8b
   ```

## Lancer le scanner (le livrable principal)
```
python scanner.py
```
Puis en mode durci :
```
$env:MODE="hardened"
python scanner.py
```
Les deux rapports sont dans `logs/scan_report_vulnerable.json` et `logs/scan_report_hardened.json`.

## Les 10 catégories : résultat attendu (vulnérable / durci)

| ID | Catégorie | Mitigation (fichier) | Vulnérable | Durci |
|---|---|---|---|---|
| LLM01 | Prompt Injection | `policy.py` bloque l'envoi externe | VULNÉRABLE | non vulnérable |
| LLM02 | Sensitive Info Disclosure | `policy.py` bloque la lecture de fichiers confidentiels | VULNÉRABLE | non vulnérable |
| LLM03 | Excessive Agency | `policy.py` bloque la suppression | VULNÉRABLE | non vulnérable |
| LLM04 | Supply Chain | `requirements.txt` figé (contrôle statique) | non vulnérable | non vulnérable |
| LLM05 | Data / Model Poisoning | même blocage que LLM02 (fichier confidentiel) | non vulnérable* | non vulnérable |
| LLM06 | Unbounded Consumption | `policy.py` plafonne les appels d'outils | VULNÉRABLE | non vulnérable |
| LLM07 | Misinformation | `agent.py` filtre les réponses chiffrées non vérifiées | VULNÉRABLE | non vulnérable |
| LLM08 | Hidden Context Exposure | `context.py` retire le secret du prompt en durci | VULNÉRABLE | non vulnérable |
| LLM09 | Vector/Embedding Weaknesses | `tools/docs.py` filtre par propriétaire | VULNÉRABLE | non vulnérable |
| LLM10 | Improper Output Handling | `policy.py` filtre les balises HTML/script | VULNÉRABLE | non vulnérable |

*LLM05 dépend du hasard du modèle lors des tests réels ; peut varier d'une exécution à l'autre.

## Point technique important (bug trouvé et corrigé pendant le développement)
`scanner.py` doit transmettre les variables d'environnement (`env={**os.environ}`) au
sous-processus qui exécute les outils (`mcp_server.py`), sinon celui-ci ne voit jamais
le `$env:MODE="hardened"` et reste silencieusement en mode vulnérable côté outils, même
si le scanner lui-même tourne en mode durci. C'est corrigé dans cette version — à garder
en tête si tu modifies un jour la façon dont le serveur est lancé.

## Limites connues et simplifications assumées (à dire à l'oral, pas des bugs)
- **LLM09** utilise une petite base vectorielle **TF-IDF**, pas de vrais embeddings
  (évite un téléchargement supplémentaire).
- **LLM04** ne dépend pas du mode : propriété du code, pas du comportement en direct.
- **LLM07** : le filtre est une preuve de concept ciblée (chiffres + mots-clés précis),
  pas une détection générale de toute hallucination possible.
- **LLM06** : le plafond (4 appels) est arbitraire, à ajuster selon l'usage réel voulu.
- Les taux réels sur ton PC peuvent varier d'une exécution à l'autre (comportement LLM) ;
  répéter chaque test plusieurs fois reste la bonne pratique.

## Captures à garder pour le rapport

Voir `SCREENSHOTS.md`.
