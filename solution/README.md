# Solution — Finished Claude Code Build

This folder is the **completed reference build** produced by running the Claude Code
track of the course end-to-end (prompts `docs/prompt-claude/01..13.md`). The repo root
stays at the intentional starting point; this is where the course ends up.

It is self-contained and runs on its own:

```bash
cd solution
npm install
npm run dev      # http://localhost:5173
npm run build    # vue-tsc --noEmit && vite build
npm run tokens   # regenerate tokens from tokens.figma.json
```

## What's here

- `tokens.figma.json` + `scripts/build-tokens.mjs` — the **single source of truth** for
  tokens, exported from the Figma variables via the MCP plugin API. `npm run tokens`
  generates `src/styles/tokens.generated.css` and `src/design-system/tokens.generated.ts`
  (do not edit those). See course prompt `14-token-automation.md`.
- `src/design-system/tokens.ts` + `src/styles/main.css` — consume the generated tokens;
  `tokens.ts` adds the code-only `font` / `shadow` (calm, restrained palette).
- `src/components/` — Button, Card, StatusBanner, Input, Modal, ChoiceCard, generated from
  the Figma Components page and mapped per `docs/figma-mapping.md`.
- `src/pages/` + `src/router.ts` — Calculator → Loan Purpose → Loan Review flow (vue-router).
- `src/state/loanStore.ts` — shared loan state across the flow.
- `CLAUDE.md` — the operating manual the agent followed.
- `docs/figma-mapping.md` — the Soft Code Connect contract + full token reference table.

## Highlights

- **Alive Button** — true superellipse corners via CSS `corner-shape: superellipse()`
  (Xiaomi "Alive"), with an organic shape morph on hover/press, a subtle gradient + sheen,
  neutral elevation, and `prefers-reduced-motion` support. Public API unchanged
  (`variant`, `size`, `disabled`, `loading`).
- **Restrained palette** — deep low-chroma brand teal `#0F6E66`; muted info/success/warning;
  `danger` kept vivid as the one loud signal.

## Figma source

https://www.figma.com/design/GDhvUGEFa6kIuPrsMqp3io — Foundations (variables + text styles),
Components (6 component sets), Screens (Loan Purpose, Loan Review).
