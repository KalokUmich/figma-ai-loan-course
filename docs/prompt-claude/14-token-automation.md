# Prompt 14: Automate Design Tokens From Figma (Claude Code)

Advanced step. Until now `tokens.ts`, the CSS variables, and the Figma variables were
kept in sync **by hand** — three copies that drift (you feel it the first time you tweak a
brand color). This step makes the **Figma variables the single source of truth** and
generates the code tokens from them.

## Purpose (one line)

**One edit in Figma → one command → every code token follows. No more hand-syncing, no drift.**

## The flow at a glance

```
   Figma variables            tokens.figma.json          generated, never hand-edited
  (the single source)   ──►   (exported snapshot)   ──►   tokens.generated.css   ──►  app
   edit here only              via the Figma MCP           tokens.generated.ts
        ▲                                                         ▲
        └──────────────  npm run tokens regenerates  ───────────┘
```

**Three steps, three verbs: EXPORT → GENERATE → CONSUME.**

1. **Export** the Figma variables to `tokens.figma.json` (through the MCP plugin API).
2. **Generate** `tokens.generated.css` + `tokens.generated.ts` with `npm run tokens`.
3. **Consume** them: `main.css` imports the CSS, `tokens.ts` re-exports the TS.

To change anything later: edit the variable **in Figma**, re-export, `npm run tokens`. Done.

## Plan note (read first)

The two "official" automation paths are gated behind **Figma Enterprise**:

- **Variables REST API** (`GET /v1/files/:key/variables/local`) — Enterprise, Full seat only.
- **Code Connect** (custom component mappings) — Organization / Enterprise, Full/Dev seat.

On **Professional**, neither is available — but the **Figma MCP plugin API is**. So we
extract variables through the MCP (not the REST API), which works on Pro. (Code Connect
stays out of reach on Pro; the `docs/figma-mapping.md` "Soft Code Connect" doc is the
correct Pro-tier substitute.)

## The prompt

```text
Make the Figma variables the single source of truth for design tokens, and generate the
code tokens from them. We are on a Professional plan, so use the Figma MCP — not the
Enterprise-only Variables REST API.

1. Use the Figma MCP server to export every local variable to `tokens.figma.json`:
   - Load /figma-use. In a read-only use_figma script, call
     `figma.variables.getLocalVariableCollectionsAsync()` and
     `figma.variables.getLocalVariablesAsync()`.
   - For each variable, record its name, and its mode value — a hex string for COLOR,
     a number for FLOAT, or `{ "alias": "<other variable name>" }` for an alias.
   - Group by collection (Primitives, Color). Return the JSON and save it to
     `tokens.figma.json`.

2. Write `scripts/build-tokens.mjs` (Node, dependency-free) that reads `tokens.figma.json`
   and generates:
   - `src/styles/tokens.generated.css` — `:root` custom properties. Primitives get raw
     values (px for spacing/radius); semantic tokens keep the alias as
     `var(--color-...)` so the relationship survives in CSS.
   - `src/design-system/tokens.generated.ts` — typed `color` / `space` / `radius` objects
     with aliases resolved to concrete values.
   Add an npm script: `"tokens": "node scripts/build-tokens.mjs"`.

3. Consume the generated files:
   - `src/styles/main.css` starts with `@import './tokens.generated.css';` and only keeps
     code-only tokens (shadows, font family) + base styles.
   - `src/design-system/tokens.ts` re-exports the generated `color`/`space`/`radius` and
     adds the hand-authored `font` / `shadow`.

4. Run `npm run tokens` then `npm run build`. The rendered app must look identical — the
   point is the single source, not a visual change.

Rules:
- Never hand-edit the generated files (add a "GENERATED — do not edit" header).
- To change a token: edit the variable in Figma → re-export `tokens.figma.json` → `npm run tokens`.
- Keep it beginner-friendly. In production this generator is replaced by Style Dictionary
  (same idea: one token source → many platform outputs) — mention that, but the
  dependency-free script keeps the lesson transparent.
```

## What students should take away

- **Single source of truth** beats three hand-kept mirrors. The drift you felt tuning the
  palette is exactly the problem tokens automation removes.
- **Plan limits shape the workflow.** Enterprise gets REST + Code Connect; on Pro you reach
  the same outcome through the MCP plugin API + a small generator (+ Soft Code Connect).
- **Style Dictionary** is the production-grade version of `build-tokens.mjs`.
