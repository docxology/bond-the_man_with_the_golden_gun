# Python API

The `the_man_with_the_golden_gun` package uses the frozen sibling
[`bond-api` dependency](../package-maintenance.md) for the mission adapter.
The domain modules can run without that dependency.

| Entry point | Contract |
| --- | --- |
| [`mission_id()`](../../src/the_man_with_the_golden_gun/mission.py) | Return the film, codename and current software version. |
| [`generate_variables()`](../../src/the_man_with_the_golden_gun/manuscript_variables.py) | Build the manuscript token mapping from the configuration and computed metrics. |
| [`verify_claim_ledger()`](../../src/the_man_with_the_golden_gun/declarations.py) | Recompute the declared claims and raise on drift. |
| [`verify_experiment_plan()` and `verify_domain_profile()`](../../src/the_man_with_the_golden_gun/declarations.py) | Check the native declarations in `data/` against the package. |
| [`generate_all_figures()`](../../src/the_man_with_the_golden_gun/figures.py) | Write the registered figures to the supplied directory. |

See the [architecture guide](../architecture.md) for module boundaries
and [verification guide](../verification.md) for the test gates.
