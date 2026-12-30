#!/usr/bin/env python3
"""Acha pé escorregando numa animação de caminhada ou corrida.

Entrada: JSON com a posição de cada pé, quadro a quadro, em metros:
  {"fps": 30, "chao": 0.0, "pes": {"esq": [[x, y, z], ...], "dir": [[x, y, z], ...]}}      (z para cima)
Um pé está APOIADO quando fica a menos de --altura do chão. Apoiado, ele não pode andar mais que --folga por quadro.
  scripts/pe_firme.py passos.json     sai 0 se está firme, 1 se escorrega (com a lista de quadros), 2 se o arquivo não serve
"""
import argparse, json, math, sys

def confere(d, altura=0.02, folga=0.004):
    """Devolve (escorregões, quadros apoiados). Escorregão = (pé, quadro, metros andados)."""
    ruins, apoiados = [], 0
    chao = d.get("chao", 0.0)
    for pe, pos in d["pes"].items():
        for q in range(1, len(pos)):
            a, b = pos[q - 1], pos[q]
            if a[2] - chao < altura and b[2] - chao < altura:
                apoiados += 1
                andou = math.hypot(b[0] - a[0], b[1] - a[1])
                if andou > folga: ruins.append((pe, q, round(andou, 4)))
    return ruins, apoiados

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("arquivo")
    ap.add_argument("--altura", type=float, default=0.02); ap.add_argument("--folga", type=float, default=0.004)
    a = ap.parse_args()
    try:
        ruins, apoiados = confere(json.load(open(a.arquivo)), a.altura, a.folga)
    except (OSError, ValueError, KeyError, IndexError, TypeError) as e:
        print(f"ERRO: não consegui ler {a.arquivo}: {e}"); sys.exit(2)
    if not apoiados:
        print("ERRO: nenhum pé encosta no chão. Confira a altura do chão e a unidade (metros)."); sys.exit(2)
    if ruins:
        print(f"ESCORREGA: {len(ruins)} de {apoiados} quadros com o pé apoiado")
        for pe, q, m in ruins[:20]: print(f"  pé {pe}, quadro {q}: andou {m*100:.1f} cm")
        sys.exit(1)
    print(f"FIRME: {apoiados} quadros com o pé apoiado, nenhum escorregão")
