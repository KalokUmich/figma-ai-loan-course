# Don't Let AI Freelance Your UI — Story Presentation (source)

A **story-driven** deck for presenting the Figma MCP + Claude Code workflow to colleagues
(~1 hour, **12 slides** ≈ 4–5 min each with live demo). Distinct from `claude-code-deck.md`
(the workshop-following deck, kept as a post-course self-study handout). Narrative arc:
*the problem → the rails → the loop → the payoff → the catch.*

- **Low-text & visual:** each slide is a hand-drawn **diagram** (flow / table / matrix / before-after)
  with only a short title + keyword labels on screen. The full narration lives in the **中文 speaker
  notes** — the presenter talks from the notes; the slide stays a picture.
- **Design system — Anthropic-flavoured** (tuned for information absorption):
  warm **ivory** paper `#F4F1EA`, warm near-black ink, and ONE **clay/terracotta** accent `#CC785C`
  used only on each slide's focal element (Von Restorff). **Serif** display headlines (Georgia — the
  literary, considered voice; ships with PowerPoint), clean sans labels, mono for code. A recurring
  radial **spark** motif (hero + eyebrow) and a 5-dot **progress tracker** (orientation / serial-position).
  **Flat** — no drop shadows; figure-ground via soft cards; generous whitespace; one idea per slide.
- 16:9. Footer: `Don't Let AI Freelance Your UI · <arc>`. Arc tags: `Problem · Rails · Loop · Payoff · The Catch`.
- Font note: Georgia isn't installed in this WSL box, so the LibreOffice **preview** substitutes DejaVu Serif
  (whose italic shows a stray-glyph artifact); the `.pptx` specifies Georgia and renders clean in PowerPoint.
- **Source of truth = `slides/build_story_pptx.py`** — the actual on-slide layout, shapes, labels, and
  speaker notes live there (`python3 slides/build_story_pptx.py`, needs `python-pptx`). Preview with
  `soffice --headless --convert-to pdf` then `gs -sDEVICE=png16m`. **This `.md` is the narrative outline
  only** (titles + talking points + Visual intent); when they disagree, the `.py` wins.
- Naming note: the chain credits the **Codex team's** bridge pattern (`figma-mapping.md` +
  `AGENTS.md`); the live demo uses **Claude Code**, where the agent file is `CLAUDE.md` (same role).

---

## Slide 01 — TITLE · *Problem*
**Don't Let AI Freelance Your UI**
_How Figma MCP + Claude Code put an AI coding agent on your component system's rails._

- A story about turning design → code handoff into an **executable contract**.
- One small loan app, the whole workflow, start to finish.

**Visual:** full-bleed dark-teal cover; hero motif = a Button morphing from a plain rounded rectangle into a superellipse "squircle".

**Speaker notes (中文):** 开场。今天不是介绍一个工具，而是讲一个问题。当 AI 真的会写代码之后，它最大的风险不是写不出来，而是**太能写**——到处临时造轮子。我用一个很简单的贷款项目，演示我们怎么给 AI 套上"轨道"，让它只能说我们的产品语言。

## Slide 02 — THE HANDOFF CHAIN WE ALL KNOW · *Problem*
**The workflow we've always used is a chain of translations**
_Designer → Figma → engineer → front-end code → design review → ship._

- Every arrow is a **translation**, and every translation **loses information**.
- The engineer re-derives structure from pixels: "button, card, or banner?"
- Design review lands at the **end**, where changes are most expensive.
- AI can compress this chain — **if we govern it.**

**Visual:** horizontal 5-node arrow flow of the handoff chain; tint the arrows amber/red to mark "information lost here".

**Speaker notes (中文):** 传统前端工作流是一条直线：设计师画图 → 工程师看图、猜结构、写代码 → 设计师最后审核 → 上线。每一个箭头都是一次"翻译"，每次翻译都会丢信息。工程师常常在猜："这块到底是按钮、卡片，还是状态提示？"而且审核在最后才发生，那时候改动最贵。AI 时代这条链可以被大幅压缩——但前提是我们得管好它。

## Slide 03 — HAND-ROLLED UI BYPASSES THE WHOLE SYSTEM · *Problem*
**A `<button class="…">` that "works" is quietly skipping everything that makes it safe**
_The danger of AI isn't that it can't code — it's that it codes too eagerly._

- Even with a library, much UI is still raw `<button>` / `<div>` under deadline pressure.
- It bypasses **design tokens · loading / disabled / accessibility · analytics / logging / permissions / state · team standards**.
- Each one-off looks fine alone; together they **rot the system**.
- In fintech, every "bypass" is a **risk**.

**Visual:** a good-looking raw `<button class="bg-blue-600 …">` snippet, with red strikethrough callouts listing each thing it bypasses.

**Speaker notes (中文):** 一个手写的按钮，看起来能用，但它一口气绕过了一整套东西：绕过 design tokens、绕过 loading / disabled / 无障碍、绕过埋点 / 日志 / 权限 / 状态逻辑、绕过团队规范。这是 AI coding agent 最危险的地方——它不是不会写，而是太会写，于是到处临时造轮子。在 fintech 里，这些"绕过"直接就是风险。

## Slide 04 — THE DEMO · DESIGN STARTS FROM COMPONENTS · *Rails*
**One small loan app — and the designer builds components first, not screens**
_Foundations (tokens) → Components → Screens._

- Start: a working calculator with custom, page-level UI; tooling = Figma MCP + Claude Code.
- The designer creates `Button / Primary / Medium` in Figma, **bound to variables**.
- Then we prompt the Figma MCP to add **Card, Input, StatusBanner, Modal, ChoiceCard**.
- _(live demo)_ AI builds the components **inside Figma**, all on the same tokens.

**Visual:** split screen — left: the messy starting calculator; right: the Figma Components page grid (Button + 5 others).

**Speaker notes (中文):** 接下来用一个简单的贷款 app 演示整个工作流。起点是一个能用、但全是自定义样式的计算器，工具是 Figma MCP + Claude Code。第一步：设计师从**组件**做起，而不是从页面做起——先在 Figma 里建 Button 组件、绑定到变量；然后我用 prompt 让 Figma MCP 把 Card、Input、StatusBanner、Modal、ChoiceCard 也建出来。现场演示。

## Slide 05 — THE BRIDGE · TWO FILES TURN FIGMA INTO GOVERNED CODE · *Rails*
**The bridge — two files turn Figma into governed code**
_A pattern from the Codex course, on Claude Code: `figma-mapping.md` + `CLAUDE.md`._

```
Figma component → figma-mapping.md → CLAUDE.md → Vue component → Generated UI
```

- **`figma-mapping.md`** — Figma component → Vue component + props. The **"Soft Code Connect"** contract.
- **The agent manual** — the AI's working discipline: never hand-roll; always use the mapped component.
- **Codex names it AGENTS.md; Claude Code reads CLAUDE.md** — Claude Code does *not* auto-load `AGENTS.md` (bridge them with an `@AGENTS.md` import).
- Together: **you may not freely draw UI — you may only use our component library.**

**Visual:** the chain as the centerpiece (left→right); spotlight the two files in the middle as the "bridge"; small caption "Codex → AGENTS.md · Claude Code → CLAUDE.md".

**Speaker notes (中文):** 演示完组件，关键来了。这套 AI 桥梁来自 Codex 课程——figma-mapping.md + 一份 agent 操作手册——是设计和代码之间的翻译层。mapping 文件说"哪个 Figma 组件对应哪个 Vue 组件、什么 props"，我们叫它 "Soft Code Connect"。**这里要点明：Codex 用的是 `AGENTS.md`，而我们用 Claude Code，读的是 `CLAUDE.md`——Claude Code 默认不会自动加载 AGENTS.md**（要桥接就用 `@AGENTS.md` import）。链路是单向、确定的：Figma 组件 → mapping → CLAUDE.md → Vue 组件 → 生成的 UI。一句话：**你不能自由画 UI，只能用我们的组件库。**

## Slide 06 — COPY THE CONTRACT IN, GENERATE FROM FIGMA · *Rails*
**Paste the two files, prompt once — the code arrives already speaking the language**
_Prompt engineering → workflow engineering._

- Copy the two files into the repo; one prompt generates `src/components/*.vue` + tokens.
- `npm run build` passes; the mapping/docs stay in sync.
- Old way: every prompt repeats _"don't hand-write button, use tokens…"_
- New way: _"Implement this Figma frame per `AGENTS.md` and `figma-mapping.md`"_ — the prompt becomes an **institution**.

**Visual:** terminal/prompt on the left; the generated `src/components/` file tree appearing on the right.

**Speaker notes (中文):** 我把这两个文件复制进仓库，然后一个 prompt 让 Claude Code 读 Figma 组件、在本地生成 Vue 组件代码和 tokens，并顺手更新文档，build 通过。最大的变化是：prompt 不再是临时指令，而是**沉淀成制度**——以前你每次都要重复"别手写 button、用 tokens"，现在规则写进了 repo，prompt 可以很短。这就从 prompt engineering 升级到了 workflow engineering。现场演示。

## Slide 07 — THE LOOP RUNS BOTH WAYS · *Loop*
**Code can update the design, too — closing the contract loop**
_Engineer + designer review the real UI; sign-off pushes it back into Figma._

- AI can **refactor raw code** into mapped components, then write the UI **back into Figma**.
- In delivery: review the **running app** together, not screenshots.
- Designer approves → local UI **updates the Figma design** → the loop closes.
- _Not blind one-click sync_ — AI **proposes a diff**; dev reviews; tests run; then merge.

**Visual:** a circular Figma ⇄ code loop diagram, with a "review + designer sign-off" gate on the code → Figma arc.

**Speaker notes (中文):** 这个链路不是单向的。AI 也能反过来：把原始代码组件化，再把结果**写回 Figma**。实际交付里，工程师和设计师一起 review **真实跑起来**的前端效果；设计师认可后，用本地 UI 代码去更新 Figma 设计——合约**闭环**。注意：不是"无审查一键同步"，而是 **AI 提变更建议 → 开发 review diff → 跑测试 → 再 merge**。AI 是提建议，不是无脑改生产代码。

## Slide 08 — HANDOFF BECOMES A LOOKUP, NOT A NEGOTIATION · *Loop*
**The old handoff is a game of telephone. The new one is a deterministic mapping — and a review standard.**
_This is where delivery quality jumps._

- **Before:** "same as that button" → "which?" → "the blue one" → "which blue?" → a **new class**.
- **After:** `Button / Primary / Medium → <Button variant="primary" size="md">` · `Input / Tone=Success → <Input tone="success">` · `Card / Variant=Highlight → <Card variant="highlight">`
- **PR review gets an objective rule:** a raw `<button>` in a page is **rejected on sight**.

**Visual:** two columns — left "Before: telephone game" (speech bubbles), right "After: mapping table"; a red ✗ on a raw `<button>`.

**Speaker notes (中文):** 这一页很核心。传统 handoff 像传话游戏："跟上次那个按钮一样"——"哪个？"——"蓝色那个"——"哪个蓝？"——最后又写了个新 class，沟通成本巨大还产生偏差。新的 handoff 变成**确定性查表**：Figma 的 Button/Primary/Medium 就对应 `<Button variant="primary" size="md">`。更重要的是 PR review 有了**客观标准**：页面里出现裸 `<button>`，直接打回。这就是交付质量实打实的提升。

## Slide 09 — THE PAYOFF · CHANGE ONE COMPONENT, THE WHOLE PRODUCT FOLLOWS · *Payoff* ★
**Redesign the Button to feel _alive_ — the contract propagates it everywhere, at once**
_Kenya Hara's Xiaomi "Alive" superellipse: a true squircle, not a rounded rectangle._

- Redesign once: `corner-shape: superellipse()`, gradient + sheen, hover/press morph. **Public API unchanged.**
- Every page uses `<Button>` → **every screen upgrades in one move**. No find-and-replace.
- **Blast radius is known:** token + `Button.vue` + the Figma component — not 20 pages.
- Then the rest is **assembly**: one prompt builds Loan Purpose + Loan Review from Figma frames.

**Visual:** before/after Button hero (rounded vs superellipse, with hover/press states); a small filmstrip of the 3 recoloured screens.

**Speaker notes (中文):** 这是高潮。我们把 Button 重设计成"活的"——小米 Alive 的 superellipse 曲线、渐变、hover/press 形变，但公开 API 没变。关键在于：因为每页用的都是 `<Button>`，**一次重设计，所有屏幕同时升级**，不用全局查找替换；而且影响范围**已知且收敛**：token + Button.vue + Figma 组件，不会散落到 20 个页面。这就是"轨道"最大的好处——你**敢做**系统级改动。剩下的就是**拼装**：一个 prompt 从 Figma frame 生成 Loan Purpose 和 Loan Review 两个页面。

## Slide 10 — WHY THIS MATTERS · WHAT AI-ON-RAILS BUYS YOU · *Payoff*
**Not "sync." An AI-executable interface protocol — constrained, verifiable, scalable.**

- **AI** uses the product language (no freelancing); prompts become **versioned assets**.
- **Design** hands off semantics; **engineering** reviews architecture / state / a11y, **not pixels**.
- **Governance** — one shared vocabulary (Figma = Vue = tokens = docs); rules can become **lint / CI checks**.
- **Fintech** — submit = `<Button :loading :disabled>`, error = `<StatusBanner variant="error">`: risk-sensitive UI is **encapsulated, not improvised**.

**Visual:** a 2×2 "who benefits" matrix (AI / Design / Engineering / Team) with a highlighted fintext "compliance control" chip.

**Speaker notes (中文):** 把价值收口。对 **AI**：不再自由发挥，用产品语言；prompt 变成可版本化的资产。对**设计/工程**：交付语义、review 架构状态无障碍，而不是搬像素。对**治理**：Figma、Vue、token、文档用同一套词汇，规则还能变成 lint / CI 检查——很多 design system 失败不是没组件，而是设计侧和代码侧不是同一种语言。对**我们 fintech**：UI 背后有合规含义，把高风险状态（提交、错误提示）封装进组件，比让 AI 每页临时发挥安全得多。

## Slide 11 — ONE QUESTION BEFORE WE CELEBRATE · *The Catch*
**The Codex team's approach has a shortcoming. What is it?**
_(ask the room — then pause)_

- **Where does this workflow break as it scales?**
- _Hint: look at_ `figma-mapping.md`.

**Visual:** a large "?" with the `figma-mapping.md` file icon spotlighted; leave whitespace for the pause.

**Speaker notes (中文):** 庆祝之前，先抛个问题给大家：Codex 团队教我们的这套方法，**有一个短板**。你们猜是什么？（停顿，请大家回答）提示——看 `figma-mapping.md`。

## Slide 12 — THE ANSWER · IT DOESN'T SCALE, AND THE FIX COSTS MONEY · *The Catch*
**More components → a bigger mapping → it eats the AI's context and drifts from reality**
_The method survives the budget; doing it properly needs a seat._

- A hand-maintained `figma-mapping.md` grows with the library — large mappings **blow the context window** and go **stale**.
- Figma's real answer is **Code Connect** (mappings next to the components) — but it's **Enterprise-only**.
- On Pro, **"Soft Code Connect"** is the honest stand-in.
- So the only real blocker is **money**: official Code Connect needs a **Dev seat — £14 / month**. _(Cheaper than an afternoon of "which blue did you mean?")_

**Visual:** a mapping file ballooning → a "context overflow" icon; then a deadpan **£14/mo** price tag.

**Speaker notes (中文):** 答案：`figma-mapping.md` **不 scale**。组件越多，这个手维护的映射文件越大，会**撑爆上下文窗口**，还容易和实际代码**不同步**。Figma 其实有更好的方案——**Code Connect**，映射和组件代码放一起、自动化，但**只有企业版才有**。在 Professional 上，我们手写的 "Soft Code Connect" 是诚实的替代品。所以结论很朴实：这套流程真能提升生产力，我们应该尽快用 AI 来管理 Figma，**唯一的代价是钱**——要正经用官方 Code Connect，至少一个 **Dev 席位，每月 14 英镑**。（停顿）这比一个下午反复问"你说的到底是哪个蓝"便宜多了。谢谢大家。
