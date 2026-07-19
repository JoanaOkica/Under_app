"""A-1: content-first retrieval — audio embeddings + vector index.

Every track is embedded from audio at ingest so a zero-play track is recommendable
on day one. Start lightweight (auto-tagging); do not upgrade without a measured
justification on the A-7 metrics harness.

Stubs only — no model weights are downloaded here.
"""

from __future__ import annotations

from ..shared.types import Embedding


class EmbeddingModel:
    """Wrapper around a pretrained lightweight auto-tagging model (e.g. MusiCNN)."""

    def embed(self, audio: bytes) -> Embedding:
        """Deterministically map audio to a fixed-dim embedding. No plays required."""
        raise NotImplementedError("A-1: audio embedding not yet implemented")


class VectorIndex:
    """Approximate nearest-neighbour index over audio embeddings."""

    def add(self, track_id: str, vector: Embedding) -> None:
        raise NotImplementedError("A-1: vector index add not yet implemented")

    def query(self, vector: Embedding, k: int) -> list[str]:
        """Return candidate track ids regardless of play count (cold-start safe)."""
        raise NotImplementedError("A-1: vector index query not yet implemented")
