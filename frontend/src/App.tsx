// App shell (scaffold). Wires the feature areas together. Routing is intentionally
// omitted until surfaces are implemented — this only proves the tree compiles.

import { Discover } from "./discover/Discover";
import { Curate } from "./curate/Curate";
import { CuratorProfile } from "./curators/CuratorProfile";
import { AlgorithmReport } from "./transparency/AlgorithmReport";

export function App() {
  return (
    <main>
      <header>
        <strong>Crate</strong> — music that hasn't broken yet
      </header>
      <Discover />
      <Curate />
      <CuratorProfile />
      <AlgorithmReport />
    </main>
  );
}
