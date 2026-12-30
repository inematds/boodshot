"""Testes do kit, sem internet, sem GPU e sem Blender:  python3 -m unittest discover -s testes"""
import ast, json, math, re, subprocess, sys, tempfile, unittest
from pathlib import Path
R = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(R / "scripts"))
from pe_firme import confere

def anda(escorrega, n=20):
    """Pé apoiado 10 quadros, no ar 5, apoiado o resto. Se escorrega, anda 3 cm por quadro no chão."""
    p, x = [], 0.0
    for q in range(n):
        ar = 10 <= q < 15
        x += .2 if ar else (.03 if escorrega else 0)
        p.append([x, 0, .1 if ar else 0])
    return {"chao": 0, "pes": {"esq": p}}

class PeFirme(unittest.TestCase):
    def roda(self, texto):
        with tempfile.NamedTemporaryFile("w", suffix=".json") as f:
            f.write(texto); f.flush()
            return subprocess.run([sys.executable, R / "scripts/pe_firme.py", f.name], capture_output=True, text=True)
    def test_travado_passa(self): self.assertEqual(confere(anda(False))[0], [])
    def test_escorregao_aparece(self):
        ruins, _ = confere(anda(True)); self.assertGreater(len(ruins), 10); self.assertAlmostEqual(ruins[0][2], .03)
    def test_pe_no_ar_nao_conta(self):
        self.assertFalse([q for _, q, _ in confere(anda(True))[0] if 10 <= q <= 15])
    def test_diagonal(self):
        d = {"pes": {"d": [[0, 0, 0], [.03, .04, 0]]}}; self.assertAlmostEqual(confere(d)[0][0][2], .05)
    def test_saidas(self):
        self.assertEqual(self.roda(json.dumps(anda(False))).returncode, 0)
        self.assertEqual(self.roda(json.dumps(anda(True))).returncode, 1)
        self.assertEqual(self.roda("isto não é json").returncode, 2)
    def test_pe_que_nunca_encosta_nao_passa(self):
        d = {"chao": 0, "pes": {"e": [[0, 0, 1], [1, 0, 1]]}}; self.assertEqual(self.roda(json.dumps(d)).returncode, 2)

class Medida(unittest.TestCase):
    d = json.loads((R / "prova/medida.json").read_text())
    def test_medianas_batem(self):
        for n, c in self.d["casos"].items():
            if c.get("rodou") is False: self.assertTrue(c["motivo"]); continue
            v = sorted(c["por_quadro_s"]); m = len(v) // 2
            self.assertAlmostEqual(c["mediana_s"], v[m] if len(v) % 2 else (v[m-1] + v[m]) / 2, places=2, msg=n)
    def test_numeros_dos_textos_saem_da_medida(self):
        c = self.d["casos"]
        for a in ("README.md", "README.en.md", "README.es.md"):
            if not (R / a).exists(): continue
            t = (R / a).read_text()
            for k in ("bloodshot-cpu", "blender-cpu", "bloodshot-gpu"):
                n = f"{c[k]['mediana_s']:.1f}"
                self.assertTrue(n in t or n.replace(".", ",") in t, f"{a}: falta {k} = {n}")

class Arquivos(unittest.TestCase):
    def test_python_compila(self):
        for f in R.rglob("*.py"): ast.parse(f.read_text(), str(f))
    def test_shell_valido(self):
        self.assertEqual(subprocess.run(["bash", "-n", R / "scripts/instalar.sh"]).returncode, 0)
    def test_nada_pessoal(self):
        for f in R.rglob("*"):
            if f.is_file() and "handoffs" not in f.parts and f.suffix in {".md", ".py", ".sh", ".json", ".html"} and ".git" not in f.parts and f != Path(__file__).resolve():
                self.assertNotRegex(f.read_text(), r"/home/[a-z]+/|scratchpad|@gmail", str(f))
    def test_links_locais_existem(self):
        for f in R.glob("*.md"):
            for l in re.findall(r"\]\((?!https?:|#|mailto:)([^)#]+)", f.read_text()):
                self.assertTrue((R / l).exists(), f"{f.name}: {l}")

if __name__ == "__main__": unittest.main()
