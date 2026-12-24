# TODO — the_man_with_the_golden_gun (SOLEX)

PROJECT BOND film package for *The Man with the Golden Gun* (1974), mission
codename **SOLEX**: six pure domain modules (heliostat yield, solar tracking,
lair escape topology, lair flows, duel scheduling, deadline scheduling) behind
the frozen `bond-api` `MissionProvider`. Published standalone mirror; the suite
copy stays local-only. Live test counts and coverage are recorded in
[`docs/_generated/COUNTS.md`](docs/_generated/COUNTS.md) and are not duplicated
here.

This file lists only work that is still open. Completed history lives in the
git log and in the shipped code.

## Open work

### Correctness

**None open.**

### Verification

Claims not currently bound by a test that can fail.

**V1 — `preamble.md`'s metadata duplicates `config.yaml` with nothing checking
agreement.**
`docs/manuscript/preamble.md` asserts "Metadata here must agree with
`manuscript/config.yaml`". Only `title` is a token (`BOND_TITLE`, gated).
Everything else is a hand-typed second copy: `subtitle`, `date`, the author
block and `keywords` (which are also not identical sets today — the preamble
omits "thermal yield", "solar position algorithms" and "bottleneck analysis").
Change one and the render and the token generator silently disagree.
*Done when:* a test in `tests/test_manuscript_variables.py` parses
`preamble.md`'s YAML front matter and asserts each duplicated field equals its
`config.yaml` counterpart — or the fields become tokens — with a positive
control that tampers with a copy in `tmp_path` and asserts red.
*Command:* `uv run pytest tests/test_manuscript_variables.py -k preamble -v`

**V2 — The zero-mock claim is policy, not a gate.**
`docs/manuscript/config.yaml` declares `gates.mock_frameworks_allowed: 0` under
a comment reading "Enforced quality gates", `domain_profile.yaml` declares
`review_gates.zero_mock_tests: true`, and `README.md` / `AGENTS.md` state it as
a rule. No test scans `tests/` for `unittest.mock`, `MagicMock`, `mocker.patch`
or `monkeypatch`. `declarations.verify_domain_profile` checks only `project`,
`codename`, `source_policy.modules`, `artifact_expectations.script_artifacts`
and (optionally) the coverage floor — see
`src/the_man_with_the_golden_gun/declarations.py`. The suite is in fact
mock-free today; nothing keeps it that way.
*Done when:* a test walks `tests/*.py` and asserts zero imports of a mocking
framework, with a positive control proving the scanner catches a planted import
in a `tmp_path` copy, and asserts the scanned file set is non-empty so it cannot
pass vacuously.
*Command:* `uv run pytest tests/ -k mock -v`

**V3 — The coverage floor has a third, unbound copy.**
`declarations.verify_domain_profile(coverage_gate=...)`
(`src/the_man_with_the_golden_gun/declarations.py`, driven by
`tests/test_declarations.py`) cross-checks `domain_profile.yaml` against
`docs/manuscript/config.yaml` `gates.coverage_fail_under`. The number that
actually gates the suite is `[tool.coverage.report] fail_under` in
`pyproject.toml`, and nothing binds it to either. Drop it to 50 and every
declaration check still passes.
*Done when:* a test reads `pyproject.toml`'s `tool.coverage.report.fail_under`
and asserts it equals `config.yaml` `gates.coverage_fail_under`, with a positive
control on a tampered copy.
*Command:* `uv run pytest tests/test_declarations.py -v`

**V5 — The figure tests never assert what the images show.**
`tests/test_figures.py` proves the four PNGs are non-empty, byte-reproducible
across two runs, that the registry matches the written filenames, and that the
registry and the manuscript agree in both directions. None of that would notice
a plot drawing the wrong series or an inverted axis — only the rendered bytes
are checked, never the data behind them.
*Done when:* each of the four plot builders exposes (or a test recomputes) its
plotted series, and at least one data-space property per figure is pinned — for
example that `solex_daily_profile`'s beam flux peaks at solar noon and is zero
outside the daylight window from `solar_tracking.daylight_hours`.
*Command:* `uv run pytest tests/test_figures.py -v`

**V6 — No test ever renders the manuscript.**
Tokens are gated end to end and `preamble.md` is hydrated and scanned
(`manuscript_variables.py`), but nothing runs Pandoc. The `{#fig:...}` crossref
labels, the `[@citekey]` references against
`docs/manuscript/references.bib`, and the `preamble.md` front-matter keys are
verified structurally only. A citation key with a typo passes every gate in
this package.
*Done when:* an opt-in smoke test (skipped-with-reason when `pandoc` is absent,
so it cannot silently become a no-op) builds `output/manuscript/` into a single
document and asserts zero unresolved crossrefs and zero missing bibliography
keys in the Pandoc output. Note the current suite forbids skips — decide
explicitly whether this test is gated separately from
`pytest tests/ --cov=src` rather than weakening the zero-skip rule.
*Command:* `uv run pytest tests/test_manuscript_render.py -v` (test does not
exist yet)

**V7 — `requires-python = ">=3.11"` is unverified, and mypy is pinned below the
runtime.**
`pyproject.toml` declares `requires-python = ">=3.11"`; `.python-version`
selects `3.15`. The only recorded measurement is whatever
`docs/_generated/COUNTS.md` last recorded, and `[tool.mypy] python_version` is
pinned to `"3.12"`, so type checking neither validates the declared 3.11 floor
nor the runtime. The CI workflow adds a Python 3.12 run on every push and pull
request, but no run exercises 3.11 yet.
*Done when:* either the suite is run on the declared 3.11 floor and the result
recorded in `docs/_generated/COUNTS.md`, or `requires-python` is narrowed to
what is actually exercised. Whichever is chosen, `tool.mypy.python_version`
should match the declared floor.
*Command:* `uv run --python 3.11 pytest tests/ --cov=src --cov-fail-under=90`

**V8 — The coordinator round trip is unexercised from this side.**
The provider is discoverable by slug (`scripts/00_preflight.py`, gated by
`tests/test_scripts_smoke.py`) and `GADGETS()` is pinned by `tests/test_mission.py`.
The coordinator's own roster lists the slug
(`bond-coordinator/src/bond_coordinator/registry.py`) and its reconcile path
exists (`reconcile.py`), but no test in this package proves the two views
agree.
*Done when:* a test loads this package's provider the way
`bond-coordinator/scripts/reconcile.py` does
(`bond_api.discovery.load_provider` with `search_paths=[<pkg>/src]`) and
asserts the harvested gadget map has 22 entries matching `GADGETS()`, and the
brief's codename equals the coordinator record's `SOLEX`.
*Command:* `uv run pytest tests/test_mission.py -k coordinator -v` (test does
not exist yet)

### Documentation

**None open.** Module counts read "six" everywhere and match
`declarations.DOMAIN_MODULES` (gated by `tests/test_declarations.py`); the four
figures match the `FIGURES` registry; the protocol boundary and `bond_api`
importer set are documented consistently and pinned by `tests/test_mission.py`.
Measured counts live only in `docs/_generated/COUNTS.md`.

### Extension

Genuine future work. Nothing here is a defect.

**E1 — Persist executed outcomes to a provenance store.** `execute` builds a
`Provenance` record inside the protocol object and
`scripts/generate_artifacts.py` writes `output/data/solex_outcome.json`
(asserted at `tests/test_scripts_smoke.py`), but nothing persists it anywhere
durable. `bond-utilities` has shipped the API —
`bond_utilities.mission_io.record_provenance_outcome`,
`save_record`, `verify_provenance` and `hash_payload`. Note
`pyproject.toml` declares only `bond-api` under `[tool.uv.sources]`, so a
`bond-utilities` path dependency must be added first.
*Done when:* a `scripts/` record step writes a validated mission record and a
test asserts the record is byte-identical across two runs for the canonical
inputs (`hash_payload` makes this a one-line comparison), plus a
`verify_provenance` round trip.
*Command:* `uv run pytest tests/test_scripts_smoke.py -v`

**E2 — Annual DNI sweep.** `solar_tracking.field_daily_energy_kwh` computes
clear-sky energy for one fixed day of year (`SOLEX_DAY_OF_YEAR = 172`). There is
no seasonal profile, so `SOLAR_FIELD_DAILY_KWH` is a single solstice number
rather than the annual yield curve an operator would want. Needs a
`field_annual_energy_kwh`, a fifth figure (which must be added to
`figures.FIGURES` and referenced by a manuscript section — both directions are
gated at `tests/test_figures.py`), and tokens for the annual total and the
solstice-to-solstice ratio.

**E3 — Incidence-angle losses.** `solar_concentration.mirror_optical_power`
takes `incidence_factor: float = 1.0` and every production call path uses the
default (`field_optical_power`), so mirror aim geometry contributes nothing to
any reported number. The parameter is unit-tested for linearity and its
zero-guard (`tests/test_solar_concentration.py`) but is never driven from real
heliostat positions. Wiring a per-heliostat cosine loss to
`solar_tracking.sun_position` would make the concentration ratio a function of
time of day rather than a constant. This is the single largest gap between the
model and a defensible heliostat calculation; it is stated as out of scope in
`docs/manuscript/07_scope_and_related_work.md` rather than hidden.

**E4 — A large seeded lair fixture.** The exact bottleneck solver
(`lair_topology.mirror_gated_bottlenecks`, O(V·(V+E)) by exhaustive removal) is
exercised only on the 7-room canonical lair and the 10-room extended flow
fixture. `articulation_points` answers a different question and is tested on the
canonical lair, toy graphs and now a 10,000-room chain; on those fixtures the
two answers barely diverge. A deterministic generated fixture at 100+ rooms
would scale-test the exact solver and give a graph where cut vertices and
entry→exit bottlenecks visibly differ, which is the mistake `AGENTS.md` warns
about.

**E5 — Cross-package scheduling scenario.** The duel and deadline books are
self-contained. A scenario sharing one appointment book across two film
packages would exercise the orchestrator's multi-package path
(`bond-orchestrator/src/bond_orchestrator/missions.py`, `planning.py`). Not
blocked on availability — the orchestrator exists — but it is fleet-level work
whose home is arguably `bond-orchestrator` rather than this package.

## Known limitations (not bugs)

Accepted and out of scope. Recorded so they are not re-litigated.

* **Lumped optical model.** No ray tracing, no atmospheric attenuation between
  mirror and tower, no receiver thermal-loss model, no spillage. The reported
  concentration ratio is a geometric flux ratio at the aperture, not a peak flux
  map. Stated in `docs/manuscript/07_scope_and_related_work.md`. E3 above is the
  one piece of this deliberately left as future work rather than closed off.
* **Spencer solar position, not Michalsky.** Accurate to ~0.1° in declination,
  which is ample for a daily-energy figure and inadequate for tracker control.
  The higher-accuracy path is deliberately not implemented because nothing
  reported here is sensitive at that resolution
  (`docs/manuscript/07_scope_and_related_work.md`).
* **Hand-authored lair fixtures.** 7 and 10 rooms; not a facility-security
  product (`docs/manuscript/07_scope_and_related_work.md`).
* **Perfect-information scheduling.** No arrivals over time, no duration
  uncertainty, no cancellation, no travel time
  (`docs/manuscript/07_scope_and_related_work.md`).
* **No archived release.** Published as a standalone mirror, but there is no
  DOI and no archive deposit: `.zenodo.json`, `CITATION.cff` and `codemeta.json`
  omit DOI fields rather than carrying placeholders (`AGENTS.md`).
* **`__init__.py` excluded from coverage** (`pyproject.toml`). It is 161
  lines of re-exports; the exclusion is why "100.00%" covers eleven modules
  rather than twelve (`docs/_generated/COUNTS.md`).
* **`experiment_plan.yaml`'s `baseline` and `ablation` blocks are free prose and
  deliberately unchecked** (`declarations.py` `_EXPERIMENT_PLAN_KEYS`). The
  unknown-top-level-key guard means the unchecked surface cannot widen silently.
* **`review_gates` booleans other than the coverage floor are policy statements,
  not machine-checked facts** — `domain_profile.yaml` says so explicitly.
  V2 above proposes closing one of them (`zero_mock_tests`); the rest
  (`deterministic`, `git_clean_after_commit`) stay policy. `no_remote_push` is
  `false`: the suite copy is local-only, but this mirror is published.
* **Scope softened by audit:** the audit found `config.yaml`'s claim that
  "every key in this block is verified" was false when only 6 keys were checked.
  It is now true — `verify_declared_experiment` enumerates the leaf keys present
  and raises on any it cannot recompute (`docs/manuscript/config.yaml`,
  `declarations.experiment_expectations`). The honest residual scope: this
  covers the `experiment:` block only. `paper:`, `authors:`, `publication:`,
  `keywords:`, `metadata:` and `gates:` in the same file are not recomputed
  against anything — see V1 and V3 for the two places that matters.

## Verification

Commands that gate this package, run from the package root. Live test counts
and coverage live only in [`docs/_generated/COUNTS.md`](docs/_generated/COUNTS.md).

| Command | Expected |
| --- | --- |
| `uv sync --extra dev` | resolves the `bond-api` path dependency and dev tools |
| `uv run pytest tests/ --cov=src --cov-fail-under=90` | zero failures / errors / skips; coverage gate passes; counts match `COUNTS.md` |
| `uv run ruff check src/ scripts/ tests/` | `All checks passed!` |
| `uv run ruff format --check src/ scripts/ tests/` | all files already formatted |
| `uv run mypy src/ scripts/` | `Success: no issues found` |
| `uv run python scripts/00_preflight.py` | exit 0, prints `preflight OK` |
| `uv run python scripts/z_generate_manuscript_variables.py` | exit 0, prints `all manuscript tokens resolved` |
| `rg -n "template[_]code_project" . --glob '!uv.lock' --glob '!.git/**' --glob '!.venv/**'` | exactly the two permitted lineage mentions (`README.md`, `docs/AGENTS.md`) |

## Completed history

Round-2 (2026-08-06) fixed the disconnected-entry bottleneck false positive
(R1), added the `verify_domain_profile` unknown-key guard, `film` check and
adapter-existence check (R2, the former V4 item), and added the clearness and
latitude sensitivity tables (R3). The detailed pre-fix evidence lives in the
git history. The remaining open extensions are E2, E3 and E4.
