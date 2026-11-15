# Prompting an image generator

Read when asked to write an image prompt or create a raster artifact. This file supplies design direction, not model-specific API parameters. Use the chosen generator's current tool instructions for dimensions, image references, editing, and output handling.

## From a concept to a prompt

The agent develops the visual thesis before writing the production prompt. Preserve the user's specificity; add only decisions that clarify the intended result. Match prompt detail to the task. A short exploratory brief may need one compact paragraph; a controlled commission may need labeled sections. A longer prompt is not inherently more faithful.

Include, when relevant:

1. **Deliverable and purpose:** what is being made, for whom, and in what format.
2. **Subject and thesis:** what is represented and the visible relationship that expresses the idea.
3. **Composition:** focal relationship, reading order, spatial organization, and type/image interaction.
4. **Formal language:** concrete expression of the synthesis: figure/ground, alignment, planar or volumetric space, geometric relationships, contextual meaning.
5. **Colour and material:** dominant roles and a controlled finish appropriate to the brief.
6. **Copy and fidelity:** exact strings, supplied assets, diagnostic features, and what can be interpreted freely.

Omit inapplicable sections. Include cultural references with enough visual and contextual information to guide them; style names alone cannot establish authenticity. Pass visual references through the tool's supported mechanism when appearance matters. Do not assume an external generator has the agent's research or can browse it.

Use relative relationships unless exact geometry is essential. "A narrow slit interrupts the large plane and aligns with the title" usually communicates more than a list of unmotivated coordinates.

## Optional scaffold

```text
Create [artifact and purpose] about [subject]. The central idea is [message], made visible through [relationship].

Develop a contemporary editorial synthesis of modern Japanese graphic design, Swiss typography, minimalist architectural thinking, Bauhaus form/colour relationships, and contextually grounded illustration. Express it through [specific shared decisions], with [composition and reading order].

Use [representation], [colour roles], and [material treatment]. Preserve [necessary identity/facts].

Text, if required: [exact strings, hierarchy, placement]. [Relevant constraints and reference roles].
```

This is a scaffold, not text to paste unchanged. Replace the general influence clause with a concise account of concrete decisions when that is clearer. Keep exploration space where the brief allows it.

## Text and exact assets

Quote supplied strings exactly and specify their hierarchy. Use the requested language and writing system. Do not infer the language from the subject's nationality or automatically add a title, locator, descriptor, or tagline.

Short, prominent text may be generated directly when appropriate. For dense copy, exact packaging, legal text, or final typographic control, reserve a designed text region and set the copy in a suitable finishing tool. Preserve supplied logos and reference products through compositing when redraw fidelity is inadequate. The tool's ability to render text does not replace inspection.

State the required text count only when duplication is a relevant risk. The amount of copy follows the artifact, not a universal four-string limit. Keep publishing facts supplied or verified; distinguish proposed copy from an approved claim.

## Constraints without a fixed negative inventory

Use a few task-specific constraints for actual failure risks, paired with the desired treatment. For instance: "Preserve the asymmetric handle and ribbed glass; render supporting graphics as clean planes." A blanket ban on people, perspective, gradients, photography, or 3D can erase the requested subject or a useful solution.

If the desired direction is contemporary, describe its hierarchy, space, formal clarity, and material discipline. Add exclusions for vintage styling only when a genre term or observed result makes that drift relevant.

## Examples of different conceptual routes

These illustrate decisions, not reusable finished prompts:

- **Listening:** curved planes frame a resonant interval; type follows their spacing. A context-specific gesture or object shapes the curves if the brief supplies one.
- **A manufactured object:** its distinctive joint becomes the central visual relationship; supplied product fidelity coexists with an editorial grid and controlled light.
- **A performance:** repeated marks contract and release across a field, derived from the actual rhythm; required event information is part of that structure.

Avoid turning these examples into new defaults. The next subject may need another operation, palette, medium, and spatial arrangement.

## Inspect and iterate

For generated work, inspect subject fidelity, conceptual readability, composition, copy, and actual finish. If several aspects fail because the premise is weak, revise the concept rather than patching every object. For local problems, name the change and the invariants that matter; use the supported edit/reference mechanism.

Keep approved text or exact regions in deterministic layers when preservation matters. Do not promise pixel-identical retention from a generative edit. When the request is only for a prompt, deliver the prompt without implying it has been rendered or visually validated.
