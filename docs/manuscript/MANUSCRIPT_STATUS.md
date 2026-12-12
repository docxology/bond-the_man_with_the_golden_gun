# Manuscript Status

- **Project:** bond-the_man_with_the_golden_gun
- **Manuscript title:** The Man with the Golden Gun: SOLEX — Special-Agent Mission Software
- **Location:** `docs/manuscript/` (canonical source). `output/manuscript/` holds token-resolved copies produced by `scripts/z_generate_manuscript_variables.py`; it is generated, never edited by hand.
- **Type:** Maintained film-package manuscript (10 section files: `00_abstract.md` … `07_scope_and_related_work.md`, `08_appendix.md`, `99_references.md`), plus `config.yaml`, `preamble.md`, `references.bib` and the `AGENTS.md` / `SYNTAX.md` sidecars.
- **Status file purpose:** Tracks publication-readiness of the content in this directory. The numbered sections are the maintained source; every metric in them is a `{{TOKEN}}` hydrated from `config.yaml` and `src/the_man_with_the_golden_gun/manuscript_variables.py`, so no result is hand-authored.
- **Current revision:** `HEAD 315357c4b676573fe26f4f432ad84c9f9b4ac6cc` (`git rev-parse HEAD` when this file was written).
- **Publication decision / evidence boundary:** `config.yaml` records the journal label `PROJECT BOND — film mission dossiers` (2026) and states that DOI fields are intentionally omitted because there is no archived deposit. The mirror repository is named in the root README. No DOI is claimed here.
