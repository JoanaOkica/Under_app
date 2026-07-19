# ANTI_GAMING.md — Threat model & test cases

Visible reputation invites manipulation. On Crate the reputation signal *is* the product (A-3),
so anti-gaming is a **build requirement, tested like any other feature** (Principle 5). This
document is the threat model and the test-case catalogue that `backend/app/antigaming/` and
`backend/app/trust/` must satisfy.

**Rule of this repo: every anti-gaming rule below has at least one automated test. No trust or
ranking code merges without the corresponding gaming-scenario test.**

---

## What an attacker wants

Trust rises from **early + correct + independently-validated** discovery. To inflate trust
illegitimately, an attacker must manufacture the *appearance* of one of those three properties
without the substance:

1. Fake **earliness** — claim a discovery predates the crowd when it didn't.
2. Fake **correctness** — make a bad pick look validated.
3. Fake **independence** — make validation from colluding/controlled accounts look independent.

The design goal (A-3) is that inflating trust requires manufacturing genuinely **independent
downstream validation** — which is expensive and detectable — rather than just casting votes.
Every threat below is a way of attacking one of those three properties.

---

## Threat catalogue

### T-1 — Sybil accounts (fake independent validators)
**Attack:** one actor controls many accounts; uses them to "independently" validate their own
curator's picks.
**Why it targets us:** trust depends on *independent* validation; sybils fake independence.
**Defences:**
- Sybil/duplicate detection (device/network/behavioural fingerprints, registration clustering).
- Independence check treats accounts sharing an origin cluster as **not** independent.
- Rate limits blunt the throughput of any one cluster.
**Tests:**
- `test_sybil_cluster_validation_discounted` — N accounts in one cluster validating a pick
  produce ~the trust of a single independent validation, not N×.
- `test_duplicate_account_detected` — near-duplicate registrations are flagged.

### T-2 — Vote / validation brigading
**Attack:** a coordinated group (Discord, group chat) all "validate" a curator's pick on cue.
**Why it targets us:** raw validation counts would reward the mob.
**Defences:**
- Independence check: validators who **arrived at the artist via the same curator/link** count
  for little or nothing (this is the core A-3 mechanism).
- Burst detection: a spike of validations from a correlated referral path is discounted.
- Rate limits per account and per artist-per-window.
**Tests:**
- `test_same_referral_path_validation_discounted` — validations whose `arrival_path` traces to
  the surfacing curator do not raise trust.
- `test_validation_burst_flagged` — correlated-time, correlated-source bursts are down-weighted.

### T-3 — Artist self-promotion rings
**Attack:** an artist (or their circle) curates their own work, or a ring of artists cross-curates
each other, to farm trust and exposure.
**Why it targets us:** Principle 6 says artists are stakeholders, not advertisers — self-promo
must be disclosed, not laundered through the trust graph.
**Defences:**
- **Self-promotion disclosure**: a curator surfacing their own artist identity must be flagged;
  self-surfacing does not accrue trust the same way independent discovery does.
- Ring detection: reciprocal / cyclic curation patterns among a small closed group are
  down-weighted.
- Independence check again: cross-ring validation is not independent.
**Tests:**
- `test_self_surfacing_disclosed_and_not_trust_bearing`.
- `test_reciprocal_curation_ring_downweighted`.

### T-4 — Hype-chasing / late-claim (faking earliness)
**Attack:** wait until an artist is clearly rising, then curate them and claim "early" credit.
**Why it targets us:** trust rewards being early; a too-generous validation window lets latecomers
claim it.
**Defences:**
- Earliness is measured against **artist popularity at time of surfacing** (recorded, immutable).
- Validation window is bounded (open question: exact length — too short rewards hype-chasing,
  too long makes reputation unresponsive).
- The eligibility ceiling (A-2) already excludes artists who have risen past the threshold.
**Tests:**
- `test_late_surfacing_earns_no_early_credit` — surfacing after popularity crosses a bar yields
  no early-discovery bonus.

### T-5 — Trust farming via volume
**Attack:** flood the system with many low-effort curations, betting a few land.
**Why it targets us:** any volume-sensitive score rewards spray-and-pray. Principle 3 forbids it.
**Defences:**
- Trust is a function of **accuracy of taste**, never of post count. Misses carry cost /
  no reward; volume alone changes nothing.
- Rate limits on curation actions.
- Required written rationale (P0-3) raises the cost per curation.
**Tests:**
- `test_volume_without_accuracy_does_not_raise_trust`.
- `test_curation_rate_limited`.

### T-6 — Collusion between curators (mutual validation)
**Attack:** two high-value curators agree to validate each other's picks.
**Defences:** independence check extends to *curator-curator* edges; repeated reciprocal
validation between the same pair is discounted over time.
**Tests:**
- `test_reciprocal_curator_validation_decays`.

### T-7 — Content-resemblance gaming (attacking A-1/A-5)
**Attack:** deliberately produce tracks engineered to *sound like* popular warm items so the
content-based retriever over-predicts them (the inherited-bias trap in `ALGORITHM.md`).
**Defences:** this is precisely why de-biasing (A-5) is a separate, tested stage. Inverse-
popularity weighting reduces the payoff of resembling a hit.
**Tests:** covered by `backend/app/debias/` tests asserting the output distribution is less
popularity-concentrated than the input (cross-referenced in `METRICS.md`).

---

## Cross-cutting defences (apply to all threats)

| Defence | Module | Principle |
|---|---|---|
| Independence checks in trust propagation | `trust/`, `antigaming/` | 3, 5 |
| Rate limits (curation & validation) | `antigaming/` | 5 |
| Sybil / duplicate detection | `antigaming/` | 5 |
| Self-promotion disclosure | `antigaming/`, `curation/` | 6 |
| Immutable "popularity-at-surfacing" record | `trust/` | 2, 3 |
| Explicit de-bias stage (resists resemblance gaming) | `debias/` | 4 |

## Testing policy

- Gaming scenarios live beside unit tests for `trust/`, `antigaming/`, and `debias/`.
- Each threat T-1..T-7 maps to at least one named test above.
- A change that weakens any of these checks must update the corresponding test *and* be called
  out in review — silent weakening is treated as a build-breaking bug (Principle 5).
- Detected manipulation attempts and **time-to-detection** are themselves a tracked success
  metric (see PRD Success Metrics and `METRICS.md`).
