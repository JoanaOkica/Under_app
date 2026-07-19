"""P0-3: the curation action — surface a track/artist WITH a written rationale.

The rationale is REQUIRED. It is the quality signal (the fix for Reddit's inconsistent
quality). This is NOT a like button.
"""

from __future__ import annotations

from datetime import datetime

from ..shared.types import Curation


class EmptyRationaleError(ValueError):
    """Raised when a curation is attempted without a written rationale."""


def curate(
    curator_id: str,
    track_id: str,
    rationale: str,
    now: datetime | None = None,
    is_self_promotion: bool = False,
) -> Curation:
    """Create a Curation. Empty/whitespace rationale must be rejected.

    On success also records the surfacing in the trust graph with the artist's
    popularity-at-surfacing snapshot (A-3), and applies rate limits (A-6/T-5).
    """
    raise NotImplementedError("P0-3: curation action not yet implemented")
