# Crate

**A discovery platform for music that hasn't broken yet.** Listeners become curators,
reputation is earned by finding artists *early and correctly*, and the recommendation
engine is explicitly built to fight the popularity bias every mainstream algorithm is
structurally stuck with.

> **Read [`CLAUDE.md`](./CLAUDE.md) first.** It holds the non-negotiable principles that
> govern every decision in this repo — chiefly: *revenue never touches ranking*, *the
> eligibility ceiling is sacred*, *reputation rewards accuracy not volume*, and *beyond-
> accuracy metrics are shipped, not hidden*.

## Status

**MVP scaffold — step 2 of the PRD build plan. Stopped for human review.**
Governance docs are written and the structure is scaffolded with typed, empty stubs.
No model weights are downloaded and there is no real catalog ingest yet. P0
implementation (metrics-first) begins only after approval.

## Documents

| Doc | What it is |
|---|---|
| [`CLAUDE.md`](./CLAUDE.md) | Principles, verbatim — the constitution of this repo |
| [`PRD.md`](./PRD.md) | Product requirements (v0.1) |
| [`docs/ALGORITHM.md`](./docs/ALGORITHM.md) | A-1..A-7 in full + the inherited-popularity-bias trap + rejected approaches |
| [`docs/ANTI_GAMING.md`](./docs/ANTI_GAMING.md) | Threat model (T-1..T-7) + test cases |
| [`docs/METRICS.md`](./docs/METRICS.md) | Formal beyond-accuracy metric definitions + public report format |

## Layout

```
CLAUDE.md, PRD.md, docs/       governance & specs
backend/   FastAPI + staged recommendation pipeline (the product)
           app/{ingest,embeddings,eligibility,trust,ranking,debias,metrics,antigaming,curation,shared}
frontend/  React + TypeScript (Vite): discover, curate, curators, player, transparency
docker-compose.yml             local dev stack (Postgres + backend + frontend)
```

The recommendation pipeline is staged and each stage is independently testable:

```
retrieval (A-1) → eligibility gate (A-2) → affinity × trust rank (A-3/A-4) → de-bias + diversity re-rank (A-5)
```

## Build order (after approval — metrics first, deliberately)

```
P0-7 metrics harness → P0-1 ingest + embeddings → P0-2 eligibility gate
→ P0-5 pipeline skeleton → P0-3 curation action → P0-4 trust graph
→ P0-8 anti-gaming → P0-9 curator profiles → P0-6 playback
```

The evaluation harness comes first because "surpasses competitors on long-tail
discovery" must be a *measured* claim, not a slogan.

## Local development (once dependencies are added)

```bash
# Backend
cd backend && pip install -e ".[dev]" && uvicorn app.main:app --reload

# Frontend
cd frontend && npm install && npm run dev

# Or the whole stack
docker compose up
```
