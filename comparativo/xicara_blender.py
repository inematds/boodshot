"""A mesma xícara do exemplo Celadon (Bloodshot), montada no Blender só com código.

Serve para comparar os dois motores com a MESMA cena: perfil, câmera, luzes, resolução e amostras.
Uso:
  blender -b -P comparativo/xicara_blender.py -- --saida /tmp/x/q_ --quadros 0:12 --res 1920x1080 --amostras 48 --motor gpu
Grava um PNG por quadro e imprime uma linha JSON com o tempo de cada um.
A cena original é do projeto anomalyco/bloodshot (licença MIT); aqui os números foram reescritos em Python.
"""
import argparse, json, math, sys, time
import bpy
from mathutils import Matrix, Vector

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser()
ap.add_argument("--saida", default="/tmp/xicara/q_")
ap.add_argument("--quadros", default="57", help="um quadro (57), lista (0,57) ou faixa (0:12, sem o último)")
ap.add_argument("--res", default="1920x1080")
ap.add_argument("--amostras", type=int, default=48)
ap.add_argument("--motor", choices=["cpu", "gpu"], default="cpu")
a = ap.parse_args(argv)
if ":" in a.quadros:
    ini, fim = map(int, a.quadros.split(":")); QUADROS = list(range(ini, fim))
else:
    QUADROS = [int(q) for q in a.quadros.split(",")]

def P(x, y, z):            # Bloodshot: y para cima. Blender: z para cima.
    return Vector((x, -z, y))

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

def material(nome, cor, rug, metal=0.0, ior=1.46, verniz=0.0, verniz_rug=0.0):
    m = bpy.data.materials.new(nome); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"].inputs
    b["Base Color"].default_value = (*cor, 1); b["Roughness"].default_value = rug
    b["Metallic"].default_value = metal; b["IOR"].default_value = ior
    b["Coat Weight"].default_value = verniz; b["Coat Roughness"].default_value = verniz_rug
    b["Coat IOR"].default_value = 1.49
    return m

def malha(nome, verts, faces, mat):
    me = bpy.data.meshes.new(nome); me.from_pydata(verts, [], faces); me.validate(); me.update()
    for f in me.polygons: f.use_smooth = True
    ob = bpy.data.objects.new(nome, me); ob.data.materials.append(mat)
    sc.collection.objects.link(ob); return ob

PERFIL = [(0, .064), (.48, .064), (.52, .048), (.54, .003), (.55, 0), (.61, 0), (.62, .008), (.627, .077),
          (.66, .114), (.733, .16), (.815, .26), (.90, .40), (.97, .59), (1.011, .82), (1.036, 1.06), (1.051, 1.275),
          (1.049, 1.287), (1.042, 1.297), (1.028, 1.304), (1.013, 1.302), (1.002, 1.294), (.996, 1.28), (.979, 1.061),
          (.95, .83), (.901, .61), (.839, .45), (.758, .33), (.672, .255), (.56, .204), (.41, .179), (.27, .172), (0, .172)]
N = 144

def torno(perfil, fechado=False):
    v = [P(r * math.cos(2*math.pi*j/N), h, r * math.sin(2*math.pi*j/N)) for r, h in perfil for j in range(N)]
    k = len(perfil); f = []
    for i in range(k if fechado else k - 1):
        for j in range(N):
            n, i2 = (j + 1) % N, (i + 1) % k
            f.append((i*N + j, i*N + n, i2*N + n, i2*N + j))
    return v, f

malha("xicara", *torno(PERFIL), material("esmalte", (.219, .415, .36), .4, verniz=.36, verniz_rug=.215))
# anel de cobre no pé
anel = [(.611, .0365), (.644, .0365), (.644, .0735), (.611, .0735)]
malha("anel", *torno(anel, True), material("cobre", (.76, .39, .122), .23, metal=1.0))
# fundo infinito: piso, curva e parede
v, f = [], []
for i in range(51):
    ang = min(max((i - 1) / 48, 0), 1) * math.pi / 2
    y = 12.0 if i == 50 else 3.6 * (1 - math.cos(ang))
    z = 10.0 if i == 0 else -8.0 + 3.6 * (1 - math.sin(ang))
    v += [P(-15, y, z), P(15, y, z)]
    if i: f.append((2*i - 2, 2*i - 1, 2*i + 1, 2*i))
malha("fundo", v, f, material("fundo", (.029, .038, .057), .69, ior=1.5))

def luz(centro, larg, alt, fluxo):
    pico = max(fluxo)
    d = bpy.data.lights.new("luz", "AREA"); d.shape = "RECTANGLE"; d.size, d.size_y = larg, alt
    d.energy = pico; d.color = [c / pico for c in fluxo]      # W -> radiância = W / (pi * área), igual ao Bloodshot
    ob = bpy.data.objects.new("luz", d); sc.collection.objects.link(ob)
    alvo = P(0, .78, 0); ob.location = centro
    ob.rotation_euler = (alvo - centro).to_track_quat("-Z", "Y").to_euler(); ob.visible_camera = False

luz(P(-2.85, 4.12, 2.45), 2.9, 3.85, (159, 146, 116))
luz(P(2.89, 3.38, -1.09), .83, 3.43, (91, 105, 128))
mundo = bpy.data.worlds.new("m"); sc.world = mundo; mundo.use_nodes = True
mundo.node_tree.nodes["Background"].inputs[0].default_value = (.032, .038, .043, 1)

cam = bpy.data.cameras.new("cam"); oc = bpy.data.objects.new("cam", cam); sc.collection.objects.link(oc); sc.camera = oc
cam.sensor_fit = "VERTICAL"; cam.sensor_height = 24; cam.lens = 49
cam.dof.use_dof = True

def bezier(u, x1=.38, y1=0., x2=.21, y2=1.):
    lo, hi = 0., 1.
    for _ in range(40):
        t = (lo + hi) / 2
        x = 3*(1-t)**2*t*x1 + 3*(1-t)*t*t*x2 + t**3
        lo, hi = (t, hi) if x < u else (lo, t)
    return 3*(1-t)**2*t*y1 + 3*(1-t)*t*t*y2 + t**3

def camera(q):
    u = bezier(min(max((q / 60 - .22) / 1.48, 0), 1))
    olho, mira = P(-1.67 + 2.96*u, 1.91 + 1.16*u, 5.58 - 1.28*u), P(0, .595 + .084*u, 0)
    frente = (mira - olho).normalized()
    oc.matrix_world = Matrix.Translation(olho) @ frente.to_track_quat("-Z", "Y").to_matrix().to_4x4()
    radial = Vector((olho.x, olho.y, 0)).normalized()
    cam.dof.focus_distance = (radial * 1.024 + Vector((0, 0, 1.30)) - olho).dot(frente)
    # raio da pupila = distância focal / (2 * f). No Blender a lente está em mm e a cena em metros:
    # 49 mm = 0,049 m, dez vezes menor que os 0,49 da cena; por isso o f/5.6 vira 0,56 aqui.
    cam.dof.aperture_fstop = .56

for q in range(max(0, min(QUADROS) - 1), max(QUADROS) + 2):   # chaves para o borrão de movimento
    camera(q)
    oc.keyframe_insert("location", frame=q); oc.rotation_mode = "QUATERNION"
    oc.rotation_quaternion = oc.matrix_world.to_quaternion(); oc.keyframe_insert("rotation_quaternion", frame=q)
    cam.dof.keyframe_insert("focus_distance", frame=q)

r = sc.render; r.engine = "CYCLES"; r.fps = 60
r.resolution_x, r.resolution_y = map(int, a.res.split("x")); r.resolution_percentage = 100
r.use_motion_blur = True; r.motion_blur_shutter = .5; r.use_persistent_data = True
r.image_settings.file_format = "PNG"
c = sc.cycles; c.samples = a.amostras; c.use_adaptive_sampling = False; c.max_bounces = 5
c.diffuse_bounces = c.glossy_bounces = 5
# O Blender de algumas distribuições (Ubuntu, por exemplo) vem sem o removedor de ruído: a medida diz qual foi usado.
try:
    c.denoiser = "OPENIMAGEDENOISE"; c.use_denoising = True; ruido = "OIDN"
except TypeError:
    c.use_denoising = False; ruido = "nenhum"
sc.view_settings.view_transform = "AgX"; sc.view_settings.exposure = math.log2(1.15)
aparelho = "CPU"
if a.motor == "gpu":
    pr = bpy.context.preferences.addons["cycles"].preferences
    pr.compute_device_type = "CUDA"; pr.get_devices()
    gpus = [d for d in pr.devices if d.type == "CUDA"]
    if not gpus: sys.exit("ERRO: o Blender não achou GPU CUDA; use --motor cpu")
    for d in pr.devices: d.use = d.type == "CUDA"
    c.device = "GPU"; aparelho = gpus[0].name

tempos = []
for q in QUADROS:
    sc.frame_set(q); r.filepath = f"{a.saida}{q:04d}.png"
    t = time.time(); bpy.ops.render.render(write_still=True); tempos.append(round(time.time() - t, 3))
print("MEDIDA " + json.dumps({"motor": "blender-cycles", "versao": bpy.app.version_string, "aparelho": aparelho,
      "res": a.res, "amostras": a.amostras, "denoiser": ruido, "quadros": QUADROS, "segundos": tempos}))
