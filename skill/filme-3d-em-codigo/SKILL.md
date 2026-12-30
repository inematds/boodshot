---
name: filme-3d-em-codigo
description: Transforma uma conversa em cena 3D de 5 a 15 segundos feita só com código, no Bloodshot ou no Blender. Use quando a pessoa pedir "cena 3D", "vídeo 3D em código", "faz isso no Bloodshot", "faz isso no Blender" ou quando um trecho do vídeo dela for difícil de mostrar com câmera.
---

# Cena 3D em código

Você conduz; a pessoa fala do jeito dela, de preferência por voz. Uma pergunta por vez, em linguagem simples.
Nada é instalado, apagado ou publicado sem o sim dela. A pasta do kit é a que contém `scripts/` e `comparativo/`.

## 1. Entender a cena

Ouça o pedido inteiro. Depois preencha a ficha abaixo e pergunte só o que faltar e mudar a imagem.

| Campo | Pergunta |
|---|---|
| Momento | O que a pessoa que assiste precisa entender nesta cena? |
| Objeto | O que aparece? Uma coisa principal, não cinco. |
| Movimento | O que se mexe: o objeto, a câmera ou os dois? |
| Começo e fim | Qual é o primeiro quadro e qual é o último? |
| Luz | De dia, estúdio escuro, contraluz? |
| Tamanho | Deitado (1920x1080) ou em pé (1080x1920)? Quantos segundos? |
| Quadros por segundo | 30 serve para quase tudo. 60 deixa o movimento mais liso e dobra o tempo de render. |

Mostre a ficha preenchida e espere o sim. Cena acima de 15 segundos: proponha dividir.

## 2. Escolher o motor

| Situação | Motor |
|---|---|
| Windows | Blender (no Bloodshot, Windows ainda é experimental) |
| Precisa de um modelo pronto, personagem com esqueleto ou add-on | Blender |
| Mac com chip Apple ou Linux, cena feita de formas, objetos, texto e luz | Bloodshot |
| Na dúvida ou primeira vez | Blender, que tem anos de documentação |

Diga a escolha e o motivo em uma frase. Bloodshot no Linux: `scripts/instalar.sh` (cerca de 2,5 GB em disco; peça o sim antes).
No Mac com chip Apple (caminho oficial, não testado neste kit): `brew install anomalyco/tap/bloodshot`.

### Antes de escrever no Bloodshot

1. Ligue o ambiente em todo terminal novo: `source ~/.local/share/filme-3d-em-codigo/ambiente.sh` (ou a pasta que a pessoa escolheu). Ele também entra na pasta do Bloodshot.
2. A linguagem é nova e você não a conhece de memória. Leia nessa pasta `skills/bloodshot/SKILL.md` e, em `skills/bloodshot/references/`, `first-film.md`, `geometry.md`, `materials.md`, `lighting.md` e `camera.md`. Para achar um nome, use `./scripts/bloodshot catalog`.
3. Escreva em `src/examples/studies/<nome>.blood`, com `namespace bloodshot.<nome>` e uma primeira linha `///`. Comece copiando `src/examples/flagship/celadon.blood`.
4. O padrão é 60 quadros por segundo. Para 30 e fundo escuro sem faixas:
   `bloodshot.CanvasSpec { fps: bloodshot.Fps(30u32), deep: true, ..bloodshot.CanvasSpec.hd1080p60() }`.

Tropeços que já aconteceram: a função de ângulo é `bloodshot.shot.deg`, embora a documentação diga `bloodshot.deg`; texto recebido por parâmetro precisa de `.clone()` para ser guardado.

Câmera: não amarre a mira à altura do objeto. Se o objeto mudar, o enquadramento que a pessoa aprovou muda junto.

Terreno ou montanha: malha de alturas com ruído em cristas, erosão por gotas de água e cor por altura e inclinação. Exemplo pronto: `filmes/montanha_caderno.blood`, no kit.

## 3. Rascunho antes de qualquer render final

1. Escreva a cena com formas simples e a câmera no lugar certo.
2. Gere só 3 quadros pequenos: começo, meio e fim.
   - Bloodshot: `./scripts/bloodshot verify <filme>` até `CLEAN`, depois
     `BLOODSHOT_SPP=8 ./target/<filme> --size 640x360 --scale 1 --stills target/rascunho --at f0,f<meio>,f<último>`.
     O último quadro é segundos × quadros por segundo − 1: em 7 segundos a 30, `f209`.
   - Com placa de vídeo, ponha `BLOODSHOT_TRACE=wgpu` na frente: se a cena usar algo que a placa não faz, ele avisa com um erro em vez de cair para o processador e ficar lento.
   - Blender: `blender -b -P cena.py` com 640x360 e 16 amostras, só nos 3 quadros.
3. Abra as imagens e olhe antes de mostrar. Objeto cortado, tela escura ou sombra solta: conserte primeiro.
4. Imagem pequena esconde defeito: pedra que parece boa em 640x360 pode parecer cera em 1080p. Olhe também um quadro em 1920x1080 antes de pedir o sim.
5. Mostre e pergunte: o que você gosta e o que mudaria? Repita até o sim.

## 4. Personagem que anda ou corre

O defeito que mais entrega 3D amador é o pé que escorrega. Use as quatro regras:

1. Pé que encostou no chão fica travado no mesmo ponto até sair dele.
2. O corpo inclina um pouco para a frente.
3. O braço balança ao contrário da perna do mesmo lado.
4. A cabeça fica quase na mesma altura.

Exporte a posição dos pés em cada quadro (formato no topo de `scripts/pe_firme.py`) e rode `python3 scripts/pe_firme.py passos.json`.
Só siga com `FIRME`. Exemplo pronto: `filmes/passos_blender.py`.

## 5. Render final

1. Meça no tamanho final, no começo e no fim do filme, porque a cena pode ficar mais pesada. Um quadro só inclui a partida do programa: gere 1 e depois 4 quadros, subtraia e divida por 3. Diga quanto o filme inteiro deve demorar e peça o sim.
2. Renderize. Bloodshot: `./scripts/bloodshot render <filme> saida.mp4`. Se houver limite de tempo por comando, faça em pedaços com `--from f0 --to f30` e assim por diante, e junte com `ffmpeg`. Blender: PNG por quadro e depois `ffmpeg`.
3. Olhe quadros do começo, meio e fim do vídeo pronto. Só então entregue o caminho do arquivo.

## Limites para dizer à pessoa

- Bloodshot e Blood são muito novos e mudam sem aviso. Fixe a versão que funcionou.
- Rosto humano realista, só com código, não fica bom. Ofereça silhueta, boneco ou objeto.
- Não use marca, uniforme de time, nem rosto de pessoa real sem autorização.
- Não prometa tempo de render que você não mediu nesta máquina.
