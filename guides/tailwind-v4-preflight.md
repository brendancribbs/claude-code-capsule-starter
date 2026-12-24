# Three Tailwind v4 checks before your agent edits anything

1. **Using PostCSS?** Replace the old `tailwindcss` plugin with `@tailwindcss/postcss`.
2. **Using the old CSS entry directives?** Replace `@tailwind base`, `@tailwind components`, and `@tailwind utilities` with `@import "tailwindcss";`.
3. **Still using a JavaScript config?** Tailwind v4 won’t pick it up automatically. Load it explicitly with `@config` or migrate your theme to CSS.

Ask your agent:

> Check these three things in my repo. Cite the file and line for each finding. Don’t edit anything yet.

See the [official Tailwind upgrade guide](https://tailwindcss.com/docs/upgrade-guide). Try the [free Context Capsules starter ZIP](https://capsules.nolandsoftwarellc.com/v1/capsules/top-25-ai-coding-hallucinations-2026/sample), or get the [15-check Tailwind pack (included with All Access, $5/month or $49/year)](https://capsules.nolandsoftwarellc.com/capsules/tailwindcss-v3-to-v4-migration-traps?utm_source=github&utm_medium=guide&utm_campaign=tailwind-first-sale).
