#!/usr/bin/env python3
"""Baixa as imagens listadas em fontes.csv para dados/imagens/.
Rode na sua maquina: python dados/baixar_imagens.py
Todas as imagens sao CC0 (The Met Open Access)."""
import csv, os, urllib.request
BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "imagens"); os.makedirs(OUT, exist_ok=True)
with open(os.path.join(BASE, "fontes.csv"), encoding="utf-8") as f:
    for row in csv.DictReader(f):
        dest = os.path.join(OUT, row["arquivo"])
        if os.path.exists(dest):
            continue
        print("baixando", row["arquivo"], "-", row["titulo"])
        req = urllib.request.Request(row["imagem_url"], headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=60) as r, open(dest, "wb") as out:
            out.write(r.read())
print("Concluido. Rode o notebook 01 para redimensionar 512x512 e legendar.")
