# Crate — Product Requirements Document (v0.1, MVP scaffold)

**Working name:** Crate *(from crate-digging — placeholder, rename freely)*
**Codename:** `crate`
**Type:** Web-first platform (responsive), mobile later
**Status:** Draft for initial scaffold
**One line:** Crate is a discovery platform for music that hasn't broken yet — where listeners become curators, reputation is earned by finding artists *early and correctly*, and the recommendation engine is explicitly built to fight the popularity bias that every mainstream algorithm is structurally stuck with.

---

## Positioning (read first — this governs every decision below)

**Crate does not compete with Spotify on recommendation accuracy.** That is an unwinnable
arms race against orders of magnitude more interaction data. Crate competes on a **different
objective function**: surfacing genuinely obscure, high-quality music.

This is defensible because popularity bias is not a bug the incumbents will fix — it is
structural. Recommender systems favor popular items in a "rich get richer" feedback loop,
partly because listeners prefer familiar music, which makes recommending popular tracks the
*safer* choice for a retention-optimized streaming service. Spotify cannot adopt Crate's
objective function without hurting its core business. **That gap is the moat.**

Crate also does not compete with Reddit on community. r/listentothis (~18M members) already
proved the demand and even enforces rules against posting artists with large followings.
The two consistently cited weaknesses of Reddit-based discovery are **inconsistent quality**
and **no built-in streaming integration**. Those two weaknesses are Crate's product spec.

**Cautionary precedents (study before building):**
- **Musicboard** ("Letterboxd for music", ~462k downloads) has suffered outages, website
  downtime, and Play Store removal — a sustainability warning for this exact category.
- **Unknown Band** does blind metadata-free discovery but is built on XP, achievements,
  daily streaks and global rankings. Crate must **not** do this (see Principle 4).

---

## Problem Statement

An enormous volume of new music is released daily, and independent artists without an existing
audience generate none of the early signals (saves, repeats, playlist adds) that algorithms
need to promote them. Listeners who actively *want* underground music are pushed into an echo
chamber — a common complaint is that algorithmic radio simply replays what the listener already
knows instead of surfacing anyone new. The people doing genuine discovery work — peer
curators — are scattered across Reddit, Discord, and blogs, where their taste is invisible,
unrewarded, and unverifiable, and where quality is inconsistent and nothing is playable in place.

## Evidence Base (every feature must trace to a line here)

**Demand is proven and community-validated**
- r/listentothis (~18M) and r/indieheads (~1.2M) sustain daily pre-hype discovery at scale.
- r/listentothis **enforces a follower ceiling** on posted artists — a community-invented,
  community-policed anti-popularity rule. Crate implements this in code (see A-2).
- Reddit discovery's named strengths: genuine fan recommendations, breadth, active
  discussion, free. Named weaknesses: **inconsistent quality**, **no streaming integration**.

**The incumbent failure is structural, not incidental**
- Popularity bias produces a "rich get richer" loop that keeps long-tail artists undiscovered.
- Listeners prefer familiar music, so popular recommendations are commercially safer — the
  bias is economically load-bearing for incumbents.
- Listener complaints describe algorithmic radio as an echo chamber that disadvantages both
  new artists and listeners seeking them.

**The technical opening**
- CF systems cannot recommend obscure artists at all (cold start: no interaction history).
  Content-based and hybrid techniques are required for these items.
- **Critical trap:** cold-start recommenders can *inherit popularity bias and suffer it more
  severely*, because without interaction data they infer popularity from content features and
  over-predict cold items that merely resemble popular warm ones. → De-biasing must be an
  **explicit, separate stage**, never assumed as a side effect of going content-based.
- Lightweight audio auto-tagging embeddings (e.g. MusiCNN) have outperformed much heavier
  architectures in content-based and hybrid recommenders → strong results without huge compute.
- **Honest tradeoff:** research on less-mainstream recommendation finds that recommending
  less mainstream tracks comes at the price of **noisier recommendations**. The curator trust
  layer (A-3) exists specifically to pay down this noise cost.

---

## THE ALGORITHM (the core differentiator — build this deliberately)

### Objective function
Crate optimizes **serendipitous discovery of long-tail music that the listener will actually
value**, subject to a hard constraint on catalog eligibility. It explicitly does **not**
optimize session length, DAU, or engagement.

Formally, ranking balances three terms: *predicted affinity* × *curator trust weight* ×
*obscurity bonus*, with a diversity re-rank applied to the final list.

### A-1 — Content-first retrieval (solves cold start)
Every track is embedded from audio at ingest using a pretrained audio model, so a track with
**zero plays is recommendable on day one**. This is the capability CF-based incumbents
structurally lack for unknown artists. Start with a lightweight auto-tagging embedding model;
do not reach for heavyweight architectures without measured justification.

### A-2 — Eligibility ceiling (the r/listentothis rule, in code)
Artists above a configurable popularity threshold (monthly listeners / follower count from
public metadata) are **ineligible for recommendation surfaces**. This is a hard gate before
ranking, not a soft penalty. It is the single clearest statement of what Crate is for, and
it is community-proven at 18M-member scale.
*Open: the threshold value, and whether artists "graduate out" gracefully (see Open Questions).*

### A-3 — Curator trust graph (the moat — no competitor has this)
Reputation is earned by **early correct discovery**, not by popularity or volume.

A curator's trust score rises when an artist they surfaced *while obscure* is subsequently
validated by **independent** listeners/curators who did not encounter it through that curator.
This is deliberately prediction-market-like: it rewards being *early and right*.

Why this matters:
- It is the direct fix for Reddit's "inconsistent quality" weakness — signal quality becomes
  measurable rather than vibes-based.
- It is **structurally hard to game**: inflating it requires manufacturing genuinely
  independent downstream validation, not just votes or alt accounts.
- It is what Reddit karma fundamentally cannot do — karma rewards a post's popularity, not
  the accuracy of a taste.

Trust scores weight recommendations: a high-trust curator's pick propagates further.

### A-4 — Taste-neighbor matching (not item-similarity)
Match listeners to *curators* whose taste vectors align, rather than "people who liked X also
liked Y." This works with far less data than classic CF and keeps humans in the loop, which is
the product's whole premise.

### A-5 — Explicit popularity de-biasing & diversity re-rank
A separate, testable post-processing stage applies inverse-popularity weighting and a
diversity re-rank over the candidate list. **This must exist as its own module with its own
tests** — because of the inherited-bias trap in A-2/Evidence: going content-based does not
de-bias anything by itself.

### A-6 — Anti-gaming (first-class, not an afterthought)
Visible reputation invites manipulation (sybils, vote brigades, artist self-promotion rings).
Required from MVP: independence checks in trust propagation (validation from listeners who
arrived via the same curator counts for little or nothing), rate limits, sybil/duplicate
detection, and artist-self-promotion disclosure. Every anti-gaming rule needs a test case.

### A-7 — Evaluation: beyond-accuracy metrics, published openly
Tracked and reported from day one, alongside (not instead of) accuracy:
| Metric | Why |
|---|---|
| Catalog coverage | % of catalog ever recommended — the honesty metric |
| Long-tail share of recommendations | Direct measure of the objective function |
| Gini coefficient of exposure | Concentration of attention across artists |
| Novelty | How unknown recommended items are to the user |
| Serendipity | Unexpected *and* valued — the actual product goal |
| Intra-list diversity | Anti-monoculture within a single list |

**Strategic note (marketing + product in one):** Crate can publish these numbers. Incumbents
structurally cannot publish their long-tail coverage without embarrassment. **Radical
transparency about the algorithm's distribution is a marketing weapon disguised as an
evaluation framework.** Ship a public "algorithm report."

### Explicitly rejected algorithmic choices
- **Pure collaborative filtering as the primary signal** — cannot serve cold-start artists;
  it is the incumbents' game.
- **Engagement-optimized ranking** — would reintroduce the exact bias Crate exists to fight.
- **Gamified reputation** (XP, streaks, leaderboards) — see Unknown Band. Corrupts the trust
  signal by rewarding volume over accuracy, and repels the taste-driven audience.

---

## Goals
1. Surface genuinely obscure music that listeners actually value (serendipity, measured).
2. Make peer curation **visible, owned, and rewarded** on accuracy — not popularity.
3. Fix Reddit's two named weaknesses: inconsistent quality, no playable integration.
4. Give independent artists a discovery path that isn't pay-to-pitch.
5. Be honest and legible about how ranking works — transparency as differentiation.

## Non-Goals (MVP)
1. **Not a streaming service.** No licensing, no hosting full catalogs. Crate links out/embeds.
2. **Not a general social network.** No follower-count vanity, no broadcast feed.
3. **No pay-to-pitch / paid placement, ever.** Revenue must never touch ranking (see Principles).
4. **No gamification of curation** (XP, streaks, leaderboards).
5. **No engagement metrics as success criteria** (DAU, session length).
6. **Not all genres at launch** — a single scene first (see Beachhead).

## Principles (put verbatim in `CLAUDE.md`)
1. **Revenue must never influence ranking.** No paid placement, no promoted artists, no
   artist-pays-for-discovery. If a monetization idea touches the recommendation surface,
   it is rejected by default.
2. **The eligibility ceiling is sacred.** Popular artists are not recommended, regardless of
   engagement upside.
3. **Reputation rewards accuracy, never volume or popularity.** No XP, no streaks, no leaderboards.
4. **Beyond-accuracy metrics are shipped, not hidden.** Coverage and long-tail share are
   reported publicly and regressions are treated as bugs.
5. **Anti-gaming is a build requirement**, tested like any other feature.
6. **Artists are stakeholders, not inventory.** Discovery signal flows back to them; they are
   never charged for it.
7. **Honesty about noise.** Less mainstream means noisier. Say so in the product rather than
   overpromising.

---

## Target Users
- **Beachhead — one scene, not all music.** Pick a single genre/scene where discovery is the
  acute bottleneck and the community already self-identifies as taste-makers (candidates:
  experimental/leftfield, bedroom pop, lo-fi/beat scene, noise/industrial). Breadth is how
  this product becomes a worse Spotify.
- **The peer curator** — already does this work on Reddit/Discord for free and invisibly.
- **The deep listener** — wants pre-hype discovery, actively distrusts algorithmic radio.
- **The independent artist** — cannot generate the early signals algorithms need; wants
  discovery that isn't pay-to-pitch.

## User Stories
- As a deep listener, I want recommendations from people whose taste has a track record, so I
  stop wading through inconsistent Reddit threads.
- As a curator, I want credit when I find someone early and they're later validated, so my
  taste is worth something.
- As a listener, I want to actually play what's recommended without leaving for another app.
- As an artist with 40 monthly listeners, I want a real chance of being surfaced on merit.
- As a skeptic, I want to see how the ranking works and what share of the catalog gets exposure.

## Requirements

### Must-Have (P0) — MVP
| # | Requirement | Acceptance criteria |
|---|-------------|---------------------|
| P0-1 | **Catalog ingest + audio embeddings** | Tracks ingested with metadata; audio embedding computed at ingest; zero-play tracks are recommendable (A-1). |
| P0-2 | **Eligibility ceiling** | Configurable popularity threshold enforced as a hard gate before ranking; unit-tested; ineligible artists never appear on recommendation surfaces (A-2). |
| P0-3 | **Curation action** | A curator surfaces a track/artist with a short written rationale (text is required — it's the quality signal). Not a like button. |
| P0-4 | **Curator trust graph** | Trust score computed from early-correct discovery with independence checks; weights ranking; unit-tested against gaming scenarios (A-3, A-6). |
| P0-5 | **Recommendation pipeline** | Retrieval (A-1) → eligibility gate (A-2) → affinity × trust ranking (A-3/A-4) → de-bias + diversity re-rank (A-5). Each stage separately testable. |
| P0-6 | **Playable integration** | Recommended music is playable in place via embeds/links (fixes Reddit's second named weakness). No hosting/licensing. |
| P0-7 | **Metrics & public algorithm report** | Coverage, long-tail share, Gini, novelty, serendipity, ILD computed and exposed (A-7). |
| P0-8 | **Anti-gaming baseline** | Independence checks, rate limits, sybil/duplicate detection, self-promo disclosure — each with tests (A-6). |
| P0-9 | **Curator profiles** | A curator's history and track record are visible and portable — taste as owned reputation. |

### Nice-to-Have (P1)
- Explanations ("recommended because X surfaced it early and 40 independent listeners agreed").
- Scene/sub-community spaces once the beachhead is proven.
- Artist-side dashboard: where discovery signal came from (value flowing back to artists).
- Export to Spotify/Bandcamp playlists.
- Graceful "graduation" of artists who outgrow the ceiling (celebrate, then retire from surfaces).

### Future / Gated (P2) — explicit sign-off required
- **Any monetization.** Must not touch ranking (Principle 1). Candidates: listener subscription,
  direct curator support. **Paid placement is permanently rejected, not deferred.**
- Multi-genre expansion (only after one scene works).
- Native mobile apps.
- Collaborative filtering as a *supplementary* signal once data volume justifies it — requires
  a re-run of the popularity-bias evaluation before shipping.

## Success Metrics
- **Primary — algorithmic:** long-tail share of recommendations and catalog coverage. If these
  don't beat a Spotify-radio baseline, the product has no reason to exist.
- **Primary — human:** serendipity rate (recommendations that were unexpected *and* saved/valued).
- **Curator health:** trust-score distribution (a healthy graph is not winner-take-all).
- **Artist outcome:** measurable listener lift for surfaced artists — the artist-side promise.
- **Anti-gaming:** detected manipulation attempts and time-to-detection.
- **Explicitly NOT tracked as success:** DAU, session length, time-on-app.

## Open Questions
- **[algorithm]** What is the eligibility threshold, and what metadata source sets it reliably?
- **[algorithm]** Cold-start for *curators* — how does a new curator earn initial trust without
  a track record, without opening a gaming vector?
- **[algorithm]** How long is the validation window for "early correct discovery"? Too short
  rewards hype-chasing; too long makes reputation unresponsive.
- **[product]** Which single scene is the beachhead? (Highest-leverage decision in this doc.)
- **[legal]** Embed/link approach per platform ToS; what can be played in place, and where.
- **[sustainability]** Musicboard's decline is a warning — what is the minimum viable operating
  cost, and what revenue model satisfies Principle 1?
- **[data]** Catalog source — Bandcamp/SoundCloud APIs, artist submission, or hybrid?

## Tech Stack
- **Frontend:** React + TypeScript (Vite). Web-first (curation is a lean-in, desktop-friendly act).
- **Backend:** Python + FastAPI — the ML pipeline lives here; ecosystem fit for audio/embeddings.
- **Database:** PostgreSQL for entities; a vector store/index for audio embeddings.
- **Audio embeddings:** pretrained lightweight auto-tagging model at ingest; batch/queue-based.
- **Recommendation service:** staged pipeline (retrieval → gate → rank → re-rank), each stage
  independently unit-tested — this is the product, so it gets the strongest test coverage.
- **Testing:** mandatory tests for the eligibility gate, the trust graph (incl. gaming
  scenarios), the de-bias/diversity re-rank, and the metrics computations.

## How Claude Code Should Proceed (do in order; STOP after step 2)
1. **Write the governance docs first.** `CLAUDE.md`, `docs/ALGORITHM.md`, `docs/ANTI_GAMING.md`,
   `docs/METRICS.md`.
2. **Scaffold the structure** with config and typed empty stubs. No model weights downloaded,
   no real catalog ingest. Show the tree and **STOP for human review.**
3. **After approval**, implement P0 metrics-first (see build order in `CLAUDE.md`).
4. **Never build** paid placement, gamified reputation, engagement-optimized ranking, or
   multi-genre expansion without explicit human go-ahead.
