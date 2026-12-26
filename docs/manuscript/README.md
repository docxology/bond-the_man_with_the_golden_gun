---
title: "Manuscript directory — the_man_with_the_golden_gun (SOLEX)"
type: "manuscript_guide"
version: "0.1.0"
---

# Manuscript (`docs/manuscript/`)

Numbered prose sections (`[0-9]*.md`) drive the film's mission dossier. Every
`{{TOKEN}}` metric is hydrated from `config.yaml` plus the deterministic
domain models via `src/the_man_with_the_golden_gun/manuscript_variables.py` —
never hand-authored in prose.

## Sections

`preamble.md` (Pandoc metadata — one title token, hydrated and gated like any
other source), then the numbered set: `00_abstract`, `01_introduction`,
`02_methodology`, `03_results`, `04_conclusion`, `05_experimental_setup`,
`06_reproducibility`, `07_scope_and_related_work`, `08_appendix`,
`99_references`. Inputs live in `config.yaml` and `references.bib`.

| File | Title |
| --- | --- |
| [`00_abstract.md`](00_abstract.md) | Abstract |
| [`01_introduction.md`](01_introduction.md) | Introduction |
| [`02_methodology.md`](02_methodology.md) | Methodology |
| [`03_results.md`](03_results.md) | Results |
| [`04_conclusion.md`](04_conclusion.md) | Conclusion |
| [`05_experimental_setup.md`](05_experimental_setup.md) | Experimental Setup |
| [`06_reproducibility.md`](06_reproducibility.md) | Reproducibility |
| [`07_scope_and_related_work.md`](07_scope_and_related_work.md) | Scope and Related Work |
| [`08_appendix.md`](08_appendix.md) | Appendix: Generated metric register |
| [`99_references.md`](99_references.md) | References |

## Token pipeline

1. `scripts/z_generate_manuscript_variables.py` calls `generate_variables()`,
   which reads `config.yaml` and calls the domain models live.
2. Before producing anything, `verify_declared_experiment()` recomputes every
   value the `experiment` block of `config.yaml` declares and raises if the
   config disagrees with the code. It enumerates the leaf keys actually present
   and raises on any key it has no recomputation for, so the block cannot grow
   an unchecked corner. That includes `data_ledger`: the file it names
   (`data/claim_ledger.yaml`) has every claim recomputed by
   `declarations.verify_claim_ledger()`.
3. It writes `output/data/manuscript_variables.json` and the resolved tree to
   `output/manuscript/`, exiting non-zero if any placeholder survives.
4. The live gate
   `tests/test_manuscript_variables.py::test_all_manuscript_tokens_are_generated`
   scans exactly the files `write_resolved_tree()` hydrates — both call
   `manuscript_sources()` — and fails if one cites a token the generator does
   not produce. Its scan set is asserted non-empty, so it cannot pass by
   finding nothing.

To add a token: add it to the returned mapping in `manuscript_variables.py`,
then reference it in a section by the same name.

## Figure protocol

Reference images via Pandoc-crossref labels, never hardcoded numbers:

| Label | PNG | Generator |
| --- | --- | --- |
| `{#fig:solex_yield}` | `../../output/figures/solex_yield.png` | `figures.plot_solex_yield` |
| `{#fig:solex_daily}` | `../../output/figures/solex_daily.png` | `figures.plot_daily_solar_profile` |
| `{#fig:lair_topology}` | `../../output/figures/lair_topology.png` | `figures.plot_lair_topology` |
| `{#fig:duel_schedule}` | `../../output/figures/duel_schedule.png` | `figures.plot_duel_schedule` |

Figures are rendered by `scripts/generate_artifacts.py` into the git-ignored
`output/figures/`. The table above is not the source of truth — `figures.FIGURES`
is, and `tests/test_figures.py` binds it to the sections in both directions: a
section may not cite an unregistered figure, and a registered figure may not go
undeclared.

## Render

Render the hydrated sections to a PDF with Pandoc, `pandoc-crossref`, and
XeLaTeX. Run the token generator first so `output/manuscript/` contains no raw
`{{TOKEN}}` placeholders:

```bash
uv run python scripts/z_generate_manuscript_variables.py
cd output/manuscript
pandoc --standalone --fail-if-warnings --pdf-engine=xelatex \
  --filter pandoc-crossref --citeproc \
  --bibliography=../../docs/manuscript/references.bib \
  preamble.md [0-9][0-9]_*.md -o working-draft.pdf
```

Prerequisites: Pandoc with `--citeproc`, `pandoc-crossref`, and a XeLaTeX
installation. The `preamble.md` metadata (title, author, geometry) and the
cross-reference filter are required for figure references to resolve. Output:
`output/manuscript/working-draft.pdf` (inside the git-ignored `output/` tree).

## Standard record

`standard_record/` contains the placeholder-free reading-order summary required by the docxology public-repository standard and listed in `config.yaml` `files`. The authored sections above remain the template-render sources; their template tokens are intentional and hydrated from generated manuscript variables.
