# Bloodshot in Practice

[![Bloodshot in Practice](guia/assets/banner-en.jpg)](https://inematds.github.io/boodshot/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

**Bloodshot in Practice** is a free kit for making 3D scenes by talking to your AI, without opening a 3D program. Bloodshot is a film studio where the whole scene is written in code. It is built in Blood, a new language from the OpenCode team. The kit installs Bloodshot on Linux, teaches your AI to direct the scene and lets you use Blender when it is the better choice. You need a computer running Linux or a Mac with an Apple chip (on Windows, go through Blender) and Claude Code or Codex.

## 📖 User guide

Full guide: **https://inematds.github.io/boodshot/guia/en/** · Build from scratch: **[PLAYBOOK.en.md](PLAYBOOK.en.md)**

## Ask your AI

Open Claude Code or Codex in a folder of your own and paste:

```text
I want to make a 3D scene by talking with you. Use the kit https://github.com/inematds/boodshot.
First read the README and the skill in skill/filme-3d-em-codigo/SKILL.md and explain to me, in plain language, what the kit does and what it does not promise. Don't install anything before I say yes.
Then ask me what scene I want, one question at a time, and tell me whether it's better to use Bloodshot or Blender, and why.
Before the final video, show me a draft with three images: beginning, middle and end. Only do the final render after I say yes.
```

## How much it costs

The guide, the kit, Bloodshot and Blender are free. Rendering runs on your computer, with no charge per video. You need to already have a Claude Code or Codex subscription: the conversation counts toward your plan's usage limit. Check the price on the official website.

## What's in the kit

This kit helps you turn a moment that is hard to film into a 3D scene. For that, you get:

- **[Directing skill](skill/filme-3d-em-codigo/SKILL.md)**: the script your AI follows, from the conversation to the finished video.
- **[Linux installer](scripts/instalar.sh)**: puts Bloodshot in a single folder, without an administrator password, and tests it at the end.
- **[Foot checker](scripts/pe_firme.py)**: finds the foot that slides when the character walks.
- **[Mountain in the notebook](filmes/montanha_caderno.blood)**: the scene code from our full test ([video](prova/montanha-caderno.mp4)).
- **Vertical scenes, for Shorts**: the [mountain](filmes/montanha_vertical.blood) ([video](prova/montanha-vertical.mp4), 5 s) and the [drop of varnish](filmes/gota_vertical.blood) ([video](prova/gota-vertical.mp4), 4 s). The drop was made with animated shapes, without liquid simulation.
- **[Walking figure](filmes/passos_blender.py)**: the same walk done wrong and right, so you can see the difference ([video](prova/caminhada-lado-a-lado.mp4)).
- **[The same scene in Blender](comparativo/xicara_blender.py)** and the **[meter](scripts/medir.py)**: to compare the two on your computer.
- **[Playbook](PLAYBOOK.en.md)** and **[tests](testes/test_kit.py)**: how to build everything from scratch and check it.

## The full test

[![Mountain emerging from a notebook, made with code only](guia/assets/montanha.jpg)](prova/montanha-caderno.mp4)

An AI session that didn't know the kit received only the request and this scene: an open notebook on a dark table, from which a snowy mountain rises. It got to the 7-second video at 1920x1080, 30 frames per second.

- 2 code errors, both before the first image.
- 18 image rounds: 12 up to the first draft and 6 after a request for adjustments.
- About 34 minutes of AI work, plus 10 minutes of rendering on the graphics card.
- The kit had gaps: it didn't say how to activate the environment, where to save the scene, or how to measure the time. We fixed them after the test.

It was a single scene, on a single machine, and the one who approved the draft was also an AI, playing the role of the person.

## What we measured

The same teacup, at 1920x1080, with 48 samples per point, on a Linux computer with an NVIDIA GB10 chip, on December 29, 2026:

| Engine | Where it ran | Seconds per frame |
|---|---|---|
| Bloodshot 0.1 | Processor | 14.9 |
| Blender 4.0.2 | Processor | 22.3 |
| Bloodshot 0.1 | Graphics card | 2.4 |
| Blender 4.0.2 | Graphics card | did not run here |

On the processor, Bloodshot was about 1.5 times faster. This is a simple scene on a single machine, with few frames: it does not hold as a general rule. Ubuntu's Blender has no ready-made support for this card, so we can't say which one wins on it. This Blender package also came without the denoiser, which Bloodshot uses. Full data: [prova/medida.json](prova/medida.json).

## Official links

- Bloodshot: https://github.com/anomalyco/bloodshot
- Blood, the language: https://github.com/anomalyco/blood and https://blood-lang.org
- Skill: https://github.com/anomalyco/bloodshot/blob/dev/skills/bloodshot/SKILL.md
- Releases: https://github.com/anomalyco/bloodshot/releases · https://github.com/anomalyco/blood/releases
- Blender: https://www.blender.org

---

## Technical installation

Prerequisites on Linux: `git`, `curl`, `unzip`, Python 3.10 or newer and conda, mamba or micromamba. Tested on Linux arm64. On Linux x86_64 the installer uses the equivalent packages, but it has not been tested. On a Mac with an Apple chip the official route is `brew install anomalyco/tap/bloodshot`, also not tested by us.

```bash
git clone https://github.com/inematds/boodshot && cd boodshot && export KIT=$PWD
python3 -m unittest discover -s testes      # kit tests, no internet needed
scripts/instalar.sh                         # about 2.5 GB in ~/.local/share/filme-3d-em-codigo
source ~/.local/share/filme-3d-em-codigo/ambiente.sh
./scripts/bloodshot verify celadon          # expected: CLEAN
./target/celadon --still target/xicara.png --at f57

# the scene from the full test
mkdir -p src/examples/studies && cp "$KIT/filmes/montanha_caderno.blood" src/examples/studies/
./scripts/bloodshot verify montanha_caderno      # expected: CLEAN (210 frames, …)
```

To use the skill in Claude Code, copy the folder: `mkdir -p ~/.claude/skills && cp -r "$KIT/skill/filme-3d-em-codigo" ~/.claude/skills/`. To uninstall, delete the installer's folder.

## The process, from start to finish

1. 🧠 You describe the scene; the AI fills in the skill's scene sheet and you approve it.
2. 🤖 The AI chooses the engine and, if needed, runs `scripts/instalar.sh` once you say yes.
3. 🤖 It writes the scene and generates three draft images.
4. 🧠 You say what to change, until you approve.
5. ⚙️ A walking character goes through `python3 scripts/pe_firme.py passos.json` until it reports `FIRME`.
6. ⚙️ Final render and frame check.

## Known issues

- **`errno 11 (Resource temporarily unavailable): verify canvas.c`** when compiling: the message is misleading, it is not a lack of resources. It happened here when the headers came from a folder the compiler doesn't know about. The installer already puts everything in the right folder.
- **`MESA: error` / `TU: error … VK_ERROR_INCOMPATIBLE_DRIVER` messages on Linux**: they showed up here and the image came out normal.
- **Bloodshot and Blood change quickly**: the installer pins the tested version. For another one, use `BLOODSHOT_REF=<commit>`.

[MIT](LICENSE) license. Third-party notices in [AVISOS.md](AVISOS.md).
