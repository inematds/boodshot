# Playbook: da pasta vazia à primeira cena 3D em código

**O que você vai construir:** um ambiente que transforma código em vídeo 3D no seu Linux, uma cena de teste e a conferência dela.

```text
conversa → ficha → código da cena → verificação → 3 imagens de rascunho → seu sim → render → vídeo
```

**Antes de começar:** Linux, `git`, `curl`, `unzip`, Python 3.10+, conda (ou mamba/micromamba) e 2,5 GB livres. Tudo grátis. Testado em Linux arm64 em 29/12/2026.

## A árvore de pastas

```text
boodshot/
  skill/filme-3d-em-codigo/SKILL.md   roteiro que a IA segue
  scripts/instalar.sh                 instala o Bloodshot sem administrador
  scripts/pe_firme.py                 acha pé escorregando
  scripts/medir.py                    compara Bloodshot e Blender
  comparativo/xicara_blender.py       a cena do comparativo no Blender
  filmes/passos_blender.py            boneco andando, errado e certo
  prova/                              vídeos e medida.json
  testes/test_kit.py                  testes do kit
```

## Passo 1. Baixar e conferir o kit (⚙️)

```bash
git clone https://github.com/inematds/boodshot && cd boodshot
export KIT=$PWD      # pasta do kit
python3 -m unittest discover -s testes
```

Confere: a última linha é `OK`.

## Passo 2. Instalar o Bloodshot (⚙️)

```bash
scripts/instalar.sh
```

Confere: aparece `CLEAN (150 frames, 0 findings, …)` e depois `Pronto`. O script cria uma pasta só, com compilador, bibliotecas e a versão testada do Bloodshot.

## Passo 3. Ver a primeira imagem 3D (⚙️)

```bash
source ~/.local/share/filme-3d-em-codigo/ambiente.sh
./scripts/bloodshot verify celadon
BLOODSHOT_SPP=8 ./target/celadon --size 640x360 --scale 1 --stills target/xicara --at f0,f57,f119
```

Confere: `CLEAN (120 frames, …)` e três arquivos PNG em `target/xicara/`.

## Passo 4. Mudar a cena sem compilar de novo (🧠)

```bash
./target/celadon --params
./target/celadon --still target/larga.png --at f57 --set key_width=4.8
```

Confere: a sombra da xícara fica mais suave que na imagem anterior.

## Passo 5. Fazer a sua cena com a IA (🤖)

Instale a skill (`mkdir -p ~/.claude/skills && cp -r "$KIT/skill/filme-3d-em-codigo" ~/.claude/skills/`), abra o Claude Code e cole:

```text
Use a skill filme-3d-em-codigo. Quero uma cena 3D de 6 segundos: [conte a cena do seu jeito].
Preencha a ficha comigo, uma pergunta por vez. Mostre três imagens de rascunho antes do render final.
```

Confere: você viu e aprovou o rascunho antes do vídeo final.

## Passo 6. Personagem que anda (🤖)

Precisa do Blender instalado. Rode o exemplo nos dois modos:

```bash
cd "$KIT"
blender -b -P filmes/passos_blender.py -- --saida /tmp/ruim --modo escorrega --so-dados
python3 scripts/pe_firme.py /tmp/ruim/passos.json     # ESCORREGA: 39 de 47 quadros com o pé apoiado
blender -b -P filmes/passos_blender.py -- --saida /tmp/bom --modo travado --so-dados
python3 scripts/pe_firme.py /tmp/bom/passos.json      # FIRME: 55 quadros com o pé apoiado, nenhum escorregão
```

## Passo 7. Comparar com o Blender no seu computador (⚙️, opcional)

```bash
source ~/.local/share/filme-3d-em-codigo/ambiente.sh
python3 "$KIT/scripts/medir.py" --bloodshot "$PWD" --casos bloodshot-cpu,blender-cpu --saida /tmp/medida
```

Confere: uma linha por motor, com os segundos por quadro. Feche outros programas pesados antes.

## Agendamento

Não há. O render só roda quando você pede.

## Quando der errado

| O que aparece | O que fazer |
|---|---|
| `errno 11 … verify canvas.c` | Não é falta de memória. Compile sempre depois do `source …/ambiente.sh` |
| `Falta conda, mamba ou micromamba` | Instale o Miniforge: https://conda-forge.org/download/ |
| Blender: `Failed to execute compilation command` | O seu Blender não tem suporte para a sua placa. Use `--motor cpu` |
| `ERRO: nenhum pé encosta no chão` | A altura do chão ou a unidade está errada no JSON. Use metros |

## Próximos passos

Troque a xícara por um objeto seu: peça à IA para copiar `celadon.blood` com outro nome e mudar só o perfil da peça. Guia do primeiro filme: https://github.com/anomalyco/bloodshot/blob/dev/skills/bloodshot/references/first-film.md
