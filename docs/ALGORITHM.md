# ALGORITHM.md — Crate recommendation engine

This is the product. Everything else is a surface on top of it. Read `CLAUDE.md` first — the
principles there constrain every choice below.

## The objective function

Crate optimizes **serendipitous discovery of long-tail music that the listener will actually
value**, subject to a hard constraint on catalog eligibility.

It does **not** optimize session length, DAU, or engagement. Those are not proxies we accept.

Ranking, conceptually, balances three multiplicative terms and then re-ranks for diversity:

```
score(track | listener) = affinity(track, listener)
                        × trust_weight(surfacing_curator, listener)
                        × obscurity_bonus(track)
# then: diversity re-rank over the top-K candidate list
```

The pipeline is **staged**, and each stage is independently testable:

```
  ┌─────────────┐   ┌──────────────┐   ┌──────────────────┐   ┌──────────────────────┐
  │ A-1         │   │ A-2          │   │ A-3 / A-4        │   │ A-5                  │
  │ Content     │──▶│ Eligibility  │──▶│ affinity × trust │──▶│ de-bias +            │
  │ retrieval   │   │ HARD GATE    │   │ ranking          │   │ diversity re-rank    │
  └─────────────┘   └──────────────┘   └──────────────────┘   └──────────────────────┘
   backend/            backend/           backend/                backend/
   embeddings/         eligibility/       ranking/                debias/
   ingest/                                trust/
```

Metrics (A-7) observe the output of every stage. Anti-gaming (A-6) is woven through A-3/A-4.

---

## A-1 — Content-first retrieval (solves cold start)

**Problem it solves:** Collaborative filtering cannot recommend an artist with no interaction
history. That is exactly the artist Crate exists to surface. So retrieval must not depend on
plays, saves, or any interaction signal.

**Approach:** every track is embedded **from its audio** at ingest, using a pretrained
auto-tagging model. A track with **zero plays is recommendable on day one** because its
position in embedding space is defined entirely by how it sounds.

- Start with a **lightweight** auto-tagging embedding (e.g. a MusiCNN-style model). Research
  shows lightweight auto-tagging embeddings have outperformed much heavier architectures in
  content-based and hybrid recommenders — strong results without huge compute.
- Do **not** reach for heavyweight architectures without measured justification (a metrics
  delta on the A-7 harness).
- Retrieval = approximate nearest-neighbour over the audio-embedding vector index, seeded by
  the listener's taste vector and/or the tracks their matched curators surfaced.

**Module:** `backend/app/embeddings/` (model wrapper + vector index), fed by
`backend/app/ingest/`.

**Interface contract (stub level):**
- `embed(audio) -> vector[float]` — deterministic given model weights.
- `index.query(vector, k) -> [track_id, ...]` — returns candidates regardless of play count.

---

## A-2 — Eligibility ceiling (the r/listentothis rule, in code)

**This is the single clearest statement of what Crate is for.** r/listentothis enforces a
follower ceiling by hand at 18M-member scale; Crate enforces it in code.

- Artists above a **configurable popularity threshold** (monthly listeners / follower count
  from public metadata) are **ineligible for recommendation surfaces**.
- This is a **hard gate that runs before ranking** — not a soft penalty a high affinity score
  can outweigh. An ineligible artist is *removed from the candidate set*, full stop.
- **Principle 2 (`CLAUDE.md`): the eligibility ceiling is sacred.** No revenue, engagement, or
  affinity consideration overrides it.

**Module:** `backend/app/eligibility/`.

**Interface contract (stub level):**
- `is_eligible(artist, config) -> bool` — pure function of public popularity metadata + config.
- `filter_eligible(candidates, config) -> candidates` — applied before ranking; unit-tested to
  guarantee no ineligible artist ever passes through.

**Open questions (see PRD):** the threshold value; the metadata source that sets it reliably;
whether artists "graduate out" gracefully (P1) rather than vanishing.

---

## A-3 — Curator trust graph (the moat)

**No competitor has this.** Reputation is earned by **early correct discovery**, not by
popularity or volume.

**The mechanism:** a curator's trust score rises when an artist they surfaced *while that artist
was still obscure* is subsequently validated by **independent** listeners/curators — people who
did **not** encounter the artist through that curator. It is deliberately prediction-market-like:
it rewards being **early and right**.

Why it is the right primitive:
- It is the direct fix for Reddit's "inconsistent quality" weakness — signal quality becomes
  **measurable** rather than vibes-based.
- It is **structurally hard to game**: inflation requires manufacturing genuinely *independent*
  downstream validation, not just votes or alt accounts (see A-6 and `ANTI_GAMING.md`).
- It is what Reddit karma **cannot** do — karma rewards a post's popularity, not the accuracy
  of a taste.

**Trust weights ranking:** a high-trust curator's pick propagates further. This is the
`trust_weight` term in the objective function.

**Independence is load-bearing.** Validation from a listener who arrived at the artist *via the
same curator* counts for little or nothing. Without the independence check, trust collapses into
popularity-of-post — the very thing we reject.

**Module:** `backend/app/trust/` (unit-tested, including gaming scenarios).

**Interface contract (stub level):**
- `record_surfacing(curator, artist, at_time, artist_popularity_at_time)` — captures "was this
  early?"
- `record_validation(artist, validator, arrival_path)` — captures whether the validator is
  independent of the surfacing curator.
- `trust_score(curator) -> float` — a function of early-correct, independently-validated
  discoveries. **Never** a function of post count, follower count, or raw vote totals.

**Open questions (see PRD):** curator cold-start (earning initial trust without a track record
and without a gaming vector); the length of the validation window (too short rewards
hype-chasing; too long makes reputation unresponsive).

---

## A-4 — Taste-neighbour matching (not item-similarity)

Match listeners to **curators** whose taste vectors align — *not* "people who liked X also liked
Y" (that is classic CF and needs interaction data we do not have for the long tail).

- A listener's taste vector is derived from what they value; a curator's from what they surface
  and successfully predict.
- Matching listeners to *humans* (curators) keeps humans in the loop, which is the product's
  whole premise, and works with far less data than item-item CF.

**Module:** `backend/app/ranking/` (uses trust from `trust/` and taste vectors from
`embeddings/`).

---

## A-5 — Explicit popularity de-biasing & diversity re-rank

**This module exists because of the trap below. It must be its own module with its own tests.**

- A **separate, testable post-processing stage** applies **inverse-popularity weighting** and a
  **diversity re-rank** over the candidate list produced by A-3/A-4.
- Inverse-popularity weighting pushes attention toward the long tail on purpose.
- Diversity re-rank prevents a single artist/sound/scene from monopolising a list (feeds the
  intra-list diversity metric in A-7).

**Module:** `backend/app/debias/` (unit-tested).

### ⚠️ THE INHERITED POPULARITY BIAS TRAP (never forget this)

> Going content-based does **not** de-bias anything by itself.

Cold-start recommenders can **inherit popularity bias and suffer it *more* severely** than CF
systems. The mechanism: with no interaction data, the system infers popularity from *content
features* and **over-predicts cold items that merely resemble popular warm ones**. A track that
"sounds like" a hit gets boosted for that resemblance alone.

Consequences that must be treated as law:
1. De-biasing is an **explicit, separate stage** — never assumed as a side effect of A-1.
2. `backend/app/debias/` has **its own tests** that assert the output distribution is less
   popularity-concentrated than the input (measured via the A-7 Gini / long-tail metrics).
3. A regression that quietly removes or weakens de-biasing is a **build-breaking bug**
   (Principle 4), even if accuracy looks fine — accuracy is not the objective function.

---

## A-6 — Anti-gaming (first-class, see ANTI_GAMING.md)

Visible reputation invites manipulation: sybils, vote brigades, artist self-promotion rings.
Required from MVP and **each rule has a test case**:

- **Independence checks** in trust propagation — validation from listeners who arrived via the
  same curator counts for little or nothing.
- **Rate limits** on curation and validation actions.
- **Sybil / duplicate detection.**
- **Artist self-promotion disclosure.**

**Module:** `backend/app/antigaming/`. Full threat model and test cases in `docs/ANTI_GAMING.md`.

---

## A-7 — Evaluation: beyond-accuracy metrics, published openly

Tracked and reported from day one, **alongside** (not instead of) accuracy. Formal definitions
in `docs/METRICS.md`.

| Metric | Why it exists |
|---|---|
| **Catalog coverage** | % of catalog ever recommended — the honesty metric |
| **Long-tail share** | Direct measure of the objective function |
| **Gini of exposure** | Concentration of attention across artists |
| **Novelty** | How unknown recommended items are to the user |
| **Serendipity** | Unexpected *and* valued — the actual product goal |
| **Intra-list diversity (ILD)** | Anti-monoculture within a single list |

**Module:** `backend/app/metrics/`. Surfaced publicly via `frontend/src/transparency/`.

**Strategic note:** Crate can publish these numbers; incumbents structurally cannot publish
their long-tail coverage without embarrassment. **Radical transparency about the algorithm's
distribution is a marketing weapon disguised as an evaluation framework.** Ship a public
"algorithm report."

---

## Explicitly rejected algorithmic choices

- **Pure collaborative filtering as the primary signal** — cannot serve cold-start artists; it
  is the incumbents' game. (CF as a *supplementary* signal is a gated P2 requiring a re-run of
  the popularity-bias evaluation before shipping.)
- **Engagement-optimized ranking** — reintroduces the exact bias Crate exists to fight.
- **Gamified reputation** (XP, streaks, leaderboards) — see Unknown Band. Corrupts the trust
  signal by rewarding volume over accuracy, and repels the taste-driven audience.

## Honesty about noise

Research on less-mainstream recommendation finds that recommending less mainstream tracks comes
at the price of **noisier recommendations**. This is a measured tradeoff, not a bug. The curator
trust layer (A-3) exists specifically to pay down this noise cost. The product says so plainly
(Principle 7) rather than overpromising.
