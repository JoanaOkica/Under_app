// Player — embed-based playback (P0-6).
// Music is playable IN PLACE via embeds/links. Crate hosts nothing and licenses
// nothing (Non-Goal 1). This fixes Reddit's second named weakness (no streaming).
// Stub component — embed wiring lands with P0-6.

export function Player({ embedUrl }: { embedUrl?: string }) {
  if (!embedUrl) return <p>No embed available. (scaffold)</p>;
  return (
    <div aria-label="Player">
      {/* Embeds are rendered per source platform ToS (see PRD Open Questions: legal). */}
      <p>Embed: {embedUrl} (scaffold)</p>
    </div>
  );
}
