# METRICS.md — Beyond-accuracy metric definitions & public report format

These metrics are **shipped, not hidden** (Principle 4). They are computed by
`backend/app/metrics/`, surfaced publicly by `frontend/src/transparency/`, and a regression in
coverage or long-tail share is treated as a **bug**, not a tuning nuisance.

**Why these and not accuracy alone:** accuracy measures whether we predicted what the listener
already liked. Crate's objective function is *serendipitous discovery of long-tail music the
listener will value*. Accuracy is reported **alongside** these, never instead of them. If a
change improves accuracy while degrading long-tail share or coverage, that is a regression
against the objective function.

Notation used below:
- `C` = the full catalog of eligible tracks/artists.
- `R_u` = the ordered recommendation list shown to user `u`.
- `R` = the union of all recommendations over the evaluation window.
- `pop(i)` = a public popularity measure for item/artist `i` (e.g. monthly listeners).
- `p(i)` = exposure share of item `i` = (times `i` recommended) / (total recommendations).

---

## 1. Catalog coverage — *the honesty metric*

**Definition:** fraction of the catalog that has *ever* been recommended in the window.

```
coverage = | { i ∈ C : i appears in R } | / | C |
```

- Range `[0, 1]`; higher is better.
- This is the number incumbents structurally cannot publish without embarrassment.
- **Regression = bug.** A drop in coverage means the catalog is narrowing.

## 2. Long-tail share of recommendations — *direct measure of the objective*

**Definition:** the share of recommendations that fall in the long tail of the popularity
distribution. Partition `C` into head vs. long-tail by a popularity cutoff (config; conceptually
the bottom (1 − short-head) of cumulative popularity mass).

```
long_tail_share = ( # recommendations of long-tail items ) / ( total recommendations )
```

- Range `[0, 1]`; higher is better for Crate's objective.
- This is the single most direct measurement of whether the product is doing its job.
- **Regression = bug.**

## 3. Gini coefficient of exposure — *concentration of attention*

**Definition:** Gini coefficient over the exposure distribution `{ p(i) }` across items/artists.

```
Gini = ( Σ_i Σ_j | x_i − x_j | ) / ( 2 n² · mean(x) )      where x_i = exposure count of item i
```

- Range `[0, 1]`. **0** = perfectly equal exposure, **1** = one item takes everything.
- **Lower is better** here — we want attention spread across artists, not winner-take-all.
- Complements coverage: coverage asks "did we ever show it?"; Gini asks "how evenly?".

## 4. Novelty — *how unknown the recommendations are to the user*

**Definition:** average self-information (surprisal) of recommended items w.r.t. global
popularity — items the user is unlikely to already know score higher.

```
novelty(R_u) = ( 1 / |R_u| ) · Σ_{i ∈ R_u}  −log₂( pop_prob(i) )
```

where `pop_prob(i)` is `i`'s probability of being known/consumed globally.

- Higher = more novel. Reported per-user and averaged.

## 5. Serendipity — *unexpected AND valued (the actual product goal)*

**Definition:** the share of recommendations that are both **unexpected** (not what a trivial
popularity/known-taste baseline would surface) **and** **valued** (saved / positively acted on
by the user). Serendipity without value is just noise; value without unexpectedness is just
accuracy — we require both.

```
serendipity(R_u) = ( 1 / |R_u| ) · Σ_{i ∈ R_u}  unexpected(i, u) · valued(i, u)
```

- `unexpected(i, u) ∈ {0,1}` (or `[0,1]`): item is not surfaced by the baseline for `u`.
- `valued(i, u) ∈ {0,1}`: user saved / positively signalled the item.
- This is the **primary human success metric** (PRD). It is the honest counterpart to novelty:
  novelty can be gamed by recommending random obscurities; serendipity cannot, because it also
  requires the listener to value the pick.

## 6. Intra-list diversity (ILD) — *anti-monoculture within one list*

**Definition:** average pairwise dissimilarity among items in a single recommendation list,
using the audio-embedding distance from A-1.

```
ILD(R_u) = ( 2 / ( |R_u|·(|R_u|−1) ) ) · Σ_{i<j ∈ R_u}  dist(embed_i, embed_j)
```

- Higher = a more varied list. Feeds the diversity re-rank goal in A-5.

---

## Accuracy (reported alongside, never instead)

Standard top-N accuracy (precision@k / recall@k / NDCG) is computed and shown **next to** the
metrics above so the noise tradeoff (Principle 7) is visible and honest. A model that wins on
accuracy but loses on long-tail share has not improved the product.

## Anti-gaming metrics

From the PRD success metrics and `ANTI_GAMING.md`:
- **Detected manipulation attempts** (count, by threat type T-1..T-7).
- **Time-to-detection** (latency from attack onset to flag).

---

## The public "algorithm report"

`frontend/src/transparency/` renders a public report from `backend/app/metrics/`. Minimum
contents:

1. **Distribution honesty:** coverage, long-tail share, Gini — with the current values and a
   trend line over time.
2. **Discovery quality:** novelty, serendipity, ILD.
3. **The baseline comparison:** the same metrics for a Spotify-radio-style popularity baseline,
   so "we beat popularity bias" is a *shown number*, not a slogan (PRD Success Metrics).
4. **The honest caveat:** the noise tradeoff, stated in plain language (Principle 7).

Suggested machine-readable shape (stable contract for the report endpoint):

```jsonc
{
  "window": { "from": "ISO-8601", "to": "ISO-8601" },
  "coverage": 0.0,
  "long_tail_share": 0.0,
  "gini_exposure": 0.0,
  "novelty": 0.0,
  "serendipity": 0.0,
  "intra_list_diversity": 0.0,
  "accuracy": { "precision_at_k": 0.0, "ndcg_at_k": 0.0 },
  "baseline": { "long_tail_share": 0.0, "coverage": 0.0, "gini_exposure": 0.0 },
  "anti_gaming": { "detected_attempts": 0, "median_time_to_detection_s": 0 }
}
```

## Testing policy

Metric computations are **unit-tested** against hand-checked fixtures (Principle 4 / PRD Testing).
Each metric has:
- a correctness test on a tiny fixed dataset with a known answer, and
- a monotonicity/direction test (e.g. concentrating exposure raises Gini; recommending the whole
  catalog raises coverage to 1).

The de-bias module (`backend/app/debias/`) is tested to assert its **output** distribution scores
better on Gini / long-tail share than its **input** — this is the executable defence against the
inherited-popularity-bias trap described in `ALGORITHM.md`.
