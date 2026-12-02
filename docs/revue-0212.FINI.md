# Revue du 02/12/2026 — supplier-risk-agent-showcase — FINI

- Branche : https://github.com/anthohunt/supplier-risk-agent-showcase/tree/revue-0212
- Run CI (vert, tests + vérification des liens externes) : https://github.com/anthohunt/supplier-risk-agent-showcase/actions/runs/46908154527
- Audit complet : [docs/audit-0212.md](audit-0212.md) (27 critiques : 7 hautes, 11 moyennes, 9 basses)
- `main` n'a pas été touché.

## Ce qui a été fait sur `revue-0212`

1. Fusion de la branche `refonte` (README restructuré, GIF animé et schéma d'architecture EN/FR, déjà écrits mais jamais publiés) dans `revue-0212`.
2. README EN et FR réécrits : tableau de résultats avec l'examen scellé en premier ; « training » remplacé par « tuning / mise au point » (les poids ne changent pas) ; Kev-0.8B lié et crédité (Jared Palmer, Apache-2.0, base Qwen3.5-0.8B-Base) ; La boucle expliquée en anglais ; tableau des lots d'articles ; section App avec les conditions de mesure ; section Limites ; licence ; README FR avec ses propres visuels français ; « social, judiciaire » ; « labor ».
3. `LICENSE` : CC BY 4.0 pour le texte et les schémas (le code et les données du projet restent hors licence).
4. `tests/test_readme.py` (14 tests, pytest) : liens et images locales présents, mêmes chiffres en EN et en FR, arithmétique des chiffres (922/1 020, 205/240, 1,52+0,94+0,11), SVG valides avec titre, GIF valides, aucune donnée privée (e-mail, chemin local, IP, clé, nom exclu) dans les fichiers publics. J'ai vérifié qu'une erreur volontaire sur un chiffre FR fait bien échouer les tests.
5. `.github/workflows/checks.yml` : pytest et lychee (liens externes, LinkedIn exclu car il refuse les robots).

## Les 27 critiques de l'audit

### Hautes
1. `.claude/settings.json` publié (bypassPermissions, adresse mail) — **à valider par Anthony** : c'est le fichier de réglages de cette session de revue, posé par l'orchestration (commit 5f267e2). Il n'est pas sur `main`. Je l'ai laissé pour ne pas casser la session. Geste : à la fusion vers `main`, l'exclure (`git rm --cached .claude/settings.json` et ajouter `.claude/` au `.gitignore`), ou supprimer la branche après la revue.
2. Aucun visuel sur `main` — **fait** sur `revue-0212` (GIF et schéma). Ils arriveront sur `main` quand Anthony aura fusionné.
3. Le travail de `refonte` n'était pas publié — **fait** : fusionné dans `revue-0212`. **À valider par Anthony** : fusionner `revue-0212` dans `main`, puis supprimer `refonte`.
4. Contradiction « pas d'entraînement » / « entraînement » — **fait** dans les README. **À valider** côté site : la diapo `fiches/agents/kev-methode.webp` dit encore « we train the small agent ».
5. Les 90,39 % mis en avant au lieu du score hors échantillon — **fait** : l'examen (85,4 %) vient en premier, et les 90,39 % sont présentés comme un score de mise au point.
6. Chiffres du site contradictoires (49 % → 85,4 %, 2,3 s contre 76,18 % → 90,39 %, 3,97 s) — **non fait** : c'est hors dépôt (site). Geste : corriger ou retirer `fiches/agents/kev-courbe.webp` et `kev-resultats.webp` pour qu'ils reprennent la série du README.
7. 3,97 s donnés sans le matériel — **fait en partie** : le README dit maintenant « measured on a GPU shared with the bench, not on the target laptop ». **À valider** : ajouter le modèle de GPU (et une mesure sur le portable cible), que le dépôt ne prouve pas.

### Moyennes
8. Pas de licence — **fait** (CC BY 4.0). **À valider par Anthony** : le choix de la licence lui revient.
9. Kev-0.8B sans lien ni auteur, base mal nommée — **fait**.
10. « La boucle » non traduit et sans lien — **fait**.
11. Méta et négatif avant le contenu — **fait** : titre, accroche, visuel, résultats ; auteur en pied de page.
12. Pas de section Limites, aucun détail par classe — **fait** (section Limites). La matrice de confusion de l'examen 1 est **à fournir par Anthony** : les données sont privées.
13. Trois URL pour la même fiche — **fait** dans les README (EN `/en/?p=risque-fournisseur`, FR `/?p=risque-fournisseur`). Le champ Homepage reste **à régler par Anthony** (voir plus bas).
14. Aucune capture réelle de l'outil — **non fait** : il n'existe aucune capture réelle de l'appli. `img/risque-fournisseur.webp` est une illustration (robot dessiné, article fictif), interdite par la règle des visuels. Geste : capturer l'appli Windows sur des fournisseurs fictifs, ajouter `docs/app.png` et l'insérer sous « App ».
15. Ni CI ni contrôle — **fait** (run vert ci-dessus).
16. Identités de commit mélangées — **non fait** : réécrire l'historique de `main` est interdit. Geste pour la suite : une seule identité (Anthony Hunt + adresse noreply) et des messages en anglais.
17. « Paused » sans date ni raison — **fait en partie** : la date est là (octobre 2026). **À valider** : la raison en une ligne.
18. Comparaison avec Claude Opus et « −250 % » faux sur le site — **non fait** (site). Geste : sur `kev-resultats.webp`, remplacer « −250% » par « 2.5× faster », ou retirer la comparaison, qui porte sur des jeux différents.

### Basses
19. LinkedIn et GitHub invérifiables depuis l'audit — **fait** pour GitHub (lychee vert en CI). **À valider à la main** pour LinkedIn.
20. Topics vagues — **à valider par Anthony** (voir plus bas).
21. Seuil 224/240 non justifié — **non fait** : la justification (marge de ±3,3 pts sur la diapo) n'est pas prouvée dans le dépôt. **À valider** : une phrase d'Anthony.
22. Lots d'articles flous — **fait** (tableau des lots). **À valider** : les « 318 test articles » de la diapo `kev-methode.webp` ne correspondent à aucun lot du README.
23. 94 contre « about a hundred » sur le site — **non fait** (site). Geste : écrire 94 dans `fiches/agents-permanents.json`, champ `pour`.
24. « This page only » ambigu — **fait**.
25. « travail, légal » en FR — **fait** (« social, judiciaire »).
26. Ni release ni tag — **à valider par Anthony** (voir plus bas).
27. labour / labor — **fait** (« labor », comme sur le site).

## Réglages GitHub proposés (non appliqués)

- **Description** : `Offline supplier-risk news triage with a 0.8B model (Kev-0.8B) on a laptop: harness tuned by La boucle, sealed-exam results. Showcase; code is private.`
- **Website / Homepage** : `https://ingevision.cloud/en/?p=risque-fournisseur`
- **Topics** : `supplier-risk`, `supply-chain`, `procurement`, `small-language-models`, `local-llm`, `llama-cpp`, `qwen`, `text-classification`, `gdelt`, `showcase` (retirer `risk`).
- **Release** : après la fusion dans `main`, taguer `v1.0-showcase` avec pour note « Figures as of October 2026 (exam 1). »

## Gestes de production à valider

1. Relire `revue-0212`, puis la fusionner dans `main` (en excluant `.claude/settings.json`) ; supprimer `refonte` et `revue-0212`.
2. Site ingevision.cloud : aligner `kev-courbe.webp`, `kev-resultats.webp` et `kev-methode.webp` sur les chiffres du README (critiques 4, 6, 18, 22) ; mettre 94 dans `agents-permanents.json` (23).
3. Capturer l'appli Windows sur des données factices (critique 14).
4. Ajouter au README le GPU de mesure, la raison de la pause et la justification du seuil 224 (critiques 7, 17, 21).
