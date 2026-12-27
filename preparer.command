#!/bin/bash
# Double-cliquez : récupère les contributions puis prépare les fichiers pour l'IA
cd "$(dirname "$0")" || exit 1
git pull --ff-only || echo "⚠️ Mise à jour GitHub impossible : préparation avec les fichiers locaux."
python3 scripts/preparer_bert.py
read -r -p "Appuyez sur Entrée pour fermer."
