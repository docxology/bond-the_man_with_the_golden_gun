"""Tests for the SOLEX MissionProvider (frozen bond-api protocol, real data)."""

from __future__ import annotations

import ast
from pathlib import Path

import pytest

from bond_api.protocol import (
    MissionProvider as Protocol,
    Provenance,
    run_mission,
)
from bond_api.registry import GadgetRegistry
from bond_api.serialization import from_json, to_json

from the_man_with_the_golden_gun.mission import (
    CODENAME,
    FILM,
    SEED,
    GADGETS,
    MissionProvider,
    _input_hash,
    mission_id,
    register_gadgets,
    run_domain,
)


def test_provider_satisfies_protocol() -> None:
    assert isinstance(MissionProvider(), Protocol)


def test_identity() -> None:
    provider = MissionProvider()
    assert provider.film == FILM == "the_man_with_the_golden_gun"
    assert provider.brief().codename == CODENAME == "SOLEX"
    assert mission_id() == {"film": FILM, "codename": CODENAME, "version": "2026.12.30"}


def test_codename_constant_is_bound_to_the_pure_layer() -> None:
    """The adapter's codename and the pure-layer constant cannot diverge.

    `declarations.MISSION_CODENAME` exists so token generation and the config
    gate never need the `bond_api` adapter; this test is what stops it from
    becoming a second, drifting copy of `mission.CODENAME`.
    """
    from the_man_with_the_golden_gun.declarations import MISSION_CODENAME

    assert MISSION_CODENAME == CODENAME
    assert MissionProvider().brief().codename == MISSION_CODENAME


def test_brief_objectives_and_assets() -> None:
    brief = MissionProvider().brief()
    assert len(brief.objectives) == 6
    assert len(brief.assets) == 6
    assert any(c.kind == "determinism" for c in brief.constraints)


def test_manuscript_config_objectives_match_the_brief() -> None:
    """`manuscript/config.yaml` restates the brief's objectives; they must agree.

    The config block is what the manuscript narrates. Without this binding it
    could quietly describe a mission the provider no longer runs — which is
    exactly the drift that left the config listing three objectives while the
    provider declared six.
    """
    from the_man_with_the_golden_gun.manuscript_variables import load_manuscript_config

    declared = tuple(load_manuscript_config()["mission"]["objectives"])
    assert declared == MissionProvider().brief().objectives


def test_gadget_registry_covers_every_domain_module() -> None:
    """Each domain module contributes at least one gadget under its own prefix.

    Guards the discovery surface: a module can be added to the core and left
    unexposed to the fleet, and that omission is otherwise silent.
    """
    gadgets = GADGETS()
    for prefix in ("solar_", "lair_", "duel", "deadline_"):
        assert any(name.startswith(prefix) for name in gadgets), f"no gadget exposed for {prefix!r}"
    assert len(gadgets) == len(set(gadgets)) == 22


def test_plan_steps() -> None:
    plan = MissionProvider().plan(MissionProvider().brief())
    assert len(plan.steps) == 7
    assert plan.steps[-1].action == "attach_provenance"


def test_run_mission_full_flow() -> None:
    from bond_api.protocol import ReconRequest

    debrief = run_mission(MissionProvider(), ReconRequest(goal="survey the SOLEX domain"))
    assert debrief.outcome.success is True
    assert len(debrief.lessons) == 6
    # integrated results present
    assert debrief.outcome.results["integrated"]["max_duel_bounty"] == 13.0
    assert debrief.outcome.provenance.seed == SEED


def test_execute_deterministic() -> None:
    provider = MissionProvider()
    plan = provider.plan(provider.brief())
    first = provider.execute(plan)
    second = provider.execute(plan)
    assert first.results == second.results
    assert first.provenance == second.provenance
    assert first.provenance.input_hash == second.provenance.input_hash


def test_input_hash_deterministic() -> None:
    assert _input_hash() == _input_hash()
    assert len(_input_hash()) == 64


def test_provenance_fields() -> None:
    outcome = MissionProvider().execute(MissionProvider().plan(MissionProvider().brief()))
    p: Provenance = outcome.provenance
    assert p.seed == 3
    assert p.wall_time_s == 0.0
    assert p.input_hash != ""


def test_serialization_roundtrip() -> None:
    provider = MissionProvider()
    outcome = provider.execute(provider.plan(provider.brief()))
    text = to_json(outcome)
    decoded = from_json(text)
    assert decoded == outcome


def test_gadgets_registration() -> None:
    registry = GadgetRegistry()
    register_gadgets(registry)
    assert registry.contains(FILM, "solar_field")
    assert registry.contains(FILM, "duel_max_bounty")
    assert len(registry.gadgets_for(FILM)) == len(GADGETS())


def test_gadget_callable() -> None:
    registry = GadgetRegistry()
    register_gadgets(registry)
    allocate = registry.lookup(FILM, "solar_optimal_allocation")
    assert allocate(registry.lookup(FILM, "solar_field"), 140.0) == ("bravo", "charlie")
    max_bounty = registry.lookup(FILM, "duel_max_bounty")
    total, selected = max_bounty(registry.lookup(FILM, "duels"))
    assert total == 13.0
    assert selected[0] == "B"


def test_run_domain_shape() -> None:
    domain = run_domain()
    assert set(domain) == {"solar", "tracking", "lair", "flows", "duel", "deadline", "integrated"}
    assert domain["lair"]["escape_distance"] == 4
    assert domain["duel"]["total_bounty"] == 13.0
    # deepened solvers
    assert domain["tracking"]["field_daily_energy_kwh"] == pytest.approx(1441.72, abs=0.5)
    assert domain["flows"]["edge_connectivity"] == 3.0
    assert domain["flows"]["num_disjoint_routes"] == 3
    assert domain["deadline"]["max_profit"] == 18.0
    assert domain["deadline"]["selected_jobs"] == ["E", "C", "B"]


def _bond_api_importers(src_dir: Path) -> set[str]:
    importers: set[str] = set()
    for path in sorted(src_dir.glob("*.py")):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                if any(alias.name == "bond_api" or alias.name.startswith("bond_api.") for alias in node.names):
                    importers.add(path.name)
            elif isinstance(node, ast.ImportFrom) and node.module:
                if node.module == "bond_api" or node.module.startswith("bond_api."):
                    importers.add(path.name)
    return importers


def test_only_protocol_modules_import_bond_api() -> None:
    """Pin the `src/` boundary: the six domain modules must stay stdlib-only."""
    src_dir = Path(__file__).resolve().parents[1] / "src" / "the_man_with_the_golden_gun"
    importers = _bond_api_importers(src_dir)
    assert importers == {"mission.py", "mission_cli.py"}


def test_bond_api_import_scanner_catches_a_planted_import(tmp_path: Path) -> None:
    """Positive control for the layer-contract scanner."""
    (tmp_path / "clean.py").write_text("import math\n", encoding="utf-8")
    (tmp_path / "bad.py").write_text("from bond_api.protocol import ReconRequest\n", encoding="utf-8")
    assert _bond_api_importers(tmp_path) == {"bad.py"}
