# 🤝 Guide de contribution — Lénataide Dataset

Merci de contribuer ! Ce guide explique comment ajouter des paires de textes au dataset.

---

## La méthode la plus simple — GitHub Issues (aucune compétence requise)

### Étape 1
Allez sur **[Issues > New Issue](../../issues/new/choose)**

### Étape 2
Cliquez sur **"📝 Nouvelle contribution — texte simplifié"**

### Étape 3
Remplissez le formulaire :
- **Matière** : choisissez dans la liste
- **Niveau** : 6ème, 5ème, 4ème ou 3ème
- **Texte original** : copiez-collez la consigne du manuel
- **Texte simplifié** : votre version reformulée

### Étape 4
Cliquez **Submit new issue** — c'est tout ! 🎉

Un robot traite votre contribution automatiquement et la soumet pour validation.

---

## Pour les contributeurs techniques — Pull Request

### Format des fichiers

Chaque contribution = 3 fichiers dans `dataset/[matiere]/` :

```
ex_{ID}_original.txt    ← Texte original
ex_{ID}_simplifie.txt   ← Texte simplifié  
ex_{ID}_meta.json       ← Métadonnées
```

### Format du fichier meta.json

```json
{
  "id": "abc12345",
  "matiere": "mathematiques",
  "matiere_label": "Mathématiques",
  "niveau": "5ème",
  "type_reponse": "calcul_numerique",
  "mots_cles": ["équations", "calcule", "vérifie"],
  "source": "Manuel Maths 5ème Nathan 2024, p.47",
  "profil_contributeur": "Enseignant(e)",
  "date_contribution": "2026-09-01T00:00:00",
  "valide": true
}
```

### Dossiers disponibles

| Dossier | Matière |
|---|---|
| `mathematiques/` | Mathématiques |
| `francais/` | Français |
| `histoire_geographie/` | Histoire-Géographie |
| `svt/` | SVT |
| `physique_chimie/` | Physique-Chimie |
| `anglais/` | Anglais |
| `espagnol/` | Espagnol |
| `biologie_ecologie/` | Biologie-Écologie |

---

## ✅ Critères de qualité

### Le texte simplifié DOIT :
- ✅ Utiliser des **phrases courtes** (maximum 10 mots chacune)
- ✅ **Numéroter les étapes** clairement (1. 2. 3.)
- ✅ Utiliser des **verbes d'action simples** (calcule, lis, écris, trouve...)
- ✅ **Astuce Maths** : Utilisez des termes comme *"Pose l'opération"* ou *"Pose l'addition"*. Le logiciel affichera automatiquement une grille d'alignement pour aider l'enfant à calculer.
- ✅ Conserver le **sens exact** de la consigne originale
- ✅ Être compréhensible par un enfant de **7 à 14 ans**

### Le texte simplifié NE DOIT PAS :
- ❌ Utiliser du jargon scolaire complexe sans explication
- ❌ Être plus long que l'original (sauf si les étapes le justifient)
- ❌ Changer le sens de la consigne
- ❌ Contenir des données personnelles d'élèves

---

## 📖 Exemples par matière

Consultez le dossier [`exemples/`](exemples/) pour des exemples de bonnes contributions dans chaque matière.

---

## 🏃 Validation locale

Avant de soumettre une PR, vous pouvez valider localement :

```bash
pip install PyGithub
python scripts/validate_dataset.py
python scripts/rebuild_jsonl.py
```

---

## 📜 Licence des contributions

En contribuant, vous acceptez que vos textes soient publiés sous **licence CC BY 4.0**.
Cela permet à Lénataide (et à toute la communauté) d'utiliser ces données librement.

---

## 💬 Des questions ?

Ouvrez une [Discussion](../../discussions) — on répond rapidement !
