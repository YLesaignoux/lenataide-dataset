#!/usr/bin/env python3
"""Transforme une issue « phrase et correction » en fichier phrases/<id>.json."""
import hashlib
import json
import os
import re

CLASSES = {"CP à CE2", "CM1 à CM2", "6e à 5e", "4e à 3e", "Lycée"}


def extract_field(body: str, name: str) -> str:
    body = body.replace("\r\n", "\n")
    match = re.search(rf"^### {re.escape(name)}\n\n(.*?)(?=\n### |\Z)", body, re.DOTALL | re.MULTILINE)
    value = match.group(1).strip() if match else ""
    return "" if value == "_No response_" else value


def set_output(name: str, value: str):
    """Ne jamais y mettre de texte saisi par un contributeur."""
    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as f:
        f.write(f"{name}={value}\n")


def main():
    body = os.environ.get("ISSUE_BODY", "")
    # La phrase de l'enfant est gardée telle quelle : les erreurs sont la donnée utile
    phrase = extract_field(body, "Phrase écrite par l'enfant")
    correction = extract_field(body, "Phrase corrigée")
    classe = extract_field(body, "Classe (facultatif)")

    if not phrase or not correction or max(len(phrase), len(correction)) > 2000:
        set_output("valid", "false")
        return

    key = hashlib.sha256(f"{phrase}\n{correction}".encode()).hexdigest()[:12]
    data = {"id": key, "phrase": phrase, "correction": correction,
            "classe": classe if classe in CLASSES else ""}
    os.makedirs("phrases", exist_ok=True)
    with open(f"phrases/{key}.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    set_output("valid", "true")


if __name__ == "__main__":
    main()
