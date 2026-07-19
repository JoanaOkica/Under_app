"""A-2 / P0-2: the eligibility ceiling — the r/listentothis rule, in code.

Artists at or above the configurable popularity threshold are INELIGIBLE for
recommendation surfaces. This is a HARD GATE that runs BEFORE ranking, never a soft
penalty (Principle 2: the eligibility ceiling is sacred).

This module must be unit-tested to guarantee no ineligible artist ever passes through.
"""

from __future__ import annotations

from ..shared.config import EligibilityConfig, settings
from ..shared.types import Artist


def is_eligible(artist: Artist, config: EligibilityConfig = settings.eligibility) -> bool:
    """Pure function of PUBLIC popularity metadata + config.

    Must not read any ranking, revenue, or engagement signal (Principles 1 & 2).
    """
    raise NotImplementedError("A-2: eligibility check not yet implemented")


def filter_eligible(
    artists: list[Artist], config: EligibilityConfig = settings.eligibility
) -> list[Artist]:
    """Remove ineligible artists from the candidate set. Applied before ranking."""
    raise NotImplementedError("A-2: eligibility filter not yet implemented")
