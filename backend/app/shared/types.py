"""Shared domain types for Crate.

Typed stubs only — no behaviour. These mirror the entities named in the PRD and
`docs/ALGORITHM.md`. Fields are intentionally minimal; extend as P0 is implemented.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum

# A vector store returns embeddings as plain float lists at the boundary.
Embedding = list[float]


class Scene(str, Enum):
    """The beachhead is a single scene, not all music (PRD Non-Goal 6).

    The specific launch scene is an open product question; this enum exists so the
    single-scene constraint is representable in code from day one.
    """

    UNSET = "unset"


@dataclass
class Artist:
    id: str
    name: str
    # Public popularity metadata drives the eligibility ceiling (A-2). Never a
    # ranking input directly — only the eligibility gate reads it.
    monthly_listeners: int | None = None
    follower_count: int | None = None
    scene: Scene = Scene.UNSET


@dataclass
class Track:
    id: str
    artist_id: str
    title: str
    # A-1: audio embedding computed at ingest so zero-play tracks are recommendable.
    embedding: Embedding | None = None
    # Playable in place via embed/link (P0-6). No hosting, no licensing.
    embed_url: str | None = None


@dataclass
class Curator:
    id: str
    handle: str
    # Trust is derived (A-3), never stored as a settable field. Present here as a
    # cached read-model value; the source of truth is the trust graph.
    trust_score: float = 0.0


@dataclass
class Listener:
    id: str
    # Taste vector used for taste-neighbour matching to curators (A-4).
    taste_vector: Embedding | None = None


@dataclass
class Curation:
    """A curation action (P0-3): surfacing a track/artist WITH a written rationale.

    The rationale is required — it is the quality signal, not a like button.
    """

    id: str
    curator_id: str
    track_id: str
    rationale: str
    created_at: datetime
    # Immutable record of the artist's popularity at the moment of surfacing, so
    # "earliness" cannot be faked later (A-3 / ANTI_GAMING T-4).
    artist_popularity_at_surfacing: int | None = None
    # Self-promotion disclosure (A-6 / ANTI_GAMING T-3).
    is_self_promotion: bool = False


@dataclass
class Validation:
    """An independent listener/curator validating a surfaced artist (A-3).

    `arrival_path` records how the validator reached the artist so the independence
    check can discount validations that came via the same curator (A-6 / T-2).
    """

    id: str
    validator_id: str
    artist_id: str
    created_at: datetime
    arrival_path: str | None = None


@dataclass
class Recommendation:
    """A single ranked recommendation surfaced to a listener."""

    track_id: str
    surfacing_curator_id: str | None
    score: float
    # Optional human-readable explanation (P1). Kept here so the field exists early.
    explanation: str | None = None


@dataclass
class AlgorithmReport:
    """Public, shipped metrics (A-7 / Principle 4). See docs/METRICS.md."""

    window_from: datetime
    window_to: datetime
    coverage: float = 0.0
    long_tail_share: float = 0.0
    gini_exposure: float = 0.0
    novelty: float = 0.0
    serendipity: float = 0.0
    intra_list_diversity: float = 0.0
    accuracy: dict[str, float] = field(default_factory=dict)
    baseline: dict[str, float] = field(default_factory=dict)
    anti_gaming: dict[str, float] = field(default_factory=dict)
