"""A-5: explicit popularity de-biasing + diversity re-rank.

⚠️ THIS MODULE EXISTS BECAUSE OF THE INHERITED-POPULARITY-BIAS TRAP (docs/ALGORITHM.md).
Going content-based does NOT de-bias anything by itself — cold-start recommenders can
inherit popularity bias and suffer it MORE severely by over-predicting cold items that
merely resemble popular warm ones.

This is a SEPARATE, INDEPENDENTLY-TESTED stage. Its tests must assert the output
distribution is LESS popularity-concentrated than the input (via the Gini / long-tail
metrics in docs/METRICS.md). Weakening this silently is a build-breaking bug (Principle 4).
"""

from __future__ import annotations

from ..shared.config import DebiasConfig, settings
from ..shared.types import Recommendation


def inverse_popularity_reweight(
    recs: list[Recommendation], config: DebiasConfig = settings.debias
) -> list[Recommendation]:
    """Push attention toward the long tail on purpose."""
    raise NotImplementedError("A-5: inverse-popularity reweight not yet implemented")


def diversity_rerank(
    recs: list[Recommendation], config: DebiasConfig = settings.debias
) -> list[Recommendation]:
    """Re-rank to prevent one artist/sound monopolising a list (feeds ILD metric)."""
    raise NotImplementedError("A-5: diversity re-rank not yet implemented")


def apply(
    recs: list[Recommendation], config: DebiasConfig = settings.debias
) -> list[Recommendation]:
    """Full A-5 stage: inverse-popularity reweight, then diversity re-rank."""
    raise NotImplementedError("A-5: debias stage not yet implemented")
