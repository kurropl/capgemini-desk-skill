# Capgemini Decks: skill para el equipo GTM

Genera presentaciones, propuestas y ofertas de Capgemini a partir de tus notas o datos: historia ejecutiva, estilo de marca (Visual Identity Playbook 2026), PowerPoint editable y un Excel con la fuente de cada cifra.

Es una skill en el formato abierto **Agent Skills** (`SKILL.md`), así que la misma carpeta funciona en **Claude, GitHub Copilot, OpenAI Codex, OpenCode** y otras herramientas compatibles.

## Instalación rápida (un comando)

Necesitas Python 3.9+. Descomprime `capgemini-gtm-skills.zip` (o clona el repo), entra en la carpeta y ejecuta:

```
python install.py                  # menú: eliges herramientas
python install.py claude copilot   # o directo
python install.py all --deps       # todas, e instala las librerías de Python
```
En Windows también puedes hacer doble clic en `install.cmd`. Reinicia la herramienta y listo.

| Herramienta | Carpeta personal | Carpeta de proyecto (`--project`) |
|---|---|---|
| Claude Code | `~/.claude/skills` | `.claude/skills` |
| GitHub Copilot | `~/.copilot/skills` | `.github/skills` |
| OpenAI Codex | `~/.codex/skills` | `.agents/skills` |
| OpenCode | `~/.config/opencode/skills` | `.opencode/skills` |
| Genérico (`agents`) | `~/.agents/skills` | `.agents/skills` |

El destino `agents` (`~/.agents/skills`) lo leen también Copilot, Codex y OpenCode; si usas varias herramientas puedes instalar solo `agents` más `claude`. Para otra herramienta: `python install.py --dest <carpeta de skills>`. Para ver la tabla: `python install.py --list`. Para quitarla: `python install.py claude --uninstall`.

Con `--project` la skill se instala en la carpeta actual y se comparte con el equipo al hacer commit del repo del proyecto.

### Con npx (necesita Node 16+ y Python 3 para generar los decks)
```
npx github:kurropl/capgemini-desk-skill claude copilot
npx github:kurropl/capgemini-desk-skill all
```
(Si se publica en npm: `npx capgemini-decks claude copilot`.) Claude Code también admite `claude plugin marketplace add kurropl/capgemini-desk-skill`.

## Oferta técnico-económica
La skill incluye la estructura de una oferta completa (11 secciones, de Introducción y entendimiento a Condiciones contractuales) en `references/offer-technical-economic.md` y un ejemplo ficticio de 24 slides en `examples/capgemini-oferta-tecnica.json`. Pídele a la IA: "Prepara una oferta técnica y económica de Capgemini para <cliente> con la skill capgemini-decks".

## Alternativas por herramienta
- **Claude Code (plugin):** `claude plugin marketplace add <org>/<repo>` y `claude plugin install capgemini-decks@capgemini-gtm`.
- **Claude.ai / Claude Desktop:** Settings → Capabilities → Skills → Upload, sube `capgemini-decks.zip`. Necesita ejecución de código activada.
- **Copilot CLI:** también funciona con `gh skill` si publicas el repo en GitHub de la organización.
- Manual: copia `skills/capgemini-decks` a la carpeta de skills de tu herramienta.

## Requisitos
1. `pip install -r skills/capgemini-decks/scripts/requirements.txt` (o `install.py --deps`).
2. Fuente **Ubuntu Sans** instalada (https://fonts.google.com/specimen/Ubuntu+Sans). Sin ella se usa Arial.
3. Logo: descarga el logo blanco oficial y pásalo como `meta.logo_path`. La skill nunca lo dibuja.
4. Comprobar: `python skills/capgemini-decks/scripts/setup_check.py`.

## Cómo se usa
Escribe en el chat, por ejemplo:
- "Hazme una oferta de Capgemini para Aurora Retail sobre automatizar su cadena de suministro con IA. Estos son los datos: ..."
- "Prepara un pitch de primera reunión para el sector banca, 8 diapositivas."
- "Convierte este caso de éxito en una diapositiva de credenciales."

Si la herramienta no la activa sola, pídela por nombre: "Usa la skill capgemini-decks para...". La skill hace 3 preguntas de opción múltiple y genera `oferta.pptx` y `oferta-sources.xlsx`. La herramienta debe poder ejecutar Python; si no puede, genera el JSON y ejecutas tú `python scripts/render.py spec.json --out .`.

## Buenas prácticas y límites
- No inventa datos: lo que falta queda como "?" con la marca "Data needed".
- No uses información confidencial de clientes salvo que el cliente y tu política lo permitan.
- No fotos generadas por IA (norma de marca): usa fotos reales o los paneles de degradado.
- Un tercio de diapositivas oscuras como máximo; paneles de imagen en 2-3 diapositivas.
- Revisa cifras y mensajes antes de enviar al cliente.

## Mantenimiento
`python package.py --src <ruta a la skill>` regenera `dist/`. Licencias y atribuciones en `NOTICE`. El soporte de skills puede variar según la herramienta y su versión.
