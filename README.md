# Bloodshot na Prática

[![Bloodshot na Prática](guia/assets/banner.jpg)](https://inematds.github.io/boodshot/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

**Bloodshot na Prática** é um kit grátis para você fazer cenas 3D conversando com a sua IA, sem abrir um programa de 3D. O Bloodshot é um estúdio de filme em que a cena inteira é escrita em código. Ele é feito em Blood, uma linguagem nova da equipe do OpenCode. O kit instala o Bloodshot no Linux, ensina a sua IA a conduzir a cena e deixa você usar o Blender quando ele for a melhor escolha. Você precisa de um computador com Linux ou Mac com chip Apple (no Windows, use pelo Blender) e do Claude Code ou do Codex.

## 📖 Guia de uso

Guia completo: **https://inematds.github.io/boodshot/guia/** · Construir do zero: **[PLAYBOOK.md](PLAYBOOK.md)**

## Peça para a sua IA

Abra o Claude Code ou o Codex numa pasta sua e cole:

```text
Quero fazer uma cena 3D conversando com você. Use o kit https://github.com/inematds/boodshot.
Primeiro leia o README e a skill em skill/filme-3d-em-codigo/SKILL.md e me explique, em linguagem simples, o que o kit faz e o que ele não promete. Não instale nada antes do meu sim.
Depois me pergunte que cena eu quero, uma pergunta por vez, e me diga se é melhor usar o Bloodshot ou o Blender, e por quê.
Antes do vídeo final, me mostre um rascunho com três imagens: começo, meio e fim. Só faça o render final depois do meu sim.
```

## Quanto custa

O guia, o kit, o Bloodshot e o Blender são grátis. O render roda no seu computador, sem cobrança por vídeo. Você precisa já ter uma assinatura do Claude Code ou do Codex: a conversa gasta o limite de uso do seu plano. Confira o preço no site oficial.

## O que vem no kit

Este kit serve para você transformar um momento difícil de filmar em uma cena 3D. Para isso, você recebe:

- **[Skill de condução](skill/filme-3d-em-codigo/SKILL.md)**: o roteiro que a sua IA segue, da conversa ao vídeo pronto.
- **[Instalador para Linux](scripts/instalar.sh)**: põe o Bloodshot numa pasta só, sem senha de administrador, e testa no fim.
- **[Verificador de pé](scripts/pe_firme.py)**: acha o pé que escorrega quando o personagem anda.
- **[Montanha no caderno](filmes/montanha_caderno.blood)**: o código da cena do nosso teste completo ([vídeo](prova/montanha-caderno.mp4)).
- **Cenas em pé, para Shorts**: a [montanha](filmes/montanha_vertical.blood) ([vídeo](prova/montanha-vertical.mp4), 5 s) e a [gota de verniz](filmes/gota_vertical.blood) ([vídeo](prova/gota-vertical.mp4), 4 s). A gota foi feita com formas animadas, sem simulação de líquido.
- **[Boneco andando](filmes/passos_blender.py)**: a mesma caminhada errada e certa, para você ver a diferença ([vídeo](prova/caminhada-lado-a-lado.mp4)).
- **[A mesma cena no Blender](comparativo/xicara_blender.py)** e o **[medidor](scripts/medir.py)**: para comparar os dois no seu computador.
- **[Playbook](PLAYBOOK.md)** e **[testes](testes/test_kit.py)**: como montar tudo do zero e conferir.

## O teste completo

[![Montanha saindo de um caderno, feita só com código](guia/assets/montanha.jpg)](prova/montanha-caderno.mp4)

Uma sessão de IA que não conhecia o kit recebeu só o pedido e esta cena: um caderno aberto numa mesa escura, de onde nasce uma montanha com neve. Ela chegou ao vídeo de 7 segundos em 1920x1080, 30 quadros por segundo.

- 2 erros de código, os dois antes da primeira imagem.
- 18 rodadas de imagem: 12 até o primeiro rascunho e 6 depois de um pedido de ajuste.
- Cerca de 34 minutos de trabalho da IA e mais 10 minutos de render na placa de vídeo.
- O kit tinha falhas: faltava dizer como ligar o ambiente, onde salvar a cena e como medir o tempo. Corrigimos depois do teste.

Foi uma cena só, numa máquina só, e quem aprovou o rascunho também foi uma IA, no papel da pessoa.

## O que medimos

A mesma xícara, em 1920x1080, com 48 amostras por ponto, num computador Linux com chip NVIDIA GB10, em 29/12/2026:

| Motor | Onde rodou | Segundos por quadro |
|---|---|---|
| Bloodshot 0.1 | Processador | 14,9 |
| Blender 4.0.2 | Processador | 22,3 |
| Bloodshot 0.1 | Placa de vídeo | 2,4 |
| Blender 4.0.2 | Placa de vídeo | não rodou aqui |

No processador, o Bloodshot foi cerca de 1,5 vez mais rápido. É uma cena simples e uma máquina só, com poucos quadros: não vale como regra. O Blender do Ubuntu não tem suporte pronto para esta placa, então não dá para dizer quem ganha nela. Este pacote do Blender também veio sem o removedor de ruído, que o Bloodshot usa. Dados completos: [prova/medida.json](prova/medida.json).

## Links oficiais

- Bloodshot: https://github.com/anomalyco/bloodshot
- Blood, a linguagem: https://github.com/anomalyco/blood e https://blood-lang.org
- Skill: https://github.com/anomalyco/bloodshot/blob/dev/skills/bloodshot/SKILL.md
- Releases: https://github.com/anomalyco/bloodshot/releases · https://github.com/anomalyco/blood/releases
- Blender: https://www.blender.org

---

## Instalação técnica

Pré-requisitos no Linux: `git`, `curl`, `unzip`, Python 3.10 ou mais novo e conda, mamba ou micromamba. Testado em Linux arm64. Em Linux x86_64 o instalador usa os pacotes equivalentes, mas não foi testado. No Mac com chip Apple o caminho oficial é `brew install anomalyco/tap/bloodshot`, também não testado por nós.

```bash
git clone https://github.com/inematds/boodshot && cd boodshot && export KIT=$PWD
python3 -m unittest discover -s testes      # testes do kit, sem internet
scripts/instalar.sh                         # cerca de 2,5 GB em ~/.local/share/filme-3d-em-codigo
source ~/.local/share/filme-3d-em-codigo/ambiente.sh
./scripts/bloodshot verify celadon          # esperado: CLEAN
./target/celadon --still target/xicara.png --at f57

# a cena do teste completo
mkdir -p src/examples/studies && cp "$KIT/filmes/montanha_caderno.blood" src/examples/studies/
./scripts/bloodshot verify montanha_caderno      # esperado: CLEAN (210 frames, …)
```

Para usar a skill no Claude Code, copie a pasta: `mkdir -p ~/.claude/skills && cp -r "$KIT/skill/filme-3d-em-codigo" ~/.claude/skills/`. Para desinstalar, apague a pasta do instalador.

## O processo, do início ao fim

1. 🧠 Você conta a cena; a IA preenche a ficha da skill e você aprova.
2. 🤖 A IA escolhe o motor e, se precisar, roda `scripts/instalar.sh` com o seu sim.
3. 🤖 Escreve a cena e gera três imagens de rascunho.
4. 🧠 Você diz o que mudar, até aprovar.
5. ⚙️ Personagem andando passa por `python3 scripts/pe_firme.py passos.json` até sair `FIRME`.
6. ⚙️ Render final e conferência dos quadros.

## Problemas conhecidos

- **`errno 11 (Resource temporarily unavailable): verify canvas.c`** ao compilar: a mensagem engana, não é falta de recurso. Aconteceu aqui quando os cabeçalhos vinham de uma pasta que o compilador não conhece. O instalador já põe tudo na pasta certa.
- **Mensagens `MESA: error` e `TU: error … VK_ERROR_INCOMPATIBLE_DRIVER` no Linux**: apareceram aqui e a imagem saiu normal.
- **Bloodshot e Blood mudam rápido**: o instalador fixa a versão testada. Para outra, use `BLOODSHOT_REF=<commit>`.

Licença [MIT](LICENSE). Avisos de terceiros em [AVISOS.md](AVISOS.md).
