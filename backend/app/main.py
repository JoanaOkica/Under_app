"""Crate backend — FastAPI entrypoint (scaffold).

Routes are declared as thin, typed stubs so the surface is legible for review. The ML
pipeline lives in the staged modules (see docs/ALGORITHM.md); this file only exposes it.
"""

from __future__ import annotations

from fastapi import FastAPI

app = FastAPI(title="Crate", version="0.1.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/transparency/report")
def algorithm_report() -> dict:
    """Public algorithm report (A-7 / Principle 4). See docs/METRICS.md.

    Stubbed until the metrics harness (P0-7) is implemented — built first in P0 order.
    """
    raise NotImplementedError("P0-7: public algorithm report not yet implemented")


@app.get("/discover")
def discover(listener_id: str, k: int = 20) -> list[dict]:
    """Recommendation surface (P0-5). Ineligible artists never appear here (A-2)."""
    raise NotImplementedError("P0-5: discover endpoint not yet implemented")


@app.post("/curate")
def create_curation(curator_id: str, track_id: str, rationale: str) -> dict:
    """Curation action (P0-3). Rationale is required — not a like button."""
    raise NotImplementedError("P0-3: curate endpoint not yet implemented")
