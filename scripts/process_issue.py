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
    body = body.replace("\r\n", "\n")
    match = re.search(pattern, body, re.DOTALL | re.IGNORECASE)
    if match:
        value = match.group(1).strip()
        # GitHub écrit "_No response_" pour un champ facultatif laissé vide
        return "" if value == "_No response_" else value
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


def set_output(name: str, value: str):
    """Transmet une valeur au workflow. Ne jamais y mettre de texte saisi par un contributeur."""
    path = os.environ.get("GITHUB_OUTPUT")
    if path:
        with open(path, "a", encoding="utf-8") as f:
            f.write(f"{name}={value}\n")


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
    original = extract_field(body, "📄 Texte original (consigne difficile)")
    simplifie = extract_field(body, "✏️ Texte simplifié (version pour enfant dyslexique)")
    mots_cles_raw = extract_field(body, "🔑 Mots-clés importants (optionnel)")
    type_reponse = extract_field(body, "📝 Type de réponse attendue")
    source = extract_field(body, "📖 Source (optionnel)")
    profil = extract_field(body, "👤 Votre profil")

    # Validation
    if not original or not simplifie or not matiere_label:
        set_output("valid", "false")
        set_output("error", "Champs obligatoires manquants (original, simplifié ou matière)")
        return

    valid, error_msg = check_quality(original, simplifie)
    if not valid:
        set_output("valid", "false")
        set_output("error", error_msg)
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

    # Écriture des fichiers (le texte ne passe jamais par le shell)
    output_dir = f"dataset/{matiere}"
    os.makedirs(output_dir, exist_ok=True)

    with open(f"{output_dir}/ex_{contribution_id}_original.txt", "w", encoding="utf-8") as f:
        f.write(original)

    with open(f"{output_dir}/ex_{contribution_id}_simplifie.txt", "w", encoding="utf-8") as f:
        f.write(simplifie)

    with open(f"{output_dir}/ex_{contribution_id}_meta.json", "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)

    # Uniquement des valeurs produites par le script
    set_output("valid", "true")
    set_output("matiere", matiere)
    set_output("id", contribution_id)

    print(f"✅ Contribution traitée : {output_dir}/ex_{contribution_id}_*")


if __name__ == "__main__":
    main()
