// Shared frontend types for Crate. Mirror of backend/app/shared/types.py.
// Typed stubs only — extend as P0 surfaces are implemented.

export type Embedding = number[];

export interface Artist {
  id: string;
  name: string;
  // Public popularity metadata drives the eligibility ceiling (A-2). Display-only
  // on the frontend — the client never re-ranks by it.
  monthlyListeners?: number;
  followerCount?: number;
}

export interface Track {
  id: string;
  artistId: string;
  title: string;
  // Playable in place via embed/link (P0-6). No hosting, no licensing.
  embedUrl?: string;
}

export interface Curator {
  id: string;
  handle: string;
  // Derived from the trust graph (A-3) — never a settable field. Accuracy, not volume.
  trustScore: number;
}

export interface Curation {
  id: string;
  curatorId: string;
  trackId: string;
  // Required written rationale — the quality signal, not a like button (P0-3).
  rationale: string;
  createdAt: string;
  isSelfPromotion: boolean;
}

export interface Recommendation {
  trackId: string;
  surfacingCuratorId?: string;
  score: number;
  // Optional explanation ("surfaced early by X; 40 independent listeners agreed") — P1.
  explanation?: string;
}

// The public algorithm report (A-7 / Principle 4). See docs/METRICS.md.
export interface AlgorithmReport {
  window: { from: string; to: string };
  coverage: number;
  longTailShare: number;
  giniExposure: number;
  novelty: number;
  serendipity: number;
  intraListDiversity: number;
  accuracy: Record<string, number>;
  baseline: Record<string, number>;
  antiGaming: Record<string, number>;
}
