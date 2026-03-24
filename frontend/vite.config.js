import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

export default defineConfig({
  plugins: [react()],
  build: {
    outDir: "dist",
  },
  server: {
    // Proxy API calls to Flask during `npm run dev`
    proxy: {
      "/api": "http://localhost:8080",
    },
  },
});
