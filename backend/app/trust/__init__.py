"""A-3 / P0-4: the curator trust graph — the moat.

Trust rises from EARLY + CORRECT + INDEPENDENTLY-VALIDATED discovery. Never from
volume, post count, follower count, or raw vote totals (Principle 3).

Must be unit-tested against the gaming scenarios in docs/ANTI_GAMING.md.
"""

from __future__ import annotations

from datetime import datetime

from ..shared.config import TrustConfig, settings
from ..shared.types import Curation, Validation


def record_surfacing(curation: Curation) -> None:
    """Record a curator surfacing an artist, capturing popularity-at-surfacing.

    The immutable popularity snapshot is what makes 'earliness' un-fakeable (T-4).
    """
    raise NotImplementedError("A-3: record_surfacing not yet implemented")


def record_validation(validation: Validation) -> None:
    """Record downstream validation, capturing arrival_path for independence (T-2)."""
    raise NotImplementedError("A-3: record_validation not yet implemented")


def is_independent(validation: Validation, surfacing_curator_id: str) -> bool:
    """True only if the validator did NOT arrive via the surfacing curator (A-6/T-2)."""
    raise NotImplementedError("A-6: independence check not yet implemented")


def trust_score(
    curator_id: str,
    now: datetime | None = None,
    config: TrustConfig = settings.trust,
) -> float:
    """Compute trust from early-correct, independently-validated discovery only.

    NOT a function of volume or popularity (Principle 3).
    """
    raise NotImplementedError("A-3: trust_score not yet implemented")
