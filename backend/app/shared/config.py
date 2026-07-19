"""Central configuration for Crate.

The eligibility ceiling (A-2) is *configurable* but *sacred* (Principle 2): the value
lives here so it is auditable and testable, and the gate reads it — nothing in ranking
may override it.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class EligibilityConfig:
    """The r/listentothis rule, in code (A-2).

    Artists at or above these thresholds are INELIGIBLE for recommendation surfaces.
    Exact launch values are an open question (PRD Open Questions); placeholders here.
    """

    max_monthly_listeners: int = 50_000
    max_follower_count: int = 50_000


@dataclass(frozen=True)
class TrustConfig:
    """Parameters for the curator trust graph (A-3) and its anti-gaming (A-6).

    Validation-window length is an open question (PRD): too short rewards
    hype-chasing, too long makes reputation unresponsive.
    """

    validation_window_days: int = 90
    # Validations arriving via the same curator count for (near) nothing (T-2).
    dependent_validation_weight: float = 0.0


@dataclass(frozen=True)
class DebiasConfig:
    """Explicit de-bias + diversity re-rank (A-5). Its own stage on purpose."""

    inverse_popularity_strength: float = 1.0
    diversity_lambda: float = 0.5  # trade-off in the diversity re-rank


@dataclass(frozen=True)
class Settings:
    eligibility: EligibilityConfig = EligibilityConfig()
    trust: TrustConfig = TrustConfig()
    debias: DebiasConfig = DebiasConfig()
    # A-1: lightweight auto-tagging embedding by default. Do not upgrade without a
    # measured justification on the A-7 harness.
    embedding_model: str = "musicnn-lite"
    embedding_dim: int = 200


settings = Settings()
