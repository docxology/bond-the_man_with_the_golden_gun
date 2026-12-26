# Methods and repository structure

The domain core lives under `src/the_man_with_the_golden_gun/` with `mission.py` as the single `bond_api` adapter and `manuscript_variables.py` for token hydration. Tests live under `tests/`; the authored manuscript sections, configuration, preamble, bibliography, and layer contract live in `docs/manuscript/`. CI runs lint, typing, tests with the coverage floor, and manuscript/vendor checks.
