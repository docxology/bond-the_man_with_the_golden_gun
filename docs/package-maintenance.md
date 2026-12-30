# Maintain the the_man_with_the_golden_gun package

The distribution at this revision is `the_man_with_the_golden_gun` 2026.12.30, with
Python compatibility `>=3.11`. This checkout selects Python 3.15 in [`.python-version`](../.python-version).
[Project metadata](../pyproject.toml) declares the package and compatibility.
[The lockfile](../uv.lock) records resolved dependency versions and sources.

## Dependency provenance

- `bond-api` resolves to a sibling checkout at `../bond-api`. The
  lockfile records the relative path. A different checkout at that
  path can supply different source bytes.

## CI gates

`.github/workflows/ci.yml` runs the documented gates on every push and pull
request. Because the standalone repository cannot resolve `../bond-api` on its
own, the workflow checks out `docxology/bond-api` at the pinned commit
`8c5d346abb45bc11e685323f1efc45a7525438d4` and links it at the sibling path
before `uv sync`. The full suite, coverage floor, lint, format, type checks,
protocol preflight, artifact generation, token resolution and lineage check all
run; no gate is deferred.

## Citation and release records

The repository records package metadata in:

- [Citation metadata](../CITATION.cff)
- [CodeMeta](../codemeta.json)
- [Zenodo metadata](../.zenodo.json)

Check the
version fields that are present against the project metadata. A repository
metadata file does not establish that a release has been deposited.

For a documentation review, run `git diff --check` and verify the relative
links added by the change against the tracked checkout. These checks
provide evidence about the documentation and package records.

## Validation inputs

Use the default paths for `verify_experiment_plan()` and `verify_domain_profile()`.
Callers passing explicit paths should select the [model plan](../data/experiment_plan.yaml)
and [domain profile](../data/domain_profile.yaml). The root files use Template's
review format. Native verification still checks the complete model declarations,
including unexpected keys, registered claims and generated file names.
