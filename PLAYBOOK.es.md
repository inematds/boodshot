# Playbook: de la carpeta vacía a la primera escena 3D en código

**Qué vas a construir:** un entorno que convierte código en video 3D en tu Linux, una escena de prueba y su verificación.

```text
conversación → ficha → código de la escena → verificación → 3 imágenes de borrador → tu sí → render → video
```

**Antes de empezar:** Linux, `git`, `curl`, `unzip`, Python 3.10+, conda (o mamba/micromamba) y 2,5 GB libres. Todo gratis. Probado en Linux arm64 el 29/12/2026.

## El árbol de carpetas

```text
boodshot/
  skill/filme-3d-em-codigo/SKILL.md   guion que sigue la IA
  scripts/instalar.sh                 instala Bloodshot sin administrador
  scripts/pe_firme.py                 detecta pies que resbalan
  scripts/medir.py                    compara Bloodshot y Blender
  comparativo/xicara_blender.py       la escena de la comparativa en Blender
  filmes/passos_blender.py            muñeco caminando, mal y bien
  prova/                              videos y medida.json
  testes/test_kit.py                  pruebas del kit
```

## Paso 1. Descargar y verificar el kit (⚙️)

```bash
git clone https://github.com/inematds/boodshot && cd boodshot
export KIT=$PWD      # carpeta del kit
python3 -m unittest discover -s testes
```

Verifica: la última línea es `OK`.

## Paso 2. Instalar Bloodshot (⚙️)

```bash
scripts/instalar.sh
```

Verifica: aparece `CLEAN (150 frames, 0 findings, …)` y después `Pronto` (listo). El script crea una sola carpeta, con el compilador, las bibliotecas y la versión probada de Bloodshot.

## Paso 3. Ver la primera imagen 3D (⚙️)

```bash
source ~/.local/share/filme-3d-em-codigo/ambiente.sh
./scripts/bloodshot verify celadon
BLOODSHOT_SPP=8 ./target/celadon --size 640x360 --scale 1 --stills target/xicara --at f0,f57,f119
```

Verifica: `CLEAN (120 frames, …)` y tres archivos PNG en `target/xicara/`.

## Paso 4. Cambiar la escena sin volver a compilar (🧠)

```bash
./target/celadon --params
./target/celadon --still target/larga.png --at f57 --set key_width=4.8
```

Verifica: la sombra de la taza se ve más suave que en la imagen anterior.

## Paso 5. Hacer tu escena con la IA (🤖)

Instala la skill (`mkdir -p ~/.claude/skills && cp -r "$KIT/skill/filme-3d-em-codigo" ~/.claude/skills/`, desde la carpeta del kit), abre Claude Code y pega:

```text
Usa la skill filme-3d-em-codigo. Quiero una escena 3D de 6 segundos: [cuenta la escena a tu manera].
Completa la ficha conmigo, una pregunta a la vez. Muestra tres imágenes de borrador antes del render final.
```

Verifica: viste y aprobaste el borrador antes del video final.

## Paso 6. Personaje que camina (🤖)

Necesitas tener Blender instalado. Ejecuta el ejemplo en los dos modos:

```bash
cd "$KIT"
blender -b -P filmes/passos_blender.py -- --saida /tmp/ruim --modo escorrega --so-dados
python3 scripts/pe_firme.py /tmp/ruim/passos.json     # ESCORREGA (resbala): 39 de 47 fotogramas con el pie apoyado
blender -b -P filmes/passos_blender.py -- --saida /tmp/bom --modo travado --so-dados
python3 scripts/pe_firme.py /tmp/bom/passos.json      # FIRME: 55 fotogramas con el pie apoyado, ningún resbalón
```

## Paso 7. Comparar con Blender en tu computadora (⚙️, opcional)

```bash
source ~/.local/share/filme-3d-em-codigo/ambiente.sh
python3 "$KIT/scripts/medir.py" --bloodshot "$PWD" --casos bloodshot-cpu,blender-cpu --saida /tmp/medida
```

Verifica: una línea por motor, con los segundos por fotograma. Antes cierra otros programas pesados.

## Programación automática

No hay. El render solo se ejecuta cuando tú lo pides.

## Cuando algo falle

| Lo que aparece | Qué hacer |
|---|---|
| `errno 11 … verify canvas.c` | No es falta de memoria. Compila siempre después del `source …/ambiente.sh` |
| `Falta conda, mamba ou micromamba` (falta conda, mamba o micromamba) | Instala Miniforge: https://conda-forge.org/download/ |
| Blender: `Failed to execute compilation command` | Tu Blender no es compatible con tu tarjeta. Usa `--motor cpu` |
| `ERRO: nenhum pé encosta no chão` (ningún pie toca el suelo) | La altura del suelo o la unidad está mal en el JSON. Usa metros |

## Próximos pasos

Cambia la taza por un objeto tuyo: pide a la IA que copie `celadon.blood` con otro nombre y cambie solo el perfil de la pieza. Guía de la primera película: https://github.com/anomalyco/bloodshot/blob/dev/skills/bloodshot/references/first-film.md
