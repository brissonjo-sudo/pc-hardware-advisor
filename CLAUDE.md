# CLAUDE.md : pc-hardware-advisor

## Mémoire externe

Vault : dossier `02-Projects/pc-hardware-advisor/` du vault de mémoire local de Jo (chemin dans son CLAUDE.md global, hors dépôt)
(overview, architecture, decisions, conventions, journal). Plan source : `plan-source.md` dans ce dossier du vault (hors dépôt).

## Spécifique au projet

- Plugin Claude Code / Cowork, contenu Markdown (skills, références, agent). Seule exception : `skills/model-build/` livre un gabarit HTML three.js et un script Python sans dépendance (D112).
- Langue du paquet : anglais. Fichiers de pilotage (`DECISIONS.md`, `ORCHESTRATION.md`, `REPORT.md`) : français, sans tiret cadratin.
- Licence : PolyForm Noncommercial 1.0.0. Ne jamais écrire « open source » ni MIT.
- Dépendance des contrôles : `python -m pip install -r requirements-dev.txt` (PyYAML)
- Contrôler : `python scripts/check_content.py` (aussi en CI, `.github/workflows/checks.yml`)
- Valider : `claude plugin validate . --profile directory`
- Tester : `claude plugin eval . --eval-dir tests --no-publish --trust-plugin --judge-model sonnet --ablation none --allow-tools Write WebFetch WebSearch --case <cas> --json tests/results/<run>.json`
  - `--allow-tools WebFetch WebSearch` est indispensable pour les cas web : sans lui, aucune page n'est lue et le banc ne vaut rien.
  - `--ablation none` évite le bras « sans plugin » lancé par défaut (coût doublé).
  - Un seul `--case` par commande : seul le dernier est pris en compte. Lancer en arrière-plan, un cas dure 5 à 10 minutes.
- Construire : `python scripts/build_plugin.py` (fichiers suivis par git seulement, sans tests, research ni pilotage)
- Branche par défaut : `main`

## À éviter

- Écrire une donnée personnelle, un chemin local ou un lien de partage dans un fichier suivi, un commit ou une PR : le dépôt est public (D104).
- Inventer un prix, une API, une compatibilité : tout fait porte source et date.
- Données personnelles de Jo dans le paquet (ses machines vont dans `tests/` seulement).
