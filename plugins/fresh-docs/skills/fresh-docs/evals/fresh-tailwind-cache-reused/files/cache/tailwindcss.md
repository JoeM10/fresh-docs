---
topic: Tailwind CSS (Vite)
version: "v4.1"
fetched: 2026-11-15
sources:
  - https://tailwindcss.com/docs/installation/using-vite
---

## Key facts
- Install: `npm install tailwindcss @tailwindcss/vite`
- vite.config.ts: `import tailwindcss from '@tailwindcss/vite'` and add `tailwindcss()` to `plugins`.
- In the main CSS file: `@import "tailwindcss";`
- No tailwind.config.js or PostCSS config needed by default.

## Changed since older versions
- v4 dropped `npx tailwindcss init` and the `@tailwind base/components/utilities` directives.
