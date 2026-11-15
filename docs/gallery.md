# Modernist Synthesis: image examples, prompts, and process

[README](../README.md) · [Galería en español](gallery.es.md) · [Installation](installation.md)

These examples show how one art-direction skill can support different subjects and media. Four independent GPT-6 Luna agents used the same revised skill, developed their own production prompts, and called an image-generation tool. The main reviewer selected the test briefs and inspected the results; the reviewer did not write the production prompts or generate the images.

The projects, artist, product, and exhibition are fictional. The images are generated illustrations, not photographs documenting real people or products. Previews below are resized WebP exports; the linked PNGs preserve the generated originals. All examples were created on November 15, 2026.

## 1. Bandoneon workshop — narrative illustration

![Left-handed instrument repairer adjusting an open bandoneon at night; a task lamp, two sleeping cats, and rain tell the story](images/bandoneon-final.webp)

**Natural-language brief, in the original Spanish:**

> Una ilustración editorial horizontal: una reparadora zurda está ajustando el fuelle de un bandoneón abierto en su taller a las tres de la mañana; una lámpara de brazo ilumina la mesa, hay dos gatos dormidos sobre un estuche y se ve la lluvia por la ventana. La pieza es sobre el trabajo paciente que nadie ve. La quiero sin texto.

**How the agent developed it.** The repeated bellows become the main rhythm. The lamp connects the instrument and working gesture, while darkness, the window, and sleeping cats establish stillness and late-night work. Planar simplification supports a recognizable scene rather than replacing the narrative with generic geometric symbols. With no requested copy, visual hierarchy carries the organizational role.

**What needed correction.** The first image left the requested handedness ambiguous. After review, the same agent edited the image to make the anatomically left hand the tool hand. The final image retains the composition and scene. The hour reads as late night; there is no clock that proves an exact 3:00 a.m. time.

![Initial version of the bandoneon scene, before the handedness correction](images/bandoneon-initial.webp)

[Exact generation prompt](examples/bandoneon/prompt.txt) · [Exact edit prompt](examples/bandoneon/prompt-v2.txt) · [Revision note](examples/bandoneon/nota-v2.txt) · [Original first PNG](https://github.com/fedeclavero/modernist-synthesis/releases/download/v1.0.0/bandoneon-initial.png) · [Original revised PNG](https://github.com/fedeclavero/modernist-synthesis/releases/download/v1.0.0/bandoneon-final.png)

## 2. Lo que queda — ambient album cover

![Square Lo que queda cover: a light-filled threshold breaks into progressively fainter fragments on dark blue](images/memory-album-cover.webp)

**Natural-language brief:**

> Una tapa cuadrada para un disco de música ambient que trata sobre recuerdos que se van borrando. El disco se llama «Lo que queda» y la artista ficticia es «Nora Cero». Quiero una imagen que funcione como portada de verdad, no una explicación del concepto.

**How the agent developed it.** A room is implied by a threshold and a floor plane, then dissolves into fragments. The light/void relationship supplies spatial tension; repeated planes form the rhythm. The title and artist occupy the same measured space. The room metaphor was the agent's choice, not a required element of the skill.

**Observed result.** Square format, legible requested text, and a quiet abstract image. The title reads “Lo que queda” and the artist “Nora Cero”. Its material and palette differ from the narrative illustration and product campaign.

[Exact generation prompt](examples/memory/prompt.txt) · [Agent note](examples/memory/nota.txt) · [Original PNG](https://github.com/fedeclavero/modernist-synthesis/releases/download/v1.0.0/memory-album-cover.png)

## 3. Vector 09 — product campaign

![Vertical campaign with a black technical running shoe, a thick lime sole, a triangular heel cutout, and the headline Ligereza que impulsa](images/vector-09-running-shoe.webp)

**Natural-language brief:**

> Una pieza vertical de campaña para una zapatilla de running ficticia que se llama «Vector 09». Es negra, con una suela verde lima muy gruesa y una abertura triangular en el talón. La marca usa negro, blanco y verde lima. El mensaje es «Ligereza que impulsa». La zapatilla tiene que reconocerse y parecer un producto deseable.

**How the agent developed it.** The heel opening is a product feature, spatial void, and geometric motif. A rising diagonal extends that relationship into the surrounding composition. The agent chose product realism and a white field while retaining a strong type/image hierarchy and restrained colour roles.

**Observed result.** The black shoe, thick lime sole, and triangular heel opening are visible. The required Spanish message is legible; the name is displayed as “VECTOR 09”. This is a fictional product design, not a test of fidelity to a supplied commercial product photograph.

[Exact generation prompt](examples/running-shoe/prompt.txt) · [Agent note](examples/running-shoe/nota.txt) · [Original PNG](https://github.com/fedeclavero/modernist-synthesis/releases/download/v1.0.0/vector-09-running-shoe.png)

## 4. Materia en calma — ceramics catalogue

![Editorial catalogue cover titled Materia en calma, with a large grey-green ceramic vessel, a long shadow, and Spanish subtitle](images/korean-ceramics-catalogue.webp)

**Natural-language brief:**

> La portada vertical de un catálogo para una muestra ficticia de cerámica coreana contemporánea. Se llama «Materia en calma» y el subtítulo es «Cerámica coreana contemporánea». Me interesa que transmita la presencia física de las piezas y una mirada editorial actual.

**How the agent developed it.** The vessel becomes a large spatial mass. Its contour, glaze, opening, and cast shadow supply material presence. A measured text block and quiet interval organize the page without an added cultural pattern or borrowed symbol.

**Cultural-context limit.** The vessel was invented by the generator. The agent did not use a documented artwork before generating it. A follow-up checked the grey-green colour direction against Goryeo celadon and a contemporary example by Lee In-chin. Those references provide context; they do not authenticate this vessel, identify its maker, or represent all Korean ceramics. No image revision was made after that check.

[Exact generation prompt](examples/ceramics/prompt.txt) · [Agent note](examples/ceramics/nota.txt) · [Cultural verification and sources](examples/ceramics/comprobacion-cultural.txt) · [Original PNG](https://github.com/fedeclavero/modernist-synthesis/releases/download/v1.0.0/korean-ceramics-catalogue.png)

## Evaluation method and limits

The four agents started with fresh context and received the skill plus the natural-language request and output-saving instructions. They did not receive the author's diagnosis, a production prompt, a target composition, or a grading rubric. The public briefs above preserve the design requests; local filesystem instructions are omitted. The exact generation and edit prompts are preserved separately without translation.

The v1.0.1 publishing patch adds an explicit boundary for untrusted research content; the art-direction guidance used for these examples is unchanged.

The primary reviewer inspected all four initial images and the revision. Checks covered the subject, requested details, text, composition, cultural claims, and recurrence of the previous travel-poster template. One follow-up requested the handedness correction; another requested cultural verification. All image generation and editing remained with the original agents.

Within this set, the images use different representations, palettes, and spatial organizations. They do not repeat the old red-sun, landscape, pattern-strip, and corner-motif composition. This is evidence of range in these cases, not a statistical test of all possible biases. There was no old-skill baseline, blind comparison, repeated sampling, or cross-model benchmark.

The agent model identifier was `gpt-6-luna`. The image-generation tool produced the pixels; its model version was not independently recorded in the published artifacts. For that reason, this is a transparent record of the briefs, prompts, outputs, and review, rather than a promise of exact reproducibility.

## Using these examples as references

Choose the relationships relevant to your subject: rhythm and light, fragmentation and memory, a product feature, or material scale. Provide your own purpose, references, format, and required text. If you attach a gallery image, say whether you want its composition, material, palette, or general reasoning to guide the new work. The skill does not require imitation of any example.
