#!/usr/bin/env python3
"""
Prépare les données d'entraînement (détection d'erreurs mot par mot).

Entrées : phrases/*.json (GitHub) et imports/*.csv (exports privés du formulaire)
Sorties : bert/train.jsonl et bert/validation.jsonl (jamais envoyés sur GitHub)
Étiquettes : 0 = mot correct, 1 = mot en erreur (ou mot manquant juste avant)
"""
import csv
import difflib
import glob
import hashlib
import json
import os
import re
import unicodedata

MOT = re.compile(r"\w+(?:['’\-]\w+)*")


def mots(texte):
    return MOT.findall(unicodedata.normalize("NFC", texte))


def cle(mot):
    # Majuscules et ponctuation ignorées ; les accents comptent
    return mot.lower().replace("’", "'")


def etiqueter(phrase, correction):
    source, cible = mots(phrase), mots(correction)
    tags = [0] * len(source)
    sm = difflib.SequenceMatcher(a=[cle(m) for m in source], b=[cle(m) for m in cible], autojunk=False)
    for op, i1, i2, _, _ in sm.get_opcodes():
        if op in ("replace", "delete"):
            tags[i1:i2] = [1] * (i2 - i1)
        elif op == "insert" and source:
            tags[min(i1, len(source) - 1)] = 1
    return source, tags


def lire_json():
    for chemin in sorted(glob.glob("phrases/*.json")):
        with open(chemin, encoding="utf-8") as f:
            d = json.load(f)
        yield d["phrase"], d["correction"]


def lire_csv():
    for chemin in sorted(glob.glob("imports/*.csv")):
        with open(chemin, encoding="utf-8-sig", newline="") as f:
            entete = f.readline()
            sep = max(",;\t", key=entete.count)
            f.seek(0)
            lecteur = csv.DictReader(f, delimiter=sep)
            colonnes = lecteur.fieldnames or []
            phrase = next((c for c in colonnes if "écrite" in c.lower()), None)
            corr = next((c for c in colonnes if "corrig" in c.lower() or "voulu" in c.lower()), None)
            if not phrase or not corr:
                print(f"⚠️ {chemin} ignoré : il faut une colonne « écrite » et une colonne « corrigée » ou « voulue »")
                continue
            for ligne in lecteur:
                yield (ligne[phrase] or ""), (ligne[corr] or "")


def main():
    vus, train, validation, ignorees = set(), [], [], 0
    for phrase, correction in [*lire_json(), *lire_csv()]:
        phrase, correction = phrase.strip(), correction.strip()
        tokens, tags = etiqueter(phrase, correction)
        if not tokens or not mots(correction):
            ignorees += 1
            continue
        if (phrase, correction) in vus:
            continue
        vus.add((phrase, correction))
        ex = {"tokens": tokens, "ner_tags": tags, "source": phrase, "target": correction}
        # Répartition stable (~10 % en validation) : une même phrase reste du même côté
        h = int(hashlib.sha256(phrase.lower().encode()).hexdigest(), 16)
        (validation if h % 10 == 0 else train).append(ex)

    os.makedirs("bert", exist_ok=True)
    for nom, lot in (("train", train), ("validation", validation)):
        with open(f"bert/{nom}.jsonl", "w", encoding="utf-8") as f:
            f.writelines(json.dumps(e, ensure_ascii=False) + "\n" for e in lot)
    print(f"✅ {len(train)} phrases d'entraînement, {len(validation)} de validation, {ignorees} incomplètes ignorées")


if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    main()
