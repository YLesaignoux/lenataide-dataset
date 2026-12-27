#!/usr/bin/env python3
"""Rassemble phrases/*.json dans phrases.jsonl (une paire par ligne)."""
import glob
import json

files = sorted(glob.glob("phrases/*.json"))
with open("phrases.jsonl", "w", encoding="utf-8") as out:
    for path in files:
        with open(path, encoding="utf-8") as f:
            d = json.load(f)
        out.write(json.dumps({"source": d["phrase"], "target": d["correction"], "classe": d.get("classe", "")}, ensure_ascii=False) + "\n")
print(f"{len(files)} paires écrites dans phrases.jsonl")
