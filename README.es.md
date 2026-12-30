# Bloodshot en la práctica

[![Bloodshot en la Práctica](guia/assets/banner-es.jpg)](https://inematds.github.io/boodshot/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

**Bloodshot en la práctica** es un kit gratuito para que hagas escenas 3D conversando con tu IA, sin abrir un programa de 3D. Bloodshot es un estudio de cine en el que la escena entera se escribe en código. Está hecho en Blood, un lenguaje nuevo del equipo de OpenCode. El kit instala Bloodshot en Linux, enseña a tu IA a dirigir la escena y te permite usar Blender cuando sea la mejor opción. Necesitas una computadora con Linux o una Mac con chip Apple (en Windows, úsalo mediante Blender) y Claude Code o Codex.

## 📖 Guía de uso

Guía completa: **https://inematds.github.io/boodshot/guia/es/** · Construir desde cero: **[PLAYBOOK.es.md](PLAYBOOK.es.md)**

## Pídeselo a tu IA

Abre Claude Code o Codex en una carpeta tuya y pega:

```text
Quiero hacer una escena 3D conversando contigo. Usa el kit https://github.com/inematds/boodshot.
Primero lee el README y la skill en skill/filme-3d-em-codigo/SKILL.md y explícame, en lenguaje sencillo, qué hace el kit y qué no promete. No instales nada antes de que yo diga que sí.
Después pregúntame qué escena quiero, una pregunta a la vez, y dime si es mejor usar Bloodshot o Blender, y por qué.
Antes del video final, muéstrame un borrador con tres imágenes: principio, medio y final. Haz el render final solo después de que yo diga que sí.
```

## Cuánto cuesta

La guía, el kit, Bloodshot y Blender son gratuitos. El render se ejecuta en tu computadora, sin cobro por video. Necesitas tener ya una suscripción a Claude Code o a Codex: la conversación consume el límite de uso de tu plan. Consulta el precio en el sitio oficial.

## Qué incluye el kit

Este kit te sirve para transformar un momento difícil de filmar en una escena 3D. Para ello, recibes:

- **[Skill de dirección](skill/filme-3d-em-codigo/SKILL.md)**: el guion que sigue tu IA, desde la conversación hasta el video terminado.
- **[Instalador para Linux](scripts/instalar.sh)**: pone Bloodshot en una sola carpeta, sin contraseña de administrador, y lo prueba al final.
- **[Verificador de pisada](scripts/pe_firme.py)**: detecta el pie que resbala cuando el personaje camina.
- **[Montaña en el cuaderno](filmes/montanha_caderno.blood)**: el código de la escena de nuestra prueba completa ([video](prova/montanha-caderno.mp4)).
- **Escenas en vertical, para Shorts**: la [montaña](filmes/montanha_vertical.blood) ([video](prova/montanha-vertical.mp4), 5 s) y la [gota de barniz](filmes/gota_vertical.blood) ([video](prova/gota-vertical.mp4), 4 s). La gota se hizo con formas animadas, sin simulación de líquido.
- **[Muñeco caminando](filmes/passos_blender.py)**: la misma caminata mal hecha y bien hecha, para que veas la diferencia ([video](prova/caminhada-lado-a-lado.mp4)).
- **[La misma escena en Blender](comparativo/xicara_blender.py)** y el **[medidor](scripts/medir.py)**: para comparar los dos en tu computadora.
- **[Playbook](PLAYBOOK.es.md)** y **[pruebas](testes/test_kit.py)**: cómo montar todo desde cero y comprobarlo.

## La prueba completa

[![Montaña saliendo de un cuaderno, hecha solo con código](guia/assets/montanha.jpg)](prova/montanha-caderno.mp4)

Una sesión de IA que no conocía el kit recibió solo el pedido y esta escena: un cuaderno abierto sobre una mesa oscura, del que nace una montaña con nieve. Llegó al video de 7 segundos en 1920x1080, 30 cuadros por segundo.

- 2 errores de código, los dos antes de la primera imagen.
- 18 rondas de imagen: 12 hasta el primer borrador y 6 después de un pedido de ajuste.
- Cerca de 34 minutos de trabajo de la IA y otros 10 minutos de renderizado en la tarjeta gráfica.
- El kit tenía fallas: faltaba decir cómo activar el entorno, dónde guardar la escena y cómo medir el tiempo. Las corregimos después de la prueba.

Fue una sola escena, en una sola máquina, y quien aprobó el borrador también fue una IA, en el papel de la persona.

## Lo que medimos

La misma taza, en 1920x1080, con 48 muestras por punto, en una computadora Linux con chip NVIDIA GB10, el 29/12/2026:

| Motor | Dónde se ejecutó | Segundos por cuadro |
|---|---|---|
| Bloodshot 0.1 | Procesador | 14,9 |
| Blender 4.0.2 | Procesador | 22,3 |
| Bloodshot 0.1 | Tarjeta gráfica | 2,4 |
| Blender 4.0.2 | Tarjeta gráfica | no se ejecutó aquí |

En el procesador, Bloodshot fue cerca de 1,5 veces más rápido. Es una escena sencilla y una sola máquina, con pocos cuadros: no sirve como regla. El Blender de Ubuntu no trae soporte listo para esta tarjeta, así que no se puede decir quién gana en ella. Este paquete de Blender además vino sin el eliminador de ruido, que Bloodshot sí usa. Datos completos: [prova/medida.json](prova/medida.json).

## Enlaces oficiales

- Bloodshot: https://github.com/anomalyco/bloodshot
- Blood, el lenguaje: https://github.com/anomalyco/blood y https://blood-lang.org
- Skill: https://github.com/anomalyco/bloodshot/blob/dev/skills/bloodshot/SKILL.md
- Releases: https://github.com/anomalyco/bloodshot/releases · https://github.com/anomalyco/blood/releases
- Blender: https://www.blender.org

---

## Instalación técnica

Requisitos previos en Linux: `git`, `curl`, `unzip`, Python 3.10 o más reciente y conda, mamba o micromamba. Probado en Linux arm64. En Linux x86_64 el instalador usa los paquetes equivalentes, pero no se ha probado. En una Mac con chip Apple el camino oficial es `brew install anomalyco/tap/bloodshot`, que tampoco hemos probado.

```bash
git clone https://github.com/inematds/boodshot && cd boodshot && export KIT=$PWD
python3 -m unittest discover -s testes      # pruebas del kit, sin internet
scripts/instalar.sh                         # cerca de 2,5 GB en ~/.local/share/filme-3d-em-codigo
source ~/.local/share/filme-3d-em-codigo/ambiente.sh
./scripts/bloodshot verify celadon          # esperado: CLEAN
./target/celadon --still target/xicara.png --at f57

# la escena de la prueba completa
mkdir -p src/examples/studies && cp "$KIT/filmes/montanha_caderno.blood" src/examples/studies/
./scripts/bloodshot verify montanha_caderno      # esperado: CLEAN (210 frames, …)
```

Para usar la skill en Claude Code, copia la carpeta: `mkdir -p ~/.claude/skills && cp -r "$KIT/skill/filme-3d-em-codigo" ~/.claude/skills/`. Para desinstalar, borra la carpeta del instalador.

## El proceso, de principio a fin

1. 🧠 Tú cuentas la escena; la IA completa la ficha de la skill y tú la apruebas.
2. 🤖 La IA elige el motor y, si hace falta, ejecuta `scripts/instalar.sh` cuando le digas que sí.
3. 🤖 Escribe la escena y genera tres imágenes de borrador.
4. 🧠 Tú dices qué cambiar, hasta aprobarlo.
5. ⚙️ Un personaje que camina pasa por `python3 scripts/pe_firme.py passos.json` hasta que salga `FIRME`.
6. ⚙️ Render final y revisión de los cuadros.

## Problemas conocidos

- **`errno 11 (Resource temporarily unavailable): verify canvas.c`** al compilar: el mensaje engaña, no es falta de recursos. Ocurrió aquí cuando las cabeceras venían de una carpeta que el compilador no conoce. El instalador ya pone todo en la carpeta correcta.
- **Mensajes `MESA: error` / `TU: error … VK_ERROR_INCOMPATIBLE_DRIVER` en Linux**: aparecieron aquí y la imagen salió normal.
- **Bloodshot y Blood cambian rápido**: el instalador fija la versión probada. Para usar otra, emplea `BLOODSHOT_REF=<commit>`.

Licencia [MIT](LICENSE). Avisos de terceros en [AVISOS.md](AVISOS.md).
