# Production across tools and media

Read when making an artifact. Use current tool schemas and installed capabilities instead of assuming a historical recipe still works. The skill is portable: no particular MCP server, font, API, or generator is required for its visual language.

## Choose a route from fidelity and delivery

| Requirement | Suitable approach |
|---|---|
| Original raster illustration or photographic exploration | Available image-generation tool, following its own instructions |
| Exact typography, editable geometry, scalable graphics | A vector/layout tool such as VectorCraft, or an equivalent available tool |
| Photography, compositing, material texture, layered raster delivery | A raster tool such as PhotoCraft, or an equivalent |
| Spatial construction and controlled volumetric light | A 3D tool such as Blender |
| Temporal rhythm and title sequences | Available motion tools, with their required timing/render workflow |
| Functional website or UI | The project's implementation stack; see [05-web-and-ui.md](05-web-and-ui.md) |

Mix routes when necessary. A faithful product photograph with exact vector type can be a stronger realization than either redrawing the label or making the entire composition photographic. State an unavailable capability only when it materially limits the result.

## Optional content-neutral grid helper

```bash
python3 scripts/poster_grid.py --width 1080 --height 1350 --cols 6
python3 scripts/poster_grid.py --width 1920 --height 1080 --cols 12 --rows 6 --svg work/guides.svg
python3 scripts/poster_grid.py --width 1000 --height 1000 --cols 4 --margin 0.08 --gutter 0.03
```

Run from the skill directory or use its absolute script path. The helper outputs canvas dimensions, a content rectangle, column and optional row spans, and a baseline step. Margin and gutter are fractions of the shorter canvas edge. It works the same way for portrait, landscape, and square formats.

The filename and existing `--width`, `--height`, `--cols`, and `--svg` flags are retained, but the JSON is now a content-neutral schema. It intentionally has no disc, scenery, pattern, corner motif, or text-placement fields. Callers expecting the former schema must adapt. The helper supplies guides, not optical judgment, text measurement, printer specifications, or UI-safe areas.

## Build around the composition

- Establish the real canvas, intended viewing conditions, required text, and reference assets.
- Lay out the focal relationship and required information before secondary detail.
- Use editable text and actual font metrics. Confirm family, weight, script coverage, and line fit in the current environment.
- Preserve object and layer relationships when combining tools. Inspect stacking, clipping, actual bounds, and transparent edges.
- Use real typography controls when available. Inserting extra spaces between letters changes the string; it is not a general substitute for tracking. If an export needs letter placement, retain the original text in the editable source.
- Add texture, lighting, or print effects only where they serve the chosen material treatment. Preserve a clean source.

## Verify the actual deliverable

Inspect a preview at reading size and close enough to detect failures. Check final export dimensions, crop, type, asset fidelity, and any medium-specific production requirements. A file extension does not establish print readiness: printer specifications, fonts, colour handling, bleed, and resolution depend on the commission.

For motion, inspect duration, transitions, reading time, and framing over time. A still frame cannot verify the sequence. Use motion-specific documentation when rendering rather than imposing a universal duration or animation recipe.

Save according to the user's workspace and destination conventions. Deliver the requested files, with a brief note on meaningful decisions or unresolved limits; do not invent a publishing, legal, or approval workflow from an unrelated past example.
