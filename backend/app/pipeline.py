"""P0-5: the staged recommendation pipeline.

    retrieval (A-1) → eligibility gate (A-2) → affinity × trust rank (A-3/A-4)
    → de-bias + diversity re-rank (A-5)

Each stage is a separate, independently-tested module. This orchestrator only wires
them together in the correct order. The eligibility gate runs BEFORE ranking and is a
hard filter, never a soft penalty (Principle 2).
"""

from __future__ import annotations

from .shared.types import Listener, Recommendation


def recommend(listener: Listener, k: int = 20) -> list[Recommendation]:
    """Run the full staged pipeline for a listener.

    Order is load-bearing:
      1. A-1  content-first retrieval (cold-start safe candidate set)
      2. A-2  eligibility gate  — hard filter, BEFORE ranking
      3. A-3/A-4  affinity × trust × obscurity ranking
      4. A-5  explicit de-bias + diversity re-rank
    """
    raise NotImplementedError("P0-5: recommendation pipeline not yet implemented")
