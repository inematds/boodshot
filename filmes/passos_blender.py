"""Boneco andando no Blender, só com código, em duas versões: pé escorregando e pé travado.

  blender -b -P filmes/passos_blender.py -- --saida /tmp/passos --modo travado [--quadros 48] [--res 960x540] [--so-dados]
Grava passos.json (para o scripts/pe_firme.py) e um PNG por quadro.
As quatro regras do modo travado: pé apoiado não sai do lugar; tronco inclina para a frente;
braço balança ao contrário da perna; cabeça fica na mesma altura.
"""
import argparse, json, math, os, sys
import bpy
from mathutils import Vector
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser()
ap.add_argument("--saida", default="/tmp/passos"); ap.add_argument("--modo", choices=["escorrega", "travado"], default="travado")
ap.add_argument("--quadros", type=int, default=48); ap.add_argument("--res", default="960x540"); ap.add_argument("--so-dados", action="store_true")
a = ap.parse_args(argv); os.makedirs(a.saida, exist_ok=True)
FPS, CICLO, VEL, COXA, CANELA = 30, 24, 1.5, .46, .46      # um ciclo = 2 passos em 0,8 s; 1,5 m/s
PASSADA = VEL * CICLO / FPS; APOIO = .6; TORNOZELO = .06; QUADRIL = .895
travado = a.modo == "travado"

def pe(q, fase):
    """Posição do tornozelo (x para a frente, z para cima)."""
    t = q / CICLO + fase; n, u = math.floor(t), t - math.floor(t)
    if travado:
        # o pé pousa num ponto do chão e fica nele até desencostar; depois voa até o próximo ponto
        casa = (n - fase) * PASSADA + PASSADA * APOIO / 2
        if u < APOIO: return casa, TORNOZELO
        v = (u - APOIO) / (1 - APOIO); s = v * v * (3 - 2 * v)
        return casa + PASSADA * s, TORNOZELO + .13 * math.sin(math.pi * v)
    # versão comum: a perna só balança para lá e para cá e o corpo anda por cima, sem combinar
    x = VEL * q / FPS + .26 * math.cos(2 * math.pi * u)
    return x, TORNOZELO + max(0, .13 * math.sin(2 * math.pi * (u - .5)))

bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
def mat(n, c, r=.5):
    m = bpy.data.materials.new(n); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"].inputs
    b["Base Color"].default_value = (*c, 1); b["Roughness"].default_value = r; return m
CORPO, PE, CHAO, LINHA = mat("corpo", (.86, .84, .78)), mat("pe", (.95, .55, .02), .4), mat("chao", (.03, .035, .045), .8), mat("linha", (.35, .36, .4), .8)
def liso(o, m):
    o.data.materials.append(m); [setattr(f, "use_smooth", True) for f in o.data.polygons]; return o
def barra(r, m):
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=r, depth=1); return liso(bpy.context.object, m)
def bola(r, m):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=r); return liso(bpy.context.object, m)
def liga(o, p, q, f):
    p, q = Vector(p), Vector(q); d = q - p
    o.location = (p + q) / 2; o.scale = (1, 1, d.length); o.rotation_mode = "QUATERNION"; o.rotation_quaternion = d.to_track_quat("Z", "Y")
    for c in ("location", "scale", "rotation_quaternion"): o.keyframe_insert(c, frame=f)
def poe(o, p, f): o.location = p; o.keyframe_insert("location", frame=f)
def dobra(A, B, l1, l2, lado):
    """Joelho ou cotovelo: ponto que fecha os dois ossos entre A e B no plano xz."""
    d = B - A; k = min(d.length, l1 + l2 - 1e-4); d = d.normalized() * k
    h = math.sqrt(max(0, l1 * l1 - (k / 2) ** 2)); n = Vector((d.z, 0, -d.x)).normalized() * lado
    return A + d / 2 + n * h

bpy.ops.mesh.primitive_plane_add(size=60); liso(bpy.context.object, CHAO)
for i in range(-4, 16):                                         # riscos no chão: é neles que se vê o escorregão
    bpy.ops.mesh.primitive_cube_add(size=1, location=(i * .5, 0, .001)); o = bpy.context.object; o.scale = (.015, 2.2, .002); liso(o, LINHA)
pecas = {}
for s in ("esq", "dir"):
    pecas[s] = dict(coxa=barra(.065, CORPO), canela=barra(.05, CORPO), joelho=bola(.066, CORPO), quadril=bola(.068, CORPO), sola=barra(.05, PE), calc=bola(.055, PE), ponta=bola(.05, PE),
                    braco=barra(.042, CORPO), ante=barra(.036, CORPO), cotov=bola(.043, CORPO), mao=bola(.05, CORPO), ombro=bola(.055, CORPO))
tronco, pescoco, cabeca, bacia = barra(.13, CORPO), barra(.05, CORPO), bola(.13, CORPO), bola(.13, CORPO)
dados = {"fps": FPS, "chao": TORNOZELO, "modo": a.modo, "pes": {"esq": [], "dir": []}}
cam = bpy.data.cameras.new("c"); oc = bpy.data.objects.new("c", cam); sc.collection.objects.link(oc); sc.camera = oc; cam.lens = 42
for q in range(a.quadros):
    x = VEL * q / FPS; f = q + 1
    sobe = .012 * math.cos(4 * math.pi * q / CICLO) if travado else .035 * math.cos(4 * math.pi * q / CICLO)
    H = Vector((x, 0, QUADRIL + sobe)); incl = math.radians(8 if travado else 0)
    O = H + Vector((math.sin(incl), 0, math.cos(incl))) * .52
    liga(tronco, H, O, f); poe(bacia, H, f)
    topo = O + Vector((.03, 0, .27)); topo.z = 1.69 if travado else topo.z
    liga(pescoco, O, topo, f); poe(cabeca, topo, f)
    for s, fase, y in (("esq", 0., .1), ("dir", .5, -.1)):
        px, pz = pe(q, fase); dados["pes"][s].append([round(px, 5), y, round(pz, 5)])
        P, A, B = pecas[s], H + Vector((0, y, 0)), Vector((px, y, pz)); J = dobra(A, B, COXA, CANELA, -1)
        liga(P["coxa"], A, J, f); liga(P["canela"], J, B, f); poe(P["joelho"], J, f); poe(P["quadril"], A, f)
        ponta = B + Vector((.17, 0, -.01)); liga(P["sola"], B, ponta, f); poe(P["calc"], B, f); poe(P["ponta"], ponta, f)
        bal = (-.55 if travado else -.08) * math.cos(2 * math.pi * (q / CICLO + fase))   # contrário da perna do mesmo lado
        S = O + Vector((0, y * 2.1, -.03)); C = S + Vector((math.sin(bal), 0, -math.cos(bal))) * .29
        M = C + Vector((math.sin(bal + .7), 0, -math.cos(bal + .7))) * .26
        liga(P["braco"], S, C, f); liga(P["ante"], C, M, f); poe(P["cotov"], C, f); poe(P["mao"], M, f); poe(P["ombro"], S, f)
    oc.location = (x + .3, -4.3, 1.15); oc.rotation_euler = (Vector((x + .05, 0, .88)) - oc.location).to_track_quat("-Z", "Y").to_euler()
    oc.keyframe_insert("location", frame=f)
json.dump(dados, open(f"{a.saida}/passos.json", "w"))
if not a.so_dados:
    for loc, e, t, c in (((-2, -3, 4), 420, 2.5, (1, .95, .88)), ((4, 3, 3), 500, 2, (.45, .65, 1))):
        l = bpy.data.lights.new("l", "AREA"); l.energy, l.size, l.color = e, t, c
        o = bpy.data.objects.new("l", l); sc.collection.objects.link(o); o.location = loc
        o.rotation_euler = (Vector((1, 0, .8)) - o.location).to_track_quat("-Z", "Y").to_euler(); 
    w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.03, .035, .045, 1)
    r = sc.render; r.engine = "CYCLES"; sc.cycles.samples = 24; sc.cycles.use_denoising = False
    r.resolution_x, r.resolution_y = map(int, a.res.split("x")); r.fps = FPS; r.use_persistent_data = True
    sc.view_settings.view_transform = "AgX"; r.filepath = f"{a.saida}/q_"; sc.frame_start, sc.frame_end = 1, a.quadros
    bpy.ops.render.render(animation=True)
