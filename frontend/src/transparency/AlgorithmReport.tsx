// Transparency — the public algorithm report UI (A-7 / P0-7 / Principle 4).
// Renders coverage, long-tail share, Gini, novelty, serendipity, ILD, plus the
// popularity-baseline comparison and the honest noise caveat (Principle 7).
// "Radical transparency about the algorithm's distribution is a marketing weapon
// disguised as an evaluation framework." Stub — reads backend/app/metrics once P0-7 lands.

import type { AlgorithmReport as Report } from "../shared/types";

export function AlgorithmReport({ report }: { report?: Report }) {
  if (!report) return <p>Algorithm report not yet available. (scaffold)</p>;
  return (
    <section aria-label="Algorithm report">
      <h1>How Crate ranks — the numbers</h1>
      <ul>
        <li>Catalog coverage: {report.coverage}</li>
        <li>Long-tail share: {report.longTailShare}</li>
        <li>Gini of exposure: {report.giniExposure}</li>
        <li>Novelty: {report.novelty}</li>
        <li>Serendipity: {report.serendipity}</li>
        <li>Intra-list diversity: {report.intraListDiversity}</li>
      </ul>
      <p>Less mainstream means noisier — and we say so. (Principle 7)</p>
    </section>
  );
}
