#!/usr/bin/env python3
"""Mede Bloodshot e Blender na MESMA cena (a xícara), em GPU e CPU, e grava prova/medida.json.

Uso: scripts/medir.py --bloodshot <pasta do repositório> [--casos bloodshot-gpu,blender-gpu,...] [--res 1920x1080]
Cada caso faz poucos quadros; o tempo por quadro é a mediana SEM o primeiro (que inclui carregar o motor).
Os casos rodam um de cada vez: juntos, um roubaria máquina do outro e o número sairia errado.
"""
import argparse, json, os, platform, re, statistics, subprocess, sys, time
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ap = argparse.ArgumentParser()
ap.add_argument("--bloodshot", required=True, help="pasta do anomalyco/bloodshot com target/celadon compilado")
ap.add_argument("--casos", default="bloodshot-gpu,blender-gpu,bloodshot-cpu,blender-cpu")
ap.add_argument("--res", default="1920x1080")
ap.add_argument("--amostras", type=int, default=48)
ap.add_argument("--quadros-gpu", type=int, default=8)
ap.add_argument("--quadros-cpu", type=int, default=3)
ap.add_argument("--saida", default=str(RAIZ / "prova"))
a = ap.parse_args()
saida = Path(a.saida); saida.mkdir(parents=True, exist_ok=True)
INICIO = 40   # trecho com a câmera em movimento

def roda(cmd, env=None, cwd=None):
    """Executa e devolve [(instante, linha)], com o relógio lido quando cada linha chega."""
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, env=env, cwd=cwd)
    linhas = [(time.time(), l.rstrip()) for l in p.stdout]
    if p.wait() != 0:
        sys.exit(f"ERRO em {' '.join(map(str, cmd))}\n" + "\n".join(l for _, l in linhas[-15:]))
    return linhas

def bloodshot(motor, n):
    env = dict(os.environ, BLOODSHOT_TRACE="wgpu" if motor == "gpu" else "cpu", BLOODSHOT_SPP=str(a.amostras), BLOODSHOT_GPU_INFO="1")
    t0 = time.time()
    ls = roda(["./target/celadon", "--render", str(saida / f"bloodshot-{motor}.mp4"), "--size", a.res, "--scale", "1", "--no-verify",
               "--from", f"f{INICIO}", "--to", f"f{INICIO + n}"], env, a.bloodshot)
    total = time.time() - t0
    marcas = [int(m[1] or m[2]) / 1000 for _, l in ls if (m := re.search(r"render: frame \d+/\d+ .*?(\d+) ms\)|frames \[.*?in (\d+) ms", l))]
    ap_ = next((m[1] for _, l in ls if (m := re.search(r"compute: (.+?), type", l))), None)
    if motor == "gpu" and not any("trace: wgpu" in l for _, l in ls):
        sys.exit("ERRO: o Bloodshot não usou a GPU")
    if len(marcas) < n: sys.exit(f"ERRO: esperava {n} marcas de tempo, vieram {len(marcas)}")
    return {"aparelho": ap_ if motor == "gpu" else "CPU", "denoiser": "do próprio motor", "parede_s": round(total, 2),
            "por_quadro_s": [round(b - c, 3) for c, b in zip(marcas, marcas[1:])]}

def blender(motor, n):
    t0 = time.time()
    ls = roda(["blender", "-b", "-P", str(RAIZ / "comparativo/xicara_blender.py"), "--", "--saida", str(saida / f"blender-{motor}_"),
               "--quadros", f"{INICIO}:{INICIO + n}", "--res", a.res, "--amostras", str(a.amostras), "--motor", motor],
              {k: v for k, v in os.environ.items() if k not in ("LD_LIBRARY_PATH", "LIBRARY_PATH")})
    total = time.time() - t0
    m = next((json.loads(l[7:]) for _, l in ls if l.startswith("MEDIDA ")), None)
    if not m: sys.exit("ERRO: o Blender não imprimiu a medida\n" + "\n".join(l for _, l in ls[-15:]))
    return {"aparelho": m["aparelho"], "versao": m["versao"], "denoiser": m["denoiser"], "parede_s": round(total, 2), "por_quadro_s": m["segundos"][1:]}

arq = saida / "medida.json"
dados = json.loads(arq.read_text()) if arq.exists() else {}
dados.update({"data": time.strftime("%Y-%m-%d"), "maquina": f"{platform.system()} {platform.machine()}, {os.cpu_count()} núcleos",
              "cena": "xícara (Celadon), com borrão de movimento", "res": a.res, "amostras": a.amostras})
for caso in a.casos.split(","):
    motor, onde = caso.split("-"); carga = round(os.getloadavg()[0], 1)
    r = {"bloodshot": bloodshot, "blender": blender}[motor](onde, a.quadros_gpu if onde == "gpu" else a.quadros_cpu)
    r["mediana_s"] = round(statistics.median(r["por_quadro_s"]), 3)
    r["carga_antes"] = carga
    dados.setdefault("casos", {})[caso] = r
    arq.write_text(json.dumps(dados, ensure_ascii=False, indent=1))
    print(f"{caso:14s} {r['mediana_s']:8.3f} s por quadro  (parede {r['parede_s']} s, {r['aparelho']}, denoiser {r['denoiser']})", flush=True)
