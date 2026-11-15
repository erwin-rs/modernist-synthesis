# Modernist Synthesis — Skill de diseño editorial para agentes de IA

Modernist Synthesis es una skill de dirección de arte para diseño editorial contemporáneo. Reúne diseño gráfico japonés moderno, tipografía suiza, pensamiento arquitectónico minimalista, forma y color de la Bauhaus e ilustración con contexto cultural. Sirve para desarrollar prompts de imagen, ilustraciones, portadas, campañas de producto y sistemas visuales que respondan al tema.

[English](README.md) · [Galería y proceso](docs/gallery.es.md) · [Guía de instalación](docs/installation.md) · [Instrucciones de la skill](skills/modernist-synthesis/SKILL.md)

Mantenida por [fedeclavero](https://github.com/fedeclavero). Versión 1.0.1 · Licencia MIT.

## Instalación rápida

Necesitás **Node.js 22.20 o posterior** para el instalador.

```bash
npx skills add fedeclavero/modernist-synthesis
```

Elegí `modernist-synthesis` y tu agente. Por defecto se instala en el proyecto actual. Para instalarla globalmente en agentes concretos sin preguntas:

```bash
npx skills add fedeclavero/modernist-synthesis --skill modernist-synthesis -g -a codex -a claude-code -a opencode -a antigravity -y
```

La skill contiene instrucciones en Markdown. Para producir imágenes hace falta una herramienta de imagen o diseño disponible; Python 3 se usa únicamente con el asistente opcional de retícula. [Instalación manual, compatibilidad y actualizaciones](docs/installation.md).

## Ejemplos de resultados

Cuatro agentes independientes GPT-6 Luna usaron la skill, redactaron sus propios prompts y llamaron a una herramienta de generación de imágenes. Los ejemplos muestran aplicaciones diferentes; no son una plantilla obligatoria ni una promesa de resultados idénticos.

| Ilustración narrativa | Portada de disco ambient |
|---|---|
| ![Reparadora zurda trabajando sobre un bandoneón abierto de madrugada, con gatos dormidos y lluvia](docs/images/bandoneon-final.webp) | ![Portada Lo que queda: una abertura de luz se fragmenta sobre un fondo azul oscuro](docs/images/memory-album-cover.webp) |
| El fuelle organiza el ritmo y la luz. | El espacio y la fragmentación representan un recuerdo que se borra. |

| Campaña de zapatilla | Catálogo de cerámica |
|---|---|
| ![Vector 09: zapatilla negra con suela lima gruesa, abertura triangular y titular en español](docs/images/vector-09-running-shoe.webp) | ![Materia en calma: vasija gris verdosa de gran escala y tipografía editorial](docs/images/korean-ceramics-catalogue.webp) |
| Un rasgo del producto estructura la composición. | Escala, superficie y sombra transmiten presencia material. |

Los cuatro proyectos son ficticios. La [galería documentada](docs/gallery.es.md) incluye las consignas, los prompts exactos, los originales y la revisión de una mano que resultó ambigua en la primera imagen.

## Cómo pedirle un trabajo

Invocá `modernist-synthesis` con el selector de skills de tu agente o pedila por su nombre:

> Usá modernist-synthesis para hacer una tapa cuadrada de un disco ambient sobre recuerdos que se van borrando. Se llama «Lo que queda» y la artista es «Nora Cero».

> Usá modernist-synthesis para crear una ilustración editorial sobre el trabajo nocturno. Conservá las personas y los detalles que cuentan la historia.

> Usá modernist-synthesis para redactar un prompt de campaña de producto. Respetá la silueta, el color y la etiqueta de la referencia adjunta.

Indicá el tema, el propósito, el formato, el texto necesario y las referencias que importe conservar. El agente desarrolla una idea visual y elige cómo ejecutarla. Si pedís solamente un prompt, entrega un prompt. Si pedís una imagen, necesita una herramienta que pueda generarla.

## Qué aporta cada influencia

| Influencia | Aporte a este método |
|---|---|
| Diseño gráfico japonés moderno | Concentración de significado, figura/fondo, intervalos, escala y recorte |
| Tipografía suiza | Orden de lectura, alineaciones, proporciones y relación entre texto e imagen |
| Pensamiento arquitectónico minimalista | Masa, vacío, planos, umbrales, luz y economía espacial |
| Bauhaus | Construcción coherente de punto, línea, plano, color y ritmo |
| Ilustración con contexto cultural | Imágenes relacionadas con objetos, prácticas, comunidades o historias visuales del tema |

Son enfoques que interactúan dentro de esta metodología, no cinco escuelas históricas equivalentes. Una misma relación visual puede expresar varias influencias.

No exige un sol rojo, fondo crema, paisaje, guarda cultural, adorno de esquina, cantidad fija de colores ni títulos siempre en mayúsculas. Admite escenas figurativas, abstracción, fotografía y combinaciones controladas cuando sirven a la idea. [Principios y fuentes](skills/modernist-synthesis/references/01-five-schools.md).

## Cómo se hicieron las pruebas

La skill se revisó antes de probarla. Después, cuatro agentes GPT-6 Luna sin el diagnóstico previo recibieron consignas naturales y acceso a esa versión. Cada uno redactó su prompt y generó una imagen. Se inspeccionaron fidelidad, composición, texto y repetición de la antigua plantilla turística.

Hubo cuatro imágenes iniciales y una corrección realizada por el mismo agente del primer caso. La vasija del catálogo es inventada: una comprobación posterior respalda su dirección cromática, sin autenticar su procedencia. [Método y límites de las pruebas](docs/gallery.es.md).

## Preguntas frecuentes

### ¿Es un modelo generador de imágenes?

Es un conjunto de instrucciones y referencias para un agente. No instala un modelo, una API key ni una suscripción a un servicio de imágenes.

### ¿Sirve solamente para ciudades o temas sudamericanos?

Está pensada para distintos temas y soportes. Las referencias culturales deben tener una relación pertinente con el encargo; ninguna región es obligatoria.

### ¿Voy a obtener exactamente las imágenes de la galería?

El resultado depende del agente, la herramienta, el encargo, las referencias y la iteración. Los prompts y las observaciones permiten entender el proceso. El texto y la identidad de un producto requieren revisión.

### ¿Es compatible con skills.sh?

El repositorio usa el [estándar Agent Skills](https://agentskills.io/specification), la estructura de descubrimiento del CLI y un archivo `skills.sh.json`. La incorporación al directorio depende de instalaciones y del procesamiento de skills.sh. [Documentación](https://skills.sh/docs/faq).

## Documentación y licencia

[Instalación](docs/installation.md) · [Galería](docs/gallery.es.md) · [Fuentes](skills/modernist-synthesis/references/08-sources.md) · [Contribuciones](CONTRIBUTING.md) · [Licencia MIT](LICENSE) · [Procedencia de las imágenes](docs/provenance.md).
