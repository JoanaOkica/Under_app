"""A-6 / P0-8: anti-gaming baseline — a build requirement, tested (Principle 5).

Every rule here maps to a threat (T-1..T-7) and at least one test in
docs/ANTI_GAMING.md. No trust/ranking code merges without the gaming-scenario test.
"""

from __future__ import annotations

from ..shared.types import Curation, Validation


def detect_sybils(account_ids: list[str]) -> set[str]:
    """T-1: flag accounts sharing an origin/behavioural cluster."""
    raise NotImplementedError("A-6/T-1: sybil detection not yet implemented")


def detect_duplicate(account_id: str) -> bool:
    """T-1: near-duplicate registration detection."""
    raise NotImplementedError("A-6/T-1: duplicate detection not yet implemented")


def is_validation_burst(validations: list[Validation]) -> bool:
    """T-2: correlated-time, correlated-source validation bursts."""
    raise NotImplementedError("A-6/T-2: burst detection not yet implemented")


def check_rate_limit(actor_id: str, action: str) -> bool:
    """T-2/T-5: True if the action is within the allowed rate."""
    raise NotImplementedError("A-6: rate limiting not yet implemented")


def requires_self_promo_disclosure(curation: Curation) -> bool:
    """T-3: curator surfacing their own artist identity must disclose (Principle 6)."""
    raise NotImplementedError("A-6/T-3: self-promo disclosure not yet implemented")


def detect_curation_ring(curator_ids: list[str]) -> set[str]:
    """T-3/T-6: reciprocal / cyclic curation among a closed group."""
    raise NotImplementedError("A-6/T-3: ring detection not yet implemented")
