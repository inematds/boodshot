# Playbook: from an empty folder to your first 3D scene in code

**What you will build:** an environment that turns code into 3D video on your Linux machine, a test scene, and a check of that scene.

```text
conversation → brief → scene code → verification → 3 draft images → your approval → render → video
```

**Before you start:** Linux, `git`, `curl`, `unzip`, Python 3.10+, conda (or mamba/micromamba), and 2.5 GB free. All free of charge. Tested on Linux arm64 on December 29, 2026.

## The folder tree

```text
boodshot/
  skill/filme-3d-em-codigo/SKILL.md   script the AI follows
  scripts/instalar.sh                 installs Bloodshot without administrator rights
  scripts/pe_firme.py                 finds sliding feet
  scripts/medir.py                    compares Bloodshot and Blender
  comparativo/xicara_blender.py       the comparison scene in Blender
  filmes/passos_blender.py            walking figure, wrong and right
  prova/                              videos and medida.json
  testes/test_kit.py                  kit tests
```

## Step 1. Download and check the kit (⚙️)

```bash
git clone https://github.com/inematds/boodshot && cd boodshot
export KIT=$PWD      # kit folder
python3 -m unittest discover -s testes
```

Check: the last line is `OK`.

## Step 2. Install Bloodshot (⚙️)

```bash
scripts/instalar.sh
```

Check: you see `CLEAN (150 frames, 0 findings, …)` and then `Pronto` ("Done"). The script creates a single folder, with the compiler, libraries, and the tested version of Bloodshot.

## Step 3. See your first 3D image (⚙️)

```bash
source ~/.local/share/filme-3d-em-codigo/ambiente.sh
./scripts/bloodshot verify celadon
BLOODSHOT_SPP=8 ./target/celadon --size 640x360 --scale 1 --stills target/xicara --at f0,f57,f119
```

Check: `CLEAN (120 frames, …)` and three PNG files in `target/xicara/`.

## Step 4. Change the scene without recompiling (🧠)

```bash
./target/celadon --params
./target/celadon --still target/larga.png --at f57 --set key_width=4.8
```

Check: the cup's shadow is softer than in the previous image.

## Step 5. Make your own scene with the AI (🤖)

Install the skill (`mkdir -p ~/.claude/skills && cp -r "$KIT/skill/filme-3d-em-codigo" ~/.claude/skills/`, from the kit folder), open Claude Code, and paste:

```text
Use the filme-3d-em-codigo skill. I want a 6-second 3D scene: [describe the scene in your own words].
Fill in the brief with me, one question at a time. Show three draft images before the final render.
```

Check: you saw and approved the draft before the final video.

## Step 6. A character that walks (🤖)

Requires Blender to be installed. Run the example in both modes:

```bash
cd "$KIT"
blender -b -P filmes/passos_blender.py -- --saida /tmp/ruim --modo escorrega --so-dados
python3 scripts/pe_firme.py /tmp/ruim/passos.json     # ESCORREGA (sliding): 39 of 47 frames with a planted foot
blender -b -P filmes/passos_blender.py -- --saida /tmp/bom --modo travado --so-dados
python3 scripts/pe_firme.py /tmp/bom/passos.json      # FIRME (steady): 55 frames with a planted foot, no sliding
```

## Step 7. Compare with Blender on your computer (⚙️, optional)

```bash
source ~/.local/share/filme-3d-em-codigo/ambiente.sh
python3 "$KIT/scripts/medir.py" --bloodshot "$PWD" --casos bloodshot-cpu,blender-cpu --saida /tmp/medida
```

Check: one line per engine, with the seconds per frame. Close other heavy programs first.

## Scheduling

There is none. Rendering only runs when you ask for it.

## When something goes wrong

| What you see | What to do |
|---|---|
| `errno 11 … verify canvas.c` | It is not a lack of memory. Always compile after running `source …/ambiente.sh` |
| `Falta conda, mamba ou micromamba` ("conda, mamba, or micromamba is missing") | Install Miniforge: https://conda-forge.org/download/ |
| Blender: `Failed to execute compilation command` | Your Blender does not support your graphics card. Use `--motor cpu` |
| `ERRO: nenhum pé encosta no chão` ("ERROR: no foot touches the ground") | The ground height or the unit is wrong in the JSON. Use meters |

## Next steps

Swap the cup for an object of your own: ask the AI to copy `celadon.blood` under another name and change only the profile of the piece. First film guide: https://github.com/anomalyco/bloodshot/blob/dev/skills/bloodshot/references/first-film.md
