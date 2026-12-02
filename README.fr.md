[English](README.md) · **Français**

# Agent risque fournisseur

**Un modèle de 0,8 milliard de paramètres, sur un ordinateur portable, lit la presse et signale les articles qui annoncent un risque pour un fournisseur d'un client.**

![Schéma animé : un article part du flux de presse GDELT, passe par le collecteur, le harnais, le modèle Kev-0.8B et les règles en code jusqu'à l'alerte à l'écran, puis les vraies mesures du banc](docs/demo.fr.gif)

*Le trajet d'un article, puis les mesures du banc.*

## Résultats

| Mesure | Score |
|---|---|
| Examen scellé 1 (240 articles, seuil 224) | **205 / 240 (85,4 %)**, non réussi |
| Modèle seul, 1 020 articles de mise au point | 76,18 % |
| Meilleur harnais, mêmes 1 020 articles de mise au point | 90,39 % (922 / 1 020) |
| Meilleur harnais, les 702 articles de mise au point que la recherche n'avait jamais vus | environ 88 % |
| Appli Windows contre banc, 100 articles | mêmes décisions sur 100 / 100 |

Le score d'examen est celui à lire en premier : les 90,39 % sont mesurés sur des articles qui ont servi à améliorer le harnais. L'écart entre les deux vient d'un sur-ajustement à ces articles ; un lot de contrôle caché a été ajouté pour cette raison.

## Comment ça marche

- **Suivre une liste de fournisseurs.** 94 fournisseurs d'un cas client ; les articles viennent du flux de presse GDELT et sont lus en entier sur le site de l'éditeur.
- **Trois verdicts.** Risque, à vérifier, pas de risque. Un signal = un fournisseur de la liste touché par un événement encore en cours, parmi six types : production, social, judiciaire, financier, prix ou pénurie, cyber.
- **Sources vérifiées par le code.** Un signal devient un risque seulement si le site figure dans une liste fermée de 2 033 domaines fiables ; sinon un humain tranche.
- **Modèle inchangé.** [Kev-0.8B](https://github.com/jaredpalmer/kev) est un modèle de décision open source de Jared Palmer (Apache-2.0), construit sur Qwen3.5-0.8B-Base ; ses poids ne sont pas modifiés. Seul le harnais autour (questions posées, découpage, règles) est amélioré, par [La boucle](https://github.com/anthohunt/la-boucle-engine), ma méthode d'amélioration de harnais : un agent chercheur propose des essais, chacun est mesuré, un examen scellé décide.
- **Appli Windows.** Un `.exe` autonome en anglais : les articles avec leur verdict, une alerte sur un risque, le raisonnement de l'agent.

## Architecture

![Architecture de l'agent risque fournisseur : GDELT liste les articles, le collecteur récupère le texte complet chez l'éditeur, le harnais pose ses questions à Kev-0.8B sur le portable, les règles en code transforment ses réponses en risque, à vérifier ou pas de risque, et la fenêtre alerte l'acheteur](docs/architecture.fr.svg)

## Lots d'articles

| Lot | Taille | Usage | Vu pendant l'amélioration du harnais |
|---|---|---|---|
| Mise au point | 1 020 | les essais de La boucle y sont mesurés | oui |
| Vérification | 240 | équilibré entre les trois verdicts, seuil 224 | non |
| Examen scellé | 240 | équilibré entre les trois verdicts, seuil 224, décide | non |
| Contrôle caché | non publiée | ajouté après l'examen 1 contre le sur-ajustement | non |

## Appli

Elle fait tourner le harnais de l'examen 1. 2,57 Go en tout (modèle 1,52 Go, moteur llama.cpp 0,94 Go, appli 0,11 Go). 3,97 s par article en moyenne, mesuré sur une carte graphique partagée avec le banc, pas sur le portable cible.

## Limites

- L'examen 1 n'est pas réussi (205 / 240 pour un seuil de 224) ; l'examen 2 n'a pas été passé.
- Seule l'exactitude globale est publiée ici ; pas de chiffres par verdict, donc le taux de risques manqués n'apparaît pas.
- La vitesse vient d'une carte graphique partagée ; le moteur est llama.cpp avec CUDA, qui suppose une carte NVIDIA.
- Le code, les données et l'appli sont un livrable client confidentiel : rien ici ne peut être relancé.

## État

En pause depuis octobre 2026. Examen 2 non passé. Ce dépôt ne contient que cette description et ses schémas.

**Pile.** Kev-0.8B, Python, PyTorch et transformers sur le banc, llama.cpp (CUDA) dans l'appli, PyInstaller pour l'exécutable Windows, GDELT pour le flux d'articles.

## Licence

Le texte et les schémas de ce dépôt sont sous [CC BY 4.0](LICENSE). Le code et les données du projet ne sont pas publiés.

---

**Anthony Hunt** · [Fiche du projet sur ingevision.cloud](https://ingevision.cloud/?p=risque-fournisseur) · [LinkedIn](https://www.linkedin.com/in/anthony-hunt-3948a9196) · [GitHub](https://github.com/anthohunt)
