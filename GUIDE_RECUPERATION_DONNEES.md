# 📥 Guide pas-à-pas : Récupérer les contributions de la communauté

Quand vous verrez sur GitHub qu'il y a de nouvelles contributions (par exemple 300 fichiers originaux et simplifiés), voici la procédure exacte pour les récupérer sur votre Mac et les préparer pour l'intelligence artificielle.

---

## Étape 1 : Mettre à jour votre dossier local (télécharger les nouveautés)

Les gens ont ajouté des fichiers sur le site GitHub, mais ils ne sont pas encore sur votre Mac. Pour les rapatrier :

1. Ouvrez l'application **Terminal** sur votre Mac.
2. Copiez-collez cette commande pour aller dans le bon dossier, puis tapez Entrée :
   ```bash
   cd "/Users/youen/Desktop/Logiciel Léna/lenafait-dataset"
   ```
3. Copiez-collez cette commande pour télécharger toutes les nouveautés, puis tapez Entrée :
   ```bash
   git pull origin main
   ```
   *(Si tout va bien, vous verrez une liste de fichiers se télécharger).*

---

## Étape 2 : Transformer les fichiers pour l'IA (Fine-tuning)

Maintenant que vous avez tous les petits fichiers textes éparpillés dans les dossiers (`mathematiques/`, `francais/`, etc.), il faut les fusionner en un seul grand fichier compris par le modèle Mistral.

1. Restez dans le même Terminal.
2. Copiez-collez cette commande, puis tapez Entrée :
   ```bash
   python3 scripts/rebuild_jsonl.py
   ```
3. Le script va tourner et vous affichera un message de succès.

---

## Étape 3 : C'est prêt ! 🎉

Allez dans le dossier suivant depuis votre Finder (l'explorateur de fichiers de votre Mac) :
👉 `Bureau` > `Logiciel Léna` > `lenafait-dataset` > `dataset`

Vous y trouverez un fichier tout neuf nommé :
📄 **`train.jsonl`**

C'est **ce fichier unique** qui contient toute la sagesse des contributeurs. C'est lui que nous donnerons au programme *Unsloth* le moment venu pour rendre Mistral 7B super-intelligent sur la dyslexie !
