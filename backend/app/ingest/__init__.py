"""P0-1: catalog ingest + audio embedding.

Tracks are ingested with metadata; an audio embedding (A-1) is computed at ingest
via a batch/queue so zero-play tracks become recommendable immediately.

Catalog source is an open question (Bandcamp/SoundCloud APIs, artist submission, or
hybrid — PRD). No real catalog ingest happens in the scaffold.
"""

from __future__ import annotations

from ..shared.types import Track


def ingest_track(raw: dict) -> Track:
    """Normalise raw catalog metadata into a Track and enqueue embedding."""
    raise NotImplementedError("P0-1: ingest not yet implemented")


def enqueue_embedding(track: Track) -> None:
    """Queue the track for batch audio embedding (A-1)."""
    raise NotImplementedError("P0-1: embedding queue not yet implemented")
