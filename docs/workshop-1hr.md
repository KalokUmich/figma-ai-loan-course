# 1-Hour Workshop — Run of Show

**Figma + Claude Code: make AI faithfully reflect your design**

The thesis, repeated all hour: **Figma is the source of truth; the contract makes the AI
faithful; you verify the reflection.** One hour, nine beats, a fresh "aha" roughly every
6–8 minutes. Modes rotate so nobody zones out: **watch · do · reveal · compare · play.**

> A live hour can't hand-type all 15 prompts. **Pre-stage the repo at checkpoints** and run
> only the three high-impact prompts live (component generation, Alive Button, token recolor).
> `solution/` is the safety net — if a live step stalls, switch to it and keep the rhythm.

---

## Pre-flight (before attendees arrive)

- [ ] Get the course repo; `npm install` at root **and** in `solution/`. The repo ships
      **without** git history (root is a pristine starting point) — run `git init` yourself so
      you can tag checkpoints (next step).
- [ ] Connect Figma: `/plugin` → authenticate `plugin:figma`. Open the course Figma file.
- [ ] Open two windows side by side: **Figma** and the **browser** (`npm run dev`).
- [ ] Create the checkpoint tags so any beat can start clean (see "Checkpoints").
- [ ] Decide the **live recolor** target (a fresh brand hue) for Beat 7 — or let the room vote.
- [ ] Have `solution/` built and runnable as the fallback.

---

## Rhythm map

| # | Time | Beat | Mode | The fresh moment |
|---|------|------|------|------------------|
| 1 | 0:00–0:04 | The problem | watch | A provocative "before" |
| 2 | 0:04–0:10 | Foundations = source of truth | reveal + **do** | The documented design system — *they open it themselves* |
| 3 | 0:10–0:18 | First component + the contract | **do** | AI emits *your* component, not raw HTML |
| 4 | 0:18–0:25 | Refactor the calculator | compare | Same product, now governed |
| 5 | 0:25–0:34 | Alive Button | **reveal + play** | The superellipse + hover/press morph |
| 6 | 0:34–0:41 | Fidelity check | compare | Code screenshot vs Figma, side by side |
| 7 | 0:41–0:50 | One source of truth | **play** | Change one variable → whole app recolors |
| 8 | 0:50–0:56 | The screen flow | **play** | They navigate the finished flow themselves |
| 9 | 0:56–1:00 | Workflow engineering | watch | Plan reality + the takeaway |

Two interactive peaks (Beat 5 and Beat 7) are deliberately spaced so energy rises twice — and
the tempo **varies** (7–9 min beats, peaks running longer than the connectors that flank them)
so the rhythm breathes instead of marching. A first hands-on touch lands at Beat 2 (~0:05), and
the post-peak tail becomes hands-on too (Beat 8), so the room never sits passive for long.

---

## The beats

### Beat 1 · 0:00–0:04 — The problem  *(watch)*
- **Show:** the starting calculator — working, but every button/card/status is hand-styled.
- **Say:** "Ask any AI to 'build the button' five times and you get five buttons. Today we
  remove the guessing: Figma becomes the one source, and we make the AI faithful to it."
- **Fresh:** a slightly painful before-state. Promise the after.

### Beat 2 · 0:04–0:10 — Foundations = source of truth  *(reveal + micro-do)*
- **Show:** the Figma **Foundations** page — colour swatches, the Inter type ramp, spacing
  & radius specimens, all driven by **variables** (semantic aliases primitives).
- **Do (attendees, ~1 min):** everyone opens the shared Figma file and lands on **Foundations**
  themselves — click a swatch, see it's a *variable* (semantic → primitive), not a raw hex.
  First hands-on touch at ~0:05, so the room is active before the first prompt.
- **Say:** "Tokens live here, once. Code will mirror this, not redefine it."
- **Fresh:** a real, documented design system (not an empty file) — *and you're already in it*.

### Beat 3 · 0:10–0:18 — First component + the contract  *(do — hands-on)*
- **Show:** the `Button` component set in Figma; then `CLAUDE.md` + `docs/figma-mapping.md`
  — the **"Soft Code Connect"** contract.
- **Do (attendees):** run prompt **07** (generate Vue components from Figma).
- **Aha:** the generated page uses `<Button variant="primary">`, **not** raw `<button>` —
  because the contract told the AI which component to use. *This is "faithful," made literal.*
- _Backing: `docs/prompt-claude/05`, `07`._

### Beat 4 · 0:18–0:25 — Refactor the calculator  *(compare)*
- **Do/Show:** run prompt **09** (or reveal the checkpoint): the calculator is rebuilt from
  mapped components; `npm run build` passes.
- **Compare:** before (raw page CSS) vs after (Button / Card / StatusBanner). Zero raw buttons.
- **Say:** "Same product, suddenly governable and reviewable."
- _Backing: `docs/prompt-claude/09`, `10`._

### Beat 5 · 0:25–0:34 — Alive Button  *(reveal + play)* ★ peak
- **Reveal:** the superellipse. Show the 3-button comparison — *same border-radius, only
  `corner-shape` differs* — so the room sees why a rounded rectangle ≠ Xiaomi's "Alive."
- **Do/Show:** run prompt **11**; the Button gains `corner-shape: superellipse()`, gradient,
  sheen, and a shape that **morphs on hover/press**.
- **Play:** everyone hovers and presses the primary button. Feel the lift and squish.
- **Aha:** a genuinely different, *alive* surface — the visual highlight of the hour.
- _Backing: `docs/prompt-claude/11`; `docs/alive-button-preview.html`._

### Beat 6 · 0:34–0:41 — Fidelity check  *(compare — a quick valley breath)*
- **Do:** render the running page, take a screenshot, and place it **next to the Figma
  screen** (`get_screenshot`). Ask: "Did the code faithfully reflect the design?"
- **Say:** "This is the loop that matters: design → code → *verify the reflection*. AI
  generates; you check fidelity, just like a build check."
- **Fresh:** the audit mode — the thesis made concrete and reviewable.
- _Backing: `docs/prompt-claude/15` (verify design→code fidelity)._

### Beat 7 · 0:41–0:50 — One source of truth  *(play)* ★ peak
- **Play:** with the room, pick a new brand colour. Change the **one** `color/teal/600`
  variable in Figma → re-export → `npm run tokens`.
- **Reveal:** the *entire app* recolours — button, eyebrow, sliders, selected cards — from a
  single edit. No find-and-replace.
- **Aha:** single source of truth, zero drift. The most "wow, that's the point" moment.
- _Backing: `docs/prompt-claude/14` (token automation)._

### Beat 8 · 0:50–0:56 — The screen flow  *(play — victory lap)*
- **Show (30s):** Loan Purpose & Loan Review were built **Figma-first** from component instances.
- **Do (attendees):** everyone drives the finished app themselves — navigate
  Calculator → Loan Purpose → Loan Review, pick a purpose, watch the recoloured Alive Button
  and ChoiceCards carry through every screen. *A hands-on lap, not a passive demo — energy stays
  up right through the close.*
- **Say:** "Same contract loop, repeated — and it scales to whole screens, not just buttons.
  Everything you just touched traces back to one Figma source."
- _Backing: `docs/prompt-claude/12`, `13`._

### Beat 9 · 0:56–1:00 — Workflow engineering  *(watch + Q&A)*
- **Say:** plan reality — Code Connect & the Variables API are Enterprise; on **Pro** we got
  the same outcome with **Soft Code Connect + the Figma MCP**. The method survives the budget.
- **Close:** "From prompt engineering to **workflow engineering** — the contract is the
  product; the prompt is only how we invoke it." Open Q&A.

---

## Checkpoints (so any beat can start clean)

The repo ships **without** git history so the root stays a pristine starting point. Initialize
git yourself, then commit + tag a restore point as you advance through the prompts — so any beat
can start from a clean, known state and a stalled live prompt never makes the room watch a spinner.

```bash
git init && git add -A && git commit -m "00-start" && git tag 00-start
```

Run the prompts in build order; at each stop, commit + tag (`git add -A && git commit -m "<tag>" && git tag <tag>`):

| Tag | After prompt(s) | Repo state |
|-----|-----------------|------------|
| `00-start`       | —     | Pristine calculator — no components, no `CLAUDE.md` / mapping |
| `06-figma-ready` | 01–06 | Figma design system done; `CLAUDE.md` + `docs/figma-mapping.md` copied (code unchanged) |
| `08-components`  | 07–08 | `src/components/*` generated and checked |
| `10-refactored`  | 09–10 | Calculator rebuilt from mapped components |
| `11-alive`       | 11    | Alive superellipse Button |
| `13-screens`     | 12–13 | Loan Purpose + Loan Review screens, router flow |
| `14-tokens`      | 14    | Tokens generated from Figma (single source of truth) |

To restore mid-workshop: `git stash && git checkout <tag>`; return with `git checkout main`
(or your working branch). **`solution/` is the catch-all fallback** — the finished end state, so
if a checkpoint is missing or a step stalls, run from `solution/` and keep the cadence.

> **Beat order ≠ build order.** The repo only moves one way (01→15), but the live run demos the
> **token recolor (Beat 7) before the screens reveal (Beat 8)**. Since screens (12–13) are built
> before tokens (14), the `14-tokens` checkpoint already contains the screens — one restore to
> `14-tokens` covers both beats.

If a live prompt runs long, jump to the next checkpoint (or `solution/`) and keep the cadence —
never let the room watch a spinner.

## Facilitator tips for keeping energy up

- **Timebox hard.** When a beat's clock runs out, move on; depth lives in the repo.
- **Two peaks, by design.** Protect Beat 5 (Alive) and Beat 7 (recolor) — they carry the room.
- **Narrate the thesis every beat** ("source of truth / faithful / verify") so it sticks.
- **Make them touch it.** Beats 2, 3, 5, 7, 8 are hands-on/play — that's where attention resets.
  The opener (2) and the closer (8) are deliberately interactive so the hour never starts or ends
  on a passive stretch.
- **Vary the tempo, not just the modes.** Connectors run ~7 min, peaks ~9 — let the shorter beats
  feel brisk so the peaks feel big. Don't pad a 7-min beat to 9; the contrast is the point.
- **Have the answer ready.** `solution/` means a stalled prompt never kills momentum.

## If you only have 30 minutes

Run Beats 1, 2, 3, 5, 7, then a 60-sec Beat 8 lap, and close on 9 — the spine plus both peaks,
ending hands-on rather than on a watch beat. Skip refactor depth and the fidelity audit (mention
them, show the finished `solution/`).
