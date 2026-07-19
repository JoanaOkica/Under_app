# CLAUDE.md — Crate

**Crate** is a discovery platform for music that hasn't broken yet. Listeners become curators,
reputation is earned by finding artists *early and correctly*, and the recommendation engine is
explicitly built to fight the popularity bias that every mainstream algorithm is structurally
stuck with.

This file governs every decision in this repository. When a change conflicts with a principle
below, the principle wins. These are not aspirations — they are constraints. Treat a violation
as a build-breaking bug.

---

## Principles (non-negotiable)

1. **Revenue must never influence ranking.**
   No paid placement, no promoted artists, no artist-pays-for-discovery. If a monetization idea
   touches the recommendation surface in any way, it is **rejected by default**. Ranking code
   must not import, read, or branch on any billing/payment/subscription signal. Paid placement
   is permanently rejected, not deferred.

2. **The eligibility ceiling is sacred.**
   Artists above the configurable popularity threshold are **not recommended**, regardless of
   engagement upside or revenue. The ceiling is a hard gate that runs **before** ranking, never
   a soft penalty that ranking can outweigh.

3. **Reputation rewards accuracy, never volume or popularity.**
   No XP, no streaks, no leaderboards, no karma. Trust rises only from **early correct discovery**
   validated by *independent* downstream listeners. A curator who posts more does not thereby
   rank higher. (See Unknown Band as the cautionary precedent — gamification corrupts the signal
   and repels the taste-driven audience.)

4. **Beyond-accuracy metrics are shipped, not hidden.**
   Catalog coverage, long-tail share, Gini of exposure, novelty, serendipity, and intra-list
   diversity are computed and reported **publicly**. A regression in coverage or long-tail share
   is treated as a bug with the same severity as a crash.

5. **Anti-gaming is a build requirement, tested like any other feature.**
   Independence checks, rate limits, sybil/duplicate detection, and self-promotion disclosure
   ship from MVP. **Every anti-gaming rule needs a test case.** No trust or ranking code merges
   without the corresponding gaming-scenario test.

6. **Artists are stakeholders, not inventory.**
   Discovery signal flows back to artists; they are **never** charged for it. No pay-to-pitch,
   ever.

7. **Honesty about noise.**
   Less mainstream means noisier recommendations — this is a measured research tradeoff, not a
   temporary flaw. Say so in the product rather than overpromising. The curator trust layer
   exists specifically to pay down this noise cost, not to hide it.

---

## What this product optimizes

Crate optimizes **serendipitous discovery of long-tail music that the listener will actually
value**, subject to a hard constraint on catalog eligibility.

It explicitly does **NOT** optimize:
- session length
- DAU / MAU
- time-on-app
- engagement of any kind

These are not success metrics here. Do not add them as success metrics. Do not optimize ranking
against them.

## The moat, stated plainly

Crate does not compete with Spotify on recommendation *accuracy* — that is an unwinnable arms
race against orders of magnitude more interaction data. Crate competes on a **different objective
function**: surfacing genuinely obscure, high-quality music. Popularity bias is structural for
incumbents (a retention-optimized service is commercially safer recommending familiar music), so
they cannot adopt this objective function without hurting their core business. **That gap is the
moat.** The curator trust graph (accuracy-of-taste, not popularity-of-post) is the piece no
competitor has.

## The one trap that must never be forgotten

Going content-based does **not** de-bias anything by itself. Cold-start recommenders can *inherit
popularity bias and suffer it more severely*, because without interaction data they infer
popularity from content features and over-predict cold items that merely resemble popular warm
ones. Therefore **de-biasing is an explicit, separate, independently-tested stage**
(`backend/app/debias/`). Never assume the pipeline is unbiased because it is content-first.

---

## Explicitly rejected (do not build without explicit human go-ahead)

- **Paid placement / promoted artists** — permanently rejected under Principle 1. Not deferred.
- **Gamified reputation** (XP, streaks, leaderboards) — Principle 3.
- **Engagement-optimized ranking** — reintroduces the exact bias Crate exists to fight.
- **Pure collaborative filtering as the primary signal** — cannot serve cold-start artists; it
  is the incumbents' game. (CF as a *supplementary* signal is a gated P2 that requires re-running
  the popularity-bias evaluation first.)
- **Multi-genre expansion before one scene works** — breadth is how this becomes a worse Spotify.

## Build order (from the PRD)

Governance docs first, then scaffold, then **stop for human review**. After approval, P0 is
built and measured **metrics-first**:

```
P0-7 metrics harness  →  P0-1 ingest + embeddings  →  P0-2 eligibility gate
→ P0-5 pipeline skeleton  →  P0-3 curation action  →  P0-4 trust graph
→ P0-8 anti-gaming  →  P0-9 curator profiles  →  P0-6 playback
```

Metrics first is deliberate: the evaluation harness is how "surpasses competitors" becomes a
testable claim instead of a slogan.

## Where the rules live in code

| Principle | Enforced in |
|---|---|
| Eligibility ceiling is sacred | `backend/app/eligibility/` (hard gate, unit-tested) |
| Reputation rewards accuracy | `backend/app/trust/` (gaming-scenario tests) |
| Explicit de-biasing | `backend/app/debias/` (its own module + tests) |
| Metrics shipped publicly | `backend/app/metrics/` + `frontend/src/transparency/` |
| Anti-gaming is tested | `backend/app/antigaming/` (every rule has a test) |

See `docs/ALGORITHM.md`, `docs/ANTI_GAMING.md`, and `docs/METRICS.md` for the full specs.
