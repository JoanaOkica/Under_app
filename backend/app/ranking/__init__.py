"""A-3/A-4 / P0-5: ranking — affinity × trust × obscurity.

Combines predicted affinity, curator trust weight (A-3), and an obscurity bonus.
Taste-neighbour matching (A-4) matches listeners to CURATORS whose taste aligns,
not item-item collaborative filtering.

MUST NOT read revenue/billing signals (Principle 1) or engagement signals.
De-biasing and diversity happen downstream in `debias/` (A-5), never here.
"""

from __future__ import annotations

from ..shared.types import Listener, Recommendation, Track


def match_curators(listener: Listener, k: int) -> list[str]:
    """A-4: return curator ids whose taste vectors align with the listener."""
    raise NotImplementedError("A-4: taste-neighbour matching not yet implemented")


def affinity(track: Track, listener: Listener) -> float:
    """Predicted affinity between a track and a listener (content-based)."""
    raise NotImplementedError("A-4: affinity not yet implemented")


def obscurity_bonus(track: Track) -> float:
    """Reward long-tail obscurity. Does not read revenue/engagement."""
    raise NotImplementedError("A-3: obscurity bonus not yet implemented")


def rank(
    candidates: list[Track], listener: Listener
) -> list[Recommendation]:
    """Score candidates by affinity × trust × obscurity. Pre-diversity-re-rank."""
    raise NotImplementedError("A-3/A-4: ranking not yet implemented")
