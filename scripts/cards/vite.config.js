// Builds the three cards that use the real UI code. Run by ../make_cards.py, which copies this folder to a temporary one.
import tailwindcss from "@tailwindcss/vite";
import react from "@vitejs/plugin-react";
import { defineConfig } from "vite";

const P = process.env.PROJECTS;
export default defineConfig({
  base: "./",
  publicDir: `${P}/gsongfetch/web/public`, // its fonts
  plugins: [react(), tailwindcss()],
  resolve: {
    alias: { "@gs": `${P}/gsongfetch/web/src`, "@wasel": `${P}/wasel/web`, "@crawlviz": `${P}/crawlviz/crawler-ui/src`,
      "lucide-react": `${P}/wasel/web/node_modules/lucide-react` },
    dedupe: ["react", "react-dom"],
  },
  build: { rolldownOptions: { input: ["crawlviz.html", "wasel.html", "gsongfetch.html"] } },
});
