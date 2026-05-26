# Figma + Claude Code Loan Course — Slide Deck (draft)

Claude Code track of the deck. Mirrors the structure and pacing of
`figma-codex-loan-course.pptx`, rebranded to Claude Code, with two new lessons added
before the closers (token automation, plan reality). 16:9. Footer on every slide:
`Figma + Claude Code Loan Course  /  NN`. Progress motif on lesson slides:
`Start · Figma · Rules · Generate · Refactor · Evolve`.

Tags: **[CHANGED]** = adapted from the Codex deck · **[NEW]** = not in the Codex deck ·
unmarked = same as Codex.

> **Built deck = `slides/figma-claude-code-loan-course.pptx` (20 slides).** It also inserts an
> **Agenda** slide (after Overview, slide 02) and a **Fidelity Check** slide (after Loan
> Review, slide 16) that this outline summarizes at the end. Footers renumber to 01–20.

---

## Slide 01 — COURSE OVERVIEW  [CHANGED]
**Figma + Claude Code: from messy UI to governed product workflow**
_Final output: a Vue loan flow that Claude Code can rebuild from Figma components, mapping docs, and repo rules._
- **Starting point** — A working loan product with custom page-level UI and no component contract.
- **Bridge** — Figma components, `CLAUDE.md`, `figma-mapping.md`, and Claude Code prompts (driven through the **Figma MCP**) create the translation layer.
- **Outcome** — A component-driven flow where Figma design and Vue implementation stay aligned.

## Slide 02 — LESSON 1 · Start
**Begin with a useful but intentionally inconsistent loan calculator**
_The starting app must work well enough to be believable, but expose the cost of not having components._
- Amount range: £2,000 to £20,000
- Repayment time: 12 to 60 months
- Default interest rate: 20% APR
- Confirm reveals repayment cycle, total repayable, and interest
- Buttons, cards, and status areas are all custom page styling

## Slide 03 — STARTING POINT PROBLEM
**The UI works, but the product language is not reusable yet**
_The pain students should feel before introducing Figma, mapping docs, and components._
- **Buttons** — Each button defines its own size, radius, color, hover, and disabled behavior.
- **Cards** — Form and summary panels look related only because page CSS happens to match.
- **Status** — The APR notice is just a styled box, not a StatusBanner with semantic variants.

## Slide 04 — LESSON 2 · Figma  [CHANGED]
**Start the Figma journey with a small, teachable file structure**
_The first Figma step is a clean file with space for foundations, components, and screens — not a full design system._
- **Foundations → Components → Screens**
- Connect Figma once with `/plugin` (the Figma MCP server); load `/figma-use` and `/figma-generate-library` before writing.
- Foundations holds **design variables** (color / spacing / radius tokens), not just swatches.

## Slide 05 — BUTTON DESIGN
**Design the first component: Button**
_Students create this in Figma before the codebase has a `Button.vue`._
- `Button / Primary / Medium`
- 40px height · 16px horizontal padding · **8px radius** · Inter Medium 14 · brand teal fill · white text — _a plain rounded rectangle for now; it gets redesigned in Lesson 9._
- Variants: Primary · Secondary · Ghost · Danger
- Fills, padding, and radius are **bound to Figma variables**, not hardcoded.
- Note in Figma: _Maps to `src/components/Button.vue`. Use variant and size props instead of recreating raw buttons._

## Slide 06 — SCREEN SNAPSHOT  [CHANGED]
**Put the first calculator screenshot on Screens as the baseline**
_The before-state students will replace with component-driven screens later._
- Screens page stores the visual starting point
- Calculator still has custom page-level UI
- The screenshot helps students compare before and after
- Later, **Claude Code reads Figma component instances** instead of guessing from pixels

## Slide 07 — LESSON 3 · Rules  [CHANGED]
**Introduce the AI operating manual and the first mapping contract**
_Not just documentation — the interface protocol Claude Code executes when translating Figma into Vue._
- **Figma Button → `figma-mapping.md` → `CLAUDE.md` → `Button.vue`**
- `CLAUDE.md` is the Claude Code operating manual (the counterpart of `AGENTS.md`).
- `figma-mapping.md` is **"Soft Code Connect"** — the Pro-tier stand-in for official Code Connect (Enterprise-only; see Lesson 14).

## Slide 08 — PROMPT LIBRARY  [CHANGED]
**The course ships with prompts, not just finished answers**
_Each lesson has a visible checkpoint: Figma state, repo rules, local build, or component coverage._
- **Create** — Figma pages, Button, and component sets exist before code generation.
- **Check** — Mapping docs and Figma names agree before Claude Code edits Vue.
- **Build** — `npm run build` passes after each code-changing prompt.
- **Verify** — Raw buttons disappear; ChoiceCard keeps real radio semantics.
- Prompts live in `docs/prompt-claude/`; Claude Code tracks multi-step lessons with its task list.

## Slide 09 — LESSONS 4–8 · Generate  [CHANGED]
**Move from one component to a governed component system**
_Expand the system, then ask Claude Code to generate Vue components from Figma._
- Add Card, StatusBanner, Input, Modal, and ChoiceCard in Figma (bound to variables)
- Sync mappings into `CLAUDE.md` and `figma-mapping.md`
- Check local docs against the Figma Components page
- Generate Vue components from the Figma component designs
- Review the generated components before touching the page

## Slide 10 — LESSON 8 · Refactor  [CHANGED]
**Rewrite the calculator using the agreed component language**
_The same product becomes easier to read, govern, and extend._
- **Raw page UI → Mapped components → Build check → No raw buttons**
- Production path: `vue-router` with screens in `src/pages`.

## Slide 11 — LESSONS 9–10 · Evolve  [CHANGED]
**Make the Button feel alive, not merely correct**
_Use Kenya Hara's Xiaomi "Alive" redesign as a design-thinking reference, not a copy target._
- **Alive** — tactile, balanced, responsive, quietly dynamic.
- **Superellipse is the real signature** — CSS `corner-shape: superellipse()` makes a *true squircle* (Hara's n=3), **not** a `border-radius` arc. This is the upgrade from Lesson 5's plain rounded rectangle.
- **Button upgrade** — superellipse corners + an organic shape morph on hover/press, a subtle gradient + top sheen, neutral elevation, focus ring, loading & disabled. **Public API unchanged.**
- **Figma** — match the look with layer corner smoothing (~0.6, the iOS squircle value).
- **Palette stays calm** — deep low-chroma brand teal; muted info/success/warning; `danger` kept vivid as the one loud signal.

## Slide 12 — REFERENCE LINKS  [CHANGED]
**Useful links for the Alive / Xiaomi discussion**
- Xiaomi "Alive" logo & brand identity (Kenya Hara, n=3 superellipse)
- Marketing-Interactive / LogoNews coverage of the redesign
- **MDN: `corner-shape` & `superellipse()`** — the modern CSS that makes it real
- Frontend Masters: Understanding CSS corner-shape and the superellipse

## Slide 13 — LESSON 11 · Loan Purpose
**Add Loan Purpose through a Figma-first prompt workflow**
_Choose routing first, then use ChoiceCard for the six purpose choices and verify disabled Continue behavior._
- **Pick routing → ChoiceCard in Figma → Generate Vue page → Run build → Verify flow**

## Slide 14 — LESSON 12 · Loan Review
**Add Loan Review with the same contract-driven loop**
_A repeat that teaches debugging: missing mappings, raw markup, static Back buttons, and failed builds are the expected checks._
- **Figma frame → Component instances → Vue page → Back works → Build passes**

## Slide 15 — LESSON 13 · Tokens as a single source of truth  [NEW]
**Stop hand-syncing tokens — generate them from Figma**
_The drift you feel tuning one brand color is exactly the problem token automation removes._
- Export the Figma variables via the **Figma MCP plugin API** (`getLocalVariablesAsync`) — works on Professional.
- `tokens.figma.json` → `npm run tokens` → generated CSS variables + typed TS tokens.
- Edit a variable in Figma → regenerate → code follows. **One source, zero drift.**
- Production equivalent: **Style Dictionary** (same idea, more outputs).

## Slide 16 — PLAN REALITY · know what your Figma seat unlocks  [NEW]
**The workflow adapts to your plan — same outcome, different tools**
_Frontier capability is partly a pricing question, not only a methodology one._
- **Code Connect** (custom component mappings): Organization / Enterprise + Full/Dev seat → on **Pro**, use **Soft Code Connect** (`figma-mapping.md`).
- **Variables REST API**: Enterprise only → on **Pro**, extract variables through the **Figma MCP**.
- MCP read **and write** work on Pro with a Full/Dev seat (we built the whole design system this way).
- **Upgrade path** — Enterprise adds REST variable sync + official Code Connect; the contract and prompts carry over unchanged.

## Slide 17 — WHY THIS MATTERS  [CHANGED]
**The real win is not sync; it is an AI-executable interface protocol**
_Design, code, and AI generation become constrained, verifiable, and scalable._
- AI stops freely inventing UI and starts using the product language
- Designers hand off semantic components, not just screenshots
- Engineers review architecture, state, accessibility, and business logic
- Prompts become workflow assets (versioned in `docs/prompt-claude/`)
- Tokens have one source; the system can grow into lint rules, CI visual checks, and — on Enterprise — official Code Connect

## Slide 18 — FINAL FRAME  [CHANGED]
**From prompt engineering to workflow engineering**
_Figma expresses product intent. Vue implements behavior. The contract is the product; the prompt is only how we invoke it._
- **Design contract** — `figma-mapping.md`
- **Agent discipline** — `CLAUDE.md`
- **Source of truth** — Vue components + Figma-generated tokens
