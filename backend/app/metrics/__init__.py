"""A-7 / P0-7: beyond-accuracy metrics — shipped, not hidden (Principle 4).

Built FIRST in the P0 order: the evaluation harness is how "surpasses competitors"
becomes a testable claim instead of a slogan. Formal definitions in docs/METRICS.md.

Each metric gets a correctness test (known answer on a tiny fixture) and a direction
test (e.g. concentrating exposure raises Gini). A regression in coverage or long-tail
share is treated as a bug.
"""

from __future__ import annotations

from datetime import datetime

from ..shared.types import AlgorithmReport, Recommendation


def coverage(recommended_ids: set[str], catalog_ids: set[str]) -> float:
    """% of catalog ever recommended — the honesty metric."""
    raise NotImplementedError("A-7: coverage not yet implemented")


def long_tail_share(recs: list[Recommendation], head_ids: set[str]) -> float:
    """Share of recommendations in the long tail — the objective, measured directly."""
    raise NotImplementedError("A-7: long_tail_share not yet implemented")


def gini_exposure(exposure_counts: list[int]) -> float:
    """Gini of exposure across artists. Lower is better (spread, not winner-take-all)."""
    raise NotImplementedError("A-7: gini_exposure not yet implemented")


def novelty(recs: list[Recommendation], pop_prob: dict[str, float]) -> float:
    """Average surprisal of recommended items w.r.t. global popularity."""
    raise NotImplementedError("A-7: novelty not yet implemented")


def serendipity(recs: list[Recommendation], listener_id: str) -> float:
    """Unexpected AND valued — the primary human success metric."""
    raise NotImplementedError("A-7: serendipity not yet implemented")


def intra_list_diversity(recs: list[Recommendation]) -> float:
    """Average pairwise embedding dissimilarity within a single list (anti-monoculture)."""
    raise NotImplementedError("A-7: intra_list_diversity not yet implemented")


def build_report(window_from: datetime, window_to: datetime) -> AlgorithmReport:
    """Assemble the public algorithm report (docs/METRICS.md report shape)."""
    raise NotImplementedError("A-7: build_report not yet implemented")
