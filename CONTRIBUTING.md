# Contributing to Modernist Synthesis

Contributions should improve the synthesis across subjects and media. Preserve the distinction between shared design principles and choices that belong to one brief.

## Report a result

Open an issue with the natural-language request, agent and image tool used, skill version or commit, output image, production prompt if available, and the specific result you expected. Include only material you can share publicly.

Useful reports identify an observable issue: a copied template, lost product feature, unclear hierarchy, text error, unsupported cultural attribution, or a failure in a particular format. Explain what succeeded as well as what failed.

## Propose a change

1. Read `skills/modernist-synthesis/SKILL.md` and the reference relevant to the change.
2. Keep common instructions concise and put substantial medium-specific detail in its reference.
3. Explain the decision the new guidance should improve. Avoid turning a preferred example, palette, motif, or element count into a universal rule.
4. Cite appropriate sources for historical or cultural claims and distinguish interpretation from evidence.
5. If behaviour changes, try unrelated briefs that could reveal overfitting. Preserve the actual prompts and outputs; do not present a small sample as a statistical benchmark.

## Validate locally

Python 3.10+ is used by the repository checks. The grid helper itself uses only the standard library.

```bash
python3 -m pip install -r requirements-dev.txt
python3 scripts/check_repository.py
python3 -m unittest discover -s tests -v
```

Image generation is not required for packaging checks or grid tests. Changes to artistic guidance should be reviewed visually with an appropriate tool; passing automated checks does not establish aesthetic quality.

## License

Submit material you have permission to share under the repository's MIT license. Keep external reference works linked with their source context.
