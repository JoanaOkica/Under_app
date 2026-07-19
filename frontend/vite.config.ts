import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

// Web-first: curation is a lean-in, desktop-friendly act (PRD Tech Stack).
export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    proxy: {
      // Backend (FastAPI) — the ML pipeline lives there.
      "/api": { target: "http://localhost:8000", changeOrigin: true, rewrite: (p) => p.replace(/^\/api/, "") },
    },
  },
});
