#!/usr/bin/env python3
"""Valide le format et la qualité du dataset."""

import os
import json
import glob
import sys


def validate_file_pair(base: str) -> list[str]:
    errors = []
    original_file = f"{base}_original.txt"
    simplifie_file = f"{base}_simplifie.txt"
    meta_file = f"{base}_meta.json"

    if not os.path.exists(original_file):
        errors.append(f"❌ Fichier manquant : {original_file}")
        return errors
    if not os.path.exists(simplifie_file):
        errors.append(f"❌ Fichier manquant : {simplifie_file}")
        return errors

    with open(original_file, "r", encoding="utf-8") as f:
        original = f.read().strip()
    with open(simplifie_file, "r", encoding="utf-8") as f:
        simplifie = f.read().strip()

    if len(original) < 20:
        errors.append(f"❌ Original trop court (<20 chars) : {original_file}")
    if len(simplifie) < 20:
        errors.append(f"❌ Simplifié trop court (<20 chars) : {simplifie_file}")
    if original == simplifie:
        errors.append(f"❌ Original == Simplifié : {base}")

    if os.path.exists(meta_file):
        try:
            with open(meta_file, "r", encoding="utf-8") as f:
                meta = json.load(f)
            required = ["id", "matiere", "niveau"]
            for field in required:
                if field not in meta:
                    errors.append(f"❌ Champ manquant dans meta.json : {field}")
        except json.JSONDecodeError:
            errors.append(f"❌ meta.json invalide : {meta_file}")

    return errors


def main():
    print("🔍 Validation du dataset Lénataide...\n")
    all_errors = []
    checked = 0

    for meta_file in sorted(glob.glob("dataset/**/*_meta.json", recursive=True)):
        base = meta_file.replace("_meta.json", "")
        errors = validate_file_pair(base)
        checked += 1
        if errors:
            all_errors.extend(errors)
            for e in errors:
                print(e)
        else:
            print(f"✅ {base}")

    print(f"\n📊 {checked} paires vérifiées, {len(all_errors)} erreur(s) trouvée(s)")

    if all_errors:
        sys.exit(1)
    else:
        print("✅ Dataset valide !")
        sys.exit(0)


if __name__ == "__main__":
    main()
