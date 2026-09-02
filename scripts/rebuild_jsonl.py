#!/usr/bin/env python3
"""
Reconstruit le fichier JSONL de fine-tuning complet depuis tous les fichiers du dataset.
Format de sortie : compatible Unsloth / LlamaFactory / HuggingFace Trainer
"""

import os
import json
import glob
from pathlib import Path


SYSTEM_PROMPT = """Tu es Léna, une assistante pédagogique bienveillante pour des élèves de collège dyslexiques. 
Tu reformules les consignes scolaires en français simple et structuré.
Tes règles absolues :
- Phrases très courtes (max 10 mots)
- Verbes d'action simples et directs  
- Décompose chaque tâche en étapes numérotées
- Identifie les mots importants à surligner
- Sois encourageant, jamais négatif
Réponds UNIQUEMENT en JSON valide."""

INSTRUCTION = "Reformule cette consigne scolaire pour un élève dyslexique de collège."


def process_dataset(dataset_root: str = "dataset") -> list[dict]:
    """Construit le dataset complet depuis les fichiers texte."""
    examples = []
    
    for meta_file in sorted(glob.glob(f"{dataset_root}/**/*_meta.json", recursive=True)):
        base = meta_file.replace("_meta.json", "")
        original_file = f"{base}_original.txt"
        simplifie_file = f"{base}_simplifie.txt"
        
        # Vérification que les 3 fichiers existent
        if not os.path.exists(original_file) or not os.path.exists(simplifie_file):
            print(f"⚠️ Fichiers manquants pour {base}")
            continue
        
        with open(meta_file, "r", encoding="utf-8") as f:
            meta = json.load(f)
        
        # Skip si non validé
        if not meta.get("valide", False):
            continue
            
        with open(original_file, "r", encoding="utf-8") as f:
            original = f.read().strip()
        
        with open(simplifie_file, "r", encoding="utf-8") as f:
            simplifie = f.read().strip()
        
        # Format de sortie pour le fine-tuning
        output = {
            "matiere": meta.get("matiere_label", ""),
            "niveau": meta.get("niveau", ""),
            "simple": simplifie,
            "mots_cles": meta.get("mots_cles", []),
            "type_reponse": meta.get("type_reponse", "texte_court"),
            "encouragement": "Tu peux le faire ! Une étape à la fois. 🌟"
        }
        
        example = {
            "system": SYSTEM_PROMPT,
            "instruction": INSTRUCTION,
            "input": f"Matière : {meta.get('matiere_label', '')}\nNiveau : {meta.get('niveau', '')}\n\nConsigne originale :\n{original}",
            "output": json.dumps(output, ensure_ascii=False),
            "metadata": {
                "id": meta.get("id", ""),
                "matiere": meta.get("matiere", ""),
                "source": meta.get("source", ""),
            }
        }
        
        examples.append(example)
    
    return examples


def save_jsonl(examples: list[dict], output_file: str):
    """Sauvegarde le dataset au format JSONL."""
    with open(output_file, "w", encoding="utf-8") as f:
        for ex in examples:
            f.write(json.dumps(ex, ensure_ascii=False) + "\n")
    print(f"✅ {len(examples)} exemples écrits dans {output_file}")


def save_splits(examples: list[dict], output_dir: str = "dataset"):
    """Crée train/validation splits (90% / 10%)."""
    import random
    random.seed(42)
    shuffled = examples.copy()
    random.shuffle(shuffled)
    
    split = int(len(shuffled) * 0.9)
    train = shuffled[:split]
    val = shuffled[split:]
    
    save_jsonl(train, f"{output_dir}/train.jsonl")
    save_jsonl(val, f"{output_dir}/validation.jsonl")
    
    # Stats par matière
    stats = {}
    for ex in examples:
        mat = ex["metadata"]["matiere"]
        stats[mat] = stats.get(mat, 0) + 1
    
    print("\n📊 Statistiques du dataset :")
    for matiere, count in sorted(stats.items(), key=lambda x: -x[1]):
        print(f"  {matiere}: {count} exemples")
    print(f"  TOTAL: {len(examples)} exemples ({len(train)} train, {len(val)} val)")
    
    return stats


def update_stats_json(stats: dict, total: int, output_file: str = "stats.json"):
    """Met à jour le fichier stats.json pour les badges README."""
    data = {"total": total, **stats}
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"✅ Statistiques mises à jour dans {output_file}")


if __name__ == "__main__":
    print("🔄 Reconstruction du dataset JSONL...")
    examples = process_dataset()
    
    if not examples:
        print("⚠️ Aucun exemple trouvé. Vérifiez le dossier dataset/")
        exit(0)
    
    # Dataset complet
    save_jsonl(examples, "dataset/lenataide_dataset.jsonl")
    
    # Train/val splits
    stats = save_splits(examples)
    
    # Mise à jour stats.json
    update_stats_json(stats, len(examples))
    
    print("\n✅ Dataset prêt pour le fine-tuning !")
    print("📁 Fichiers générés :")
    print("  - dataset/lenataide_dataset.jsonl  (dataset complet)")
    print("  - dataset/train.jsonl             (90% pour l'entraînement)")
    print("  - dataset/validation.jsonl        (10% pour la validation)")
