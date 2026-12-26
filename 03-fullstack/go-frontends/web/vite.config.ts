import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

// `npx vite` in development proxies /api to the Go server on 8080, which serves dist/ itself once built.
export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    proxy: { "/api": "http://localhost:8080" },
  },
});
