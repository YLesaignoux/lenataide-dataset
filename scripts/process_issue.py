#!/usr/bin/env python3
"""
Script de traitement automatique des contributions via GitHub Issues.
Extrait le contenu structuré d'une issue et génère les fichiers du dataset.
"""

import os
import re
import json
import hashlib
from datetime import datetime
from github import Github


def extract_field(body: str, field_name: str) -> str:
    """Extrait la valeur d'un champ du formulaire GitHub Issue."""
    # Format GitHub Issue template : ### Champ\n\nValeur
    pattern = rf"### {re.escape(field_name)}\n\n(.*?)(?=\n### |\Z)"
    match = re.search(pattern, body, re.DOTALL | re.IGNORECASE)
    if match:
        return match.group(1).strip()
    return ""


def normalize_matiere(matiere: str) -> str:
    """Convertit le nom de matière en nom de dossier."""
    mapping = {
        "Mathématiques": "mathematiques",
        "Français (langue et littérature)": "francais",
        "Histoire-Géographie": "histoire_geographie",
        "SVT (Sciences de la Vie et de la Terre)": "svt",
        "Physique-Chimie": "physique_chimie",
        "Anglais": "anglais",
        "Espagnol": "espagnol",
        "Biologie-Écologie": "biologie_ecologie",
        "Technologie": "technologie",
        "Arts plastiques": "arts_plastiques",
        "Éducation musicale": "education_musicale",
        "Autre": "autre",
    }
    return mapping.get(matiere, "autre")


def generate_id(original: str, matiere: str) -> str:
    """Génère un ID unique basé sur le contenu."""
    content = f"{matiere}_{original[:50]}"
    return hashlib.md5(content.encode()).hexdigest()[:8]


def check_quality(original: str, simplifie: str) -> tuple[bool, str]:
    """Vérifie la qualité minimale de la contribution."""
    if len(original) < 20:
        return False, "Le texte original est trop court (< 20 caractères)"
    if len(simplifie) < 20:
        return False, "Le texte simplifié est trop court (< 20 caractères)"
    if original == simplifie:
        return False, "Le texte simplifié est identique à l'original"
    if len(simplifie) > len(original) * 1.5:
        return False, "Le texte simplifié est plus long que l'original — vérifiez la reformulation"
    return True, "OK"


def main():
    token = os.environ.get("GITHUB_TOKEN")
    issue_number = int(os.environ.get("ISSUE_NUMBER", 0))
    repo_name = os.environ.get("GITHUB_REPOSITORY", "")

    g = Github(token)
    repo = g.get_repo(repo_name)
    issue = repo.get_issue(issue_number)
    body = issue.body or ""

    # Extraction des champs du formulaire
    matiere_label = extract_field(body, "📚 Matière scolaire")
    niveau = extract_field(body, "🎓 Niveau scolaire")
    original = extract_field(body, "📄 Texte original \\(consigne difficile\\)")
    simplifie = extract_field(body, "✏️ Texte simplifié \\(version pour enfant dyslexique\\)")
    mots_cles_raw = extract_field(body, "🔑 Mots-clés importants \\(optionnel\\)")
    type_reponse = extract_field(body, "📝 Type de réponse attendue")
    source = extract_field(body, "📖 Source \\(optionnel\\)")
    profil = extract_field(body, "👤 Votre profil")

    # Validation
    if not original or not simplifie or not matiere_label:
        print("::set-output name=valid::false")
        print("::set-output name=error::Champs obligatoires manquants (original, simplifié ou matière)")
        return

    valid, error_msg = check_quality(original, simplifie)
    if not valid:
        print("::set-output name=valid::false")
        print(f"::set-output name=error::{error_msg}")
        return

    # Traitement
    matiere = normalize_matiere(matiere_label)
    contribution_id = generate_id(original, matiere)
    mots_cles = [k.strip() for k in mots_cles_raw.split(",") if k.strip()] if mots_cles_raw else []

    # Métadonnées
    meta = {
        "id": contribution_id,
        "matiere": matiere,
        "matiere_label": matiere_label,
        "niveau": niveau,
        "type_reponse": type_reponse,
        "mots_cles": mots_cles,
        "source": source,
        "profil_contributeur": profil,
        "github_issue": issue_number,
        "github_user": issue.user.login,
        "date_contribution": datetime.utcnow().isoformat(),
        "valide": True,
    }

    # Outputs pour le workflow GitHub Actions
    # Nettoyage pour les outputs (échapper les caractères spéciaux)
    original_clean = original.replace("\n", "\\n").replace('"', '\\"')
    simplifie_clean = simplifie.replace("\n", "\\n").replace('"', '\\"')
    meta_json = json.dumps(meta, ensure_ascii=False)

    print("::set-output name=valid::true")
    print(f"::set-output name=matiere::{matiere}")
    print(f"::set-output name=niveau::{niveau}")
    print(f"::set-output name=id::{contribution_id}")
    print(f"::set-output name=original::{original_clean}")
    print(f"::set-output name=simplifie::{simplifie_clean}")
    print(f"::set-output name=meta::{meta_json}")

    # Écriture directe des fichiers (si exécuté localement)
    output_dir = f"dataset/{matiere}"
    os.makedirs(output_dir, exist_ok=True)

    with open(f"{output_dir}/ex_{contribution_id}_original.txt", "w", encoding="utf-8") as f:
        f.write(original)

    with open(f"{output_dir}/ex_{contribution_id}_simplifie.txt", "w", encoding="utf-8") as f:
        f.write(simplifie)

    with open(f"{output_dir}/ex_{contribution_id}_meta.json", "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)

    print(f"✅ Contribution traitée : {output_dir}/ex_{contribution_id}_*")


if __name__ == "__main__":
    main()
