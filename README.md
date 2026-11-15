# Modernist Synthesis — Editorial Design Skill for AI Agents

Modernist Synthesis is an open-source art-direction skill for contemporary editorial design. It combines modern Japanese graphic design, Swiss typography, minimalist architectural thinking, Bauhaus form and colour, and culturally grounded illustration. Use it to develop image-generation prompts, illustrations, covers, product campaigns, and visual systems that respond to their subject.

[Español](README.es.md) · [Visual examples and process](docs/gallery.md) · [Installation guide](docs/installation.md) · [Skill instructions](skills/modernist-synthesis/SKILL.md)

Maintained by [fedeclavero](https://github.com/fedeclavero). Version 1.0.1 · MIT license.

## Install in one command

Requires **Node.js 22.20 or later** for the installer.

```bash
npx skills add fedeclavero/modernist-synthesis
```

Choose `modernist-synthesis` and your agent in the installer. Installation is project-local by default. To install globally for selected agents without prompts:

```bash
npx skills add fedeclavero/modernist-synthesis --skill modernist-synthesis -g -a codex -a claude-code -a opencode -a antigravity -y
```

The skill itself is Markdown instructions. An image-generation or design tool is needed to make images; Python 3 is only needed for the optional grid helper. See [installation, updates, manual setup, and compatibility](docs/installation.md).

## What can it produce?

These examples were directed by **four independent GPT-6 Luna agents** using the skill. Each agent wrote its own production prompt and called an image-generation tool. The examples demonstrate different applications, rather than a fixed template or guaranteed result.

| Narrative editorial illustration | Ambient album cover |
|---|---|
| ![A left-handed repairer working on an open bandoneon at night, with sleeping cats and rain outside](docs/images/bandoneon-final.webp) | ![Lo que queda album cover with a fragmenting luminous doorway against a dark blue field](docs/images/memory-album-cover.webp) |
| The instrument's bellows organize rhythm and light. [Brief, prompts, and correction](docs/gallery.md#1-bandoneon-workshop--narrative-illustration). | A remembered room dissolves into planes and empty space. [Brief and prompt](docs/gallery.md#2-lo-que-queda--ambient-album-cover). |

| Running-shoe campaign | Contemporary ceramics catalogue |
|---|---|
| ![Vector 09 black running shoe with a thick lime sole, triangular heel opening, and Spanish campaign headline](docs/images/vector-09-running-shoe.webp) | ![Materia en calma catalogue cover with a large grey-green ceramic vessel and restrained typography](docs/images/korean-ceramics-catalogue.webp) |
| A product feature becomes the campaign's geometric gesture. [Brief and prompt](docs/gallery.md#3-vector-09--product-campaign). | Scale, surface, shadow, and type create material presence. [Process and cultural-context limits](docs/gallery.md#4-materia-en-calma--ceramics-catalogue). |

All four projects are fictional. Preview files are optimized WebP derivatives; the [gallery](docs/gallery.md) links to original PNGs and the exact agent-written prompts.

## Use it in ordinary language

Mention `modernist-synthesis` using your agent's skill selector, or ask for it explicitly:

> Use modernist-synthesis to make a square cover for an ambient album about memories fading. The title is “Lo que queda” and the artist is “Nora Cero”.

> Use modernist-synthesis to develop an editorial image for an article about night-shift work. Keep the people and the details that tell the story.

> Use modernist-synthesis to write an image-generation prompt for a product campaign. Preserve the supplied product's silhouette, colour, and label.

State the subject, purpose, format, required copy, and any reference assets. The agent develops the visual idea and chooses an appropriate execution route. If you ask only for a prompt, the intended output is a prompt; if you ask for an image, the agent needs an available image tool.

## The design method

| Influence | Contribution to the synthesis |
|---|---|
| Modern Japanese graphic design | Concentrated meaning, figure/ground, deliberate intervals, scale, and cropping |
| Swiss typography | Reading order, alignment, proportion, and relationships between type and image |
| Minimalist architectural thinking | Mass and void, planes, thresholds, light, and spatial economy |
| Bauhaus form and colour | A coherent construction of point, line, plane, colour, and rhythm |
| Culturally grounded illustration | Specific imagery connected to the subject's objects, practices, communities, or visual histories |

These are interacting design lenses selected for this method, not a claim that five equivalent historical schools form one movement. A shared visual relationship can express several influences. The method adapts across subject matter and media while keeping editorial clarity, intentional space, and meaningful formal construction.

There is no required red sun, cream ground, landscape, cultural pattern strip, corner motif, fixed colour count, or all-caps title. Figurative scenes, abstraction, photography, and controlled combinations are valid when they serve the concept. [Read the principles and institutional sources](skills/modernist-synthesis/references/01-five-schools.md).

## How the examples were made

1. A revised skill was prepared before testing.
2. Four fresh GPT-6 Luna agents received the skill and natural-language briefs, without a supplied production prompt or the author's diagnostic conclusions.
3. Each agent developed its own image prompt and generated its result.
4. The outputs were inspected for composition, fidelity, text, and recurring template bias. One agent corrected ambiguous handedness; another documented the limits of its invented ceramic object.

The four initial images and one correction are documented in the [gallery and evaluation method](docs/gallery.md). This small test set demonstrates breadth and exposes concrete issues. It does not establish a universal absence of bias, cross-model performance, or a percentage improvement over another skill.

## Explore the package

- [Install and update](docs/installation.md)
- [Gallery: requests, prompts, originals, and observations](docs/gallery.md)
- [Design principles](skills/modernist-synthesis/references/01-five-schools.md)
- [Composition and critique](skills/modernist-synthesis/references/02-reverse-engineering.md)
- [Image-generation prompting](skills/modernist-synthesis/references/04-image-prompts.md)
- [Sources and evidence limits](skills/modernist-synthesis/references/08-sources.md)
- [Contributing](CONTRIBUTING.md) · [License and image provenance](docs/provenance.md)

## Questions

### Is this an image model or an image-generation service?

It is an Agent Skill: reusable instructions and supporting references. It directs an existing agent and its available tools. Installation does not add a model, API key, or image-generation subscription.

### Does it work only for posters, cities, or South American subjects?

It is intended for varied subjects and formats. Cultural references should belong to the specific brief; no region is the default. When a brief provides no cultural context, the agent can build a subject-specific visual metaphor without inventing an attribution.

### Will I get the same image as an example?

Results depend on the agent, image tool, brief, references, and iteration. The gallery preserves the prompts and process so you can understand the decisions and adapt them. Exact text and product identity still require inspection.

### How does it relate to skills.sh?

The repository follows the [Agent Skills specification](https://agentskills.io/specification) and the [skills CLI's discovery layout](https://github.com/vercel-labs/skills/blob/main/docs/creating-skills.md). `skills.sh.json` groups it under Visual design. Directory discovery is driven by CLI installations; listing and caching are managed by skills.sh. [Directory documentation](https://skills.sh/docs/faq).

## License

[MIT](LICENSE). See [provenance](docs/provenance.md) for AI-generated examples and external reference sources.
