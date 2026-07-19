"""Scaffold test file.

The real test suites are mandated by CLAUDE.md / the PRD and will be filled in as P0
is implemented (metrics-first). Each of these is a placeholder that documents WHAT must
be tested and asserts the stub is not-yet-implemented, so the suite is green on a fresh
scaffold while making the obligations visible.

Mandatory suites (per PRD Tech Stack + docs/ANTI_GAMING.md):
  - eligibility gate (A-2)                    -> no ineligible artist ever passes
  - trust graph incl. gaming scenarios (A-3)  -> T-1..T-7 in ANTI_GAMING.md
  - de-bias / diversity re-rank (A-5)         -> output less concentrated than input
  - metrics computations (A-7)                -> correctness + direction tests
"""

import pytest

from app import debias, eligibility, metrics, trust
from app.shared.config import settings
from app.shared.types import Artist


def test_eligibility_is_a_hard_gate_stub():
    """A-2: filter_eligible must exist and be a hard pre-ranking gate (to implement)."""
    with pytest.raises(NotImplementedError):
        eligibility.filter_eligible([Artist(id="a", name="x")], settings.eligibility)


def test_trust_rewards_accuracy_not_volume_stub():
    """A-3 / Principle 3: trust_score is not a function of volume (to implement)."""
    with pytest.raises(NotImplementedError):
        trust.trust_score("curator-1")


def test_debias_stage_exists_separately_stub():
    """A-5: de-bias is its own stage (the inherited-bias trap) (to implement)."""
    with pytest.raises(NotImplementedError):
        debias.apply([])


def test_metrics_harness_exists_stub():
    """A-7 / P0-7: metrics harness is built first (to implement)."""
    with pytest.raises(NotImplementedError):
        metrics.coverage(set(), set())
