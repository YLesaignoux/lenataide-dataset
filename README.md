# 🦋 Lénataide — Dataset de reformulation pour enfants dyslexiques

> **Aider Léna, c'est aider des milliers d'enfants.**
> Ce dépôt collecte des paires de textes scolaires — la version originale difficile et la version simplifiée — pour entraîner l'IA de l'application **Lénataide**.

---

## 🎯 Pourquoi contribuer ?

Chaque paire de textes que vous ajoutez aide à rendre l'IA de Lénataide **plus précise, plus rapide et plus adaptée** aux enfants dyslexiques de collège.

Que vous soyez :
- 👩‍🏫 **Enseignant(e)** — vous avez des exemples de consignes reformulées
- 👨‍👩‍👧 **Parent** — vous aidez votre enfant et simplifiez des exercices
- 🏥 **Orthophoniste / Ergothérapeute** — vous êtes expert de la reformulation
- 👦 **Grand élève** — vous avez aidé un camarade

**Votre contribution compte !**

---

## 📬 Comment contribuer ? (3 méthodes)

### ✅ Méthode 1 — Via GitHub (recommandée, aucune connaissance requise)

1. Cliquez sur **[Issues](../../issues/new/choose)**
2. Choisissez **"📝 Nouvelle contribution — texte simplifié"**
3. Remplissez le formulaire : texte original + texte simplifié
4. Cliquez **Submit** — c'est tout !

> Un robot vérifie automatiquement votre contribution et l'intègre au dataset.

---

### 📧 Méthode 2 — Par email

Envoyez vos deux fichiers texte à : **lenataide.dataset@proton.me**
- `original.txt` : la consigne telle qu'elle est dans le manuel
- `simplifie.txt` : votre version reformulée pour un enfant dyslexique

Précisez la **matière** et le **niveau** (6e / 5e / 4e / 3e).

---

### 🛠️ Méthode 3 — Pull Request (pour les développeurs)

1. Forkez ce dépôt
2. Ajoutez vos fichiers dans `dataset/[matiere]/`
3. Respectez le format décrit dans [CONTRIBUTING.md](CONTRIBUTING.md)
4. Créez une Pull Request

---

## 📁 Structure du dataset

```
dataset/
├── mathematiques/
│   ├── ex_001_original.txt      ← texte original
│   ├── ex_001_simplifie.txt     ← texte simplifié
│   └── ex_001_meta.json         ← métadonnées (niveau, source)
├── francais/
├── histoire_geographie/
├── svt/
├── physique_chimie/
├── anglais/
├── espagnol/
└── biologie_ecologie/
```

---

## 📊 Statistiques du dataset

| Matière | Contributions | Validées |
|---|---|---|
| Mathématiques | ![math](https://img.shields.io/badge/dynamic/json?url=https://raw.githubusercontent.com/lenataide/lenataide-dataset/main/stats.json&query=$.math&label=exemples&color=5B7FD4) | — |
| Français | — | — |
| Histoire-Géo | — | — |
| SVT | — | — |
| Physique-Chimie | — | — |
| Anglais | — | — |
| Espagnol | — | — |
| **Total** | **0** | **0** |

---

## 🏆 Nos contributeurs

<!-- ALL-CONTRIBUTORS-LIST:START -->
<!-- ALL-CONTRIBUTORS-LIST:END -->

---

## ✅ Règles de qualité

Pour qu'une contribution soit acceptée, la version simplifiée doit :

- ✅ Utiliser des **phrases courtes** (max 10 mots)
- ✅ **Décomposer** la tâche en étapes numérotées claires
- ✅ Être compréhensible par un enfant de **7 à 14 ans**
- ✅ Conserver le **sens exact** de la consigne originale
- ❌ Ne pas utiliser de jargon scolaire complexe sans explication
- ❌ Ne pas être trop vague ou trop générale

---

## 📖 Exemple

**Original :**
> Léo se rend au supermarché avec 20 euros. Il achète 3 paquets de gâteaux à 2,45 € l'unité, 4 bouteilles de jus à 1,60 € l'unité et un sachet de bonbons à 3,20 €.
> 1. Calcule le prix total. 2. Léo aura-t-il assez ? Justifie. 3. Quelle somme lui restera-t-il ?

**Simplifié :**
> Léo a 20 €. Il achète des choses pour un anniversaire.
>
> **Question 1 : Combien coûtent ces achats ?**
> 1. Pose l'opération : 3 × 2,45 = ?
> 2. Pose l'opération : 4 × 1,60 = ?
> 3. Additionne tous les prix.
> *(L'application affichera automatiquement une grille pour aider l'enfant à poser ses opérations)*

---

## 📜 Licence

Les données de ce dépôt sont publiées sous licence **Creative Commons CC BY 4.0**.
Vous pouvez les utiliser librement à condition de citer le projet Lénataide.

[![CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

---

## 🔗 Liens

- 🦋 [Application Lénataide](https://github.com/lenataide/lenataide) — le logiciel principal
- 💬 [Discussions](../../discussions) — posez vos questions
- 🐛 [Issues](../../issues) — signalez un problème

---

## ✏️ Phrases d'enfants dys et corrections

Choisissez **[✏️ Phrase d'enfant dys et sa correction](../../issues/new/choose)**. Ce formulaire est public et réservé aux adultes, avec l'accord des parents et de l'enfant.

Les paires acceptées sont rangées dans `phrases/`. Vos exports CSV privés vont dans `imports/` (jamais envoyé sur GitHub). Double-cliquez sur `preparer.command` (ou lancez `python3 scripts/preparer_bert.py`) : les fichiers d'entraînement sont créés dans `bert/`.
