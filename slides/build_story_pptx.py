#!/usr/bin/env python3
"""
Build slides/story-deck.pptx — VISUAL, low-text story deck in Anthropic's design language.

Design system (Anthropic-flavoured, tuned for information absorption):
  - Warm ivory paper background, warm near-black ink, ONE clay/terracotta accent used
    only on the focal element of each slide (Von Restorff isolation effect).
  - Serif display headlines (literary, considered), clean sans for labels, mono for code.
  - A recurring radial "spark" motif + a 5-stage progress tracker (orientation / serial position).
  - Soft figure-ground cards instead of heavy outlines; generous whitespace; one idea per slide;
    diagrams over prose (picture-superiority); the full narration lives in Chinese speaker notes.

    python3 slides/build_story_pptx.py            # needs python-pptx
Preview: soffice --headless --convert-to pdf --outdir /tmp slides/story-deck.pptx
         gs -sDEVICE=png16m -r96 -sOutputFile=/tmp/sd-%02d.png /tmp/story-deck.pdf
build_story_pptx.py is the SOURCE OF TRUTH for layout; story-deck.md is the narrative outline.
"""
import math
import re
from pptx import Presentation
from pptx.util import Inches as In, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.oxml.ns import qn


def _flat(sp):
    """Force a flat shape: kill inherited shadow AND strip the theme style ref
    (the <p:style> element re-applies a themed drop-shadow that shadow.inherit can't)."""
    try:
        sp.shadow.inherit = False
    except Exception:
        pass
    el = sp._element
    st = el.find(qn('p:style'))
    if st is not None:
        el.remove(st)

# ---- Anthropic-flavoured palette ----
PAPER   = RGBColor(0xF4, 0xF1, 0xEA)   # warm ivory background
CARD    = RGBColor(0xFB, 0xFA, 0xF5)   # warm white card
PANEL   = RGBColor(0xE8, 0xE2, 0xD4)   # warm sand (muted / "old" things)
INK     = RGBColor(0x20, 0x20, 0x1D)   # warm near-black
INK2    = RGBColor(0x6B, 0x65, 0x57)   # warm gray (secondary text)
CLAY    = RGBColor(0xCC, 0x78, 0x5C)   # Claude clay — the ONE accent
CLAY_HI = RGBColor(0xDC, 0x93, 0x79)   # lighter clay (sheen)
RUST    = RGBColor(0xA6, 0x52, 0x36)   # deeper clay for emphasis text
CLAYSFT = RGBColor(0xF1, 0xDD, 0xD2)   # clay tint fill
LINE    = RGBColor(0xDD, 0xD5, 0xC6)   # warm hairline
SLATE   = RGBColor(0x9C, 0x93, 0x82)   # warm taupe (muted arrows/old)
BRICK   = RGBColor(0xB0, 0x3A, 0x2B)   # warm brick red (negative ✗)
BRICKBG = RGBColor(0xF3, 0xE2, 0xDD)   # brick tint
INKDK   = RGBColor(0x29, 0x27, 0x22)   # warm dark for code chips
WHITE   = RGBColor(0xFF, 0xFF, 0xFF)

SERIF = "Georgia"
SANS  = "Arial"
MONO  = "Consolas"

RR   = MSO_SHAPE.ROUNDED_RECTANGLE
RECT = MSO_SHAPE.RECTANGLE
OVAL = MSO_SHAPE.OVAL

DECK = "Don't Let AI Freelance Your UI"
STAGES = ["Problem", "Rails", "Loop", "Payoff", "The Catch"]

prs = Presentation()
prs.slide_width = In(13.333)
prs.slide_height = In(7.5)
BLANK = prs.slide_layouts[6]


# -------------------------------------------------- text + shape helpers
def _set(tf, lines, size, color, bold=False, italic=False, align=PP_ALIGN.CENTER,
         anchor=MSO_ANCHOR.MIDDLE, font=SANS, space=3, leading=None):
    tf.word_wrap = True
    if anchor is not None:
        tf.vertical_anchor = anchor
    tf.margin_left = Pt(5); tf.margin_right = Pt(5)
    tf.margin_top = Pt(2); tf.margin_bottom = Pt(2)
    if isinstance(lines, str):
        lines = [lines]
    for i, ln in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align; p.space_after = Pt(space); p.space_before = Pt(0)
        if leading:
            p.line_spacing = leading
        segs = ln if isinstance(ln, list) else [ln]
        for seg in segs:
            if isinstance(seg, tuple):
                txt, *rest = seg
                c = rest[0] if len(rest) > 0 and rest[0] else color
                b = rest[1] if len(rest) > 1 else bold
                f = rest[2] if len(rest) > 2 else font
                it = rest[3] if len(rest) > 3 else italic
            else:
                txt, c, b, f, it = seg, color, bold, font, italic
            r = p.add_run(); r.text = txt
            r.font.size = Pt(size); r.font.bold = b; r.font.italic = it
            r.font.color.rgb = c; r.font.name = f


def box(s, x, y, w, h, lines="", fill=CARD, fg=INK, line=LINE, size=13, bold=False,
        shape=RR, lw=1.0, font=SANS, anchor=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER, space=3):
    sp = s.shapes.add_shape(shape, In(x), In(y), In(w), In(h))
    if fill is None:
        sp.fill.background()
    else:
        sp.fill.solid(); sp.fill.fore_color.rgb = fill
    if line is None:
        sp.line.fill.background()
    else:
        sp.line.color.rgb = line; sp.line.width = Pt(lw)
    _flat(sp)
    if lines != "":
        _set(sp.text_frame, lines, size, fg, bold=bold, font=font, anchor=anchor, align=align, space=space)
    return sp


def arrow(s, x, y, w, h, fill=SLATE, shape=MSO_SHAPE.RIGHT_ARROW):
    sp = s.shapes.add_shape(shape, In(x), In(y), In(w), In(h))
    sp.fill.solid(); sp.fill.fore_color.rgb = fill
    sp.line.fill.background(); _flat(sp)
    return sp


def txt(s, x, y, w, h, lines, size, color=INK2, bold=False, italic=False,
        align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.TOP, font=SANS, leading=None, space=3):
    tb = s.shapes.add_textbox(In(x), In(y), In(w), In(h))
    _set(tb.text_frame, lines, size, color, bold=bold, italic=italic, align=align,
         anchor=anchor, font=font, leading=leading, space=space)
    return tb


def dot(s, cx, cy, r, fill, line=None):
    sp = s.shapes.add_shape(OVAL, In(cx - r), In(cy - r), In(2 * r), In(2 * r))
    sp.fill.solid(); sp.fill.fore_color.rgb = fill
    if line is None:
        sp.line.fill.background()
    else:
        sp.line.color.rgb = line; sp.line.width = Pt(1)
    _flat(sp)
    return sp


# The actual Anthropic / Claude symbol — the organic radial "burst" with rays of varying
# thickness and soft edges (Wikimedia "Claude AI symbol.svg", viewBox 0 0 100 100).
CLAUDE_PATH = (
    "m19.6 66.5 19.7-11 .3-1-.3-.5h-1l-3.3-.2-11.2-.3L14 53l-9.5-.5-2.4-.5L0 49l.2-1.5 2-1.3"
    " 2.9.2 6.3.5 9.5.6 6.9.4L38 49.1h1.6l.2-.7-.5-.4-.4-.4L29 41l-10.6-7-5.6-4.1-3-2-1.5-2"
    "-.6-4.2 2.7-3 3.7.3.9.2 3.7 2.9 8 6.1L37 36l1.5 1.2.6-.4.1-.3-.7-1.1L33 25l-6-10.4-2.7-4.3"
    "-.7-2.6c-.3-1-.4-2-.4-3l3-4.2L28 0l4.2.6L33.8 2l2.6 6 4.1 9.3L47 29.9l2 3.8 1 3.4.3 1h.7v-.5"
    "l.5-7.2 1-8.7 1-11.2.3-3.2 1.6-3.8 3-2L61 2.6l2 2.9-.3 1.8-1.1 7.7L59 27.1l-1.5 8.2h.9l1-1.1"
    " 4.1-5.4 6.9-8.6 3-3.5L77 13l2.3-1.8h4.3l3.1 4.7-1.4 4.9-4.4 5.6-3.7 4.7-5.3 7.1-3.2 5.7.3.4"
    "h.7l12-2.6 6.4-1.1 7.6-1.3 3.5 1.6.4 1.6-1.4 3.4-8.2 2-9.6 2-14.3 3.3-.2.1.2.3 6.4.6 2.8.2h6.8"
    "l12.6 1 3.3 2 1.9 2.7-.3 2-5.1 2.6-6.8-1.6-16-3.8-5.4-1.3h-.8v.4l4.6 4.5 8.3 7.5L89 80.1l.5 2.4"
    "-1.3 2-1.4-.2-9.2-7-3.6-3-8-6.8h-.5v.7l1.8 2.7 9.8 14.7.5 4.5-.7 1.4-2.6 1-2.7-.6-5.8-8-6-9"
    "-4.7-8.2-.5.4-2.9 30.2-1.3 1.5-3 1.2-2.5-2-1.4-3 1.4-6.2 1.6-8 1.3-6.4 1.2-7.9.7-2.6v-.2H49"
    "L43 72l-9 12.3-7.2 7.6-1.7.7-3-1.5.3-2.8L24 86l10-12.8 6-7.9 4-4.6-.1-.5h-.3L17.2 77.4l-4.7.6"
    "-2-2 .2-3 1-1 8-5.5Z"
)


def _cubic(p0, p1, p2, p3, k=5):
    out = []
    for i in range(1, k + 1):
        t = i / k; mt = 1 - t
        out.append((mt**3 * p0[0] + 3 * mt * mt * t * p1[0] + 3 * mt * t * t * p2[0] + t**3 * p3[0],
                    mt**3 * p0[1] + 3 * mt * mt * t * p1[1] + 3 * mt * t * t * p2[1] + t**3 * p3[1]))
    return out


def _parse_path(d):
    """Parse an SVG path (M/L/H/V/C/Z, absolute+relative, implicit lineto) into absolute
    points, flattening the few cubic curves into short segments."""
    toks = re.findall(r'[A-Za-z]|-?\d*\.?\d+', d)
    pts = []; i = 0; cur = (0.0, 0.0); start = (0.0, 0.0); cmd = None
    def num():
        nonlocal i; v = float(toks[i]); i += 1; return v
    while i < len(toks):
        if re.match(r'[A-Za-z]', toks[i]):
            cmd = toks[i]; i += 1
        elif cmd in ('m', 'M'):                       # implicit lineto after a moveto
            cmd = 'l' if cmd == 'm' else 'L'
        if cmd in ('M', 'm'):
            x, y = num(), num()
            cur = (x, y) if cmd == 'M' else (cur[0] + x, cur[1] + y); start = cur; pts.append(cur)
        elif cmd in ('L', 'l'):
            x, y = num(), num()
            cur = (x, y) if cmd == 'L' else (cur[0] + x, cur[1] + y); pts.append(cur)
        elif cmd in ('H', 'h'):
            x = num(); cur = (x if cmd == 'H' else cur[0] + x, cur[1]); pts.append(cur)
        elif cmd in ('V', 'v'):
            y = num(); cur = (cur[0], y if cmd == 'V' else cur[1] + y); pts.append(cur)
        elif cmd in ('C', 'c'):
            a, b, c, dd, e, f = num(), num(), num(), num(), num(), num()
            if cmd == 'c':
                p1, p2, p3 = (cur[0]+a, cur[1]+b), (cur[0]+c, cur[1]+dd), (cur[0]+e, cur[1]+f)
            else:
                p1, p2, p3 = (a, b), (c, dd), (e, f)
            pts.extend(_cubic(cur, p1, p2, p3)); cur = p3
        elif cmd in ('Z', 'z'):
            cur = start
        else:
            i += 1
    return pts


def _norm(pts):
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    cxb = (min(xs) + max(xs)) / 2; cyb = (min(ys) + max(ys)) / 2
    m = max(max(xs) - min(xs), max(ys) - min(ys))
    return [((x - cxb) / m, (y - cyb) / m) for x, y in pts]


CLAUDE_UNIT = _norm(_parse_path(CLAUDE_PATH))   # centred, fit to [-0.5, 0.5]


def spark(s, cx, cy, r, color=CLAY, **_):
    """Draw the real Anthropic/Claude burst (filled) centred at (cx,cy), max extent = 2*r.
    Extra kwargs (glint/rays/lw) are accepted-and-ignored for legacy call sites."""
    pts = [(In(cx + ux * 2 * r), In(cy + uy * 2 * r)) for ux, uy in CLAUDE_UNIT]
    fb = s.shapes.build_freeform(pts[0][0], pts[0][1], scale=1.0)
    fb.add_line_segments(pts[1:], close=True)
    sp = fb.convert_to_shape()
    sp.fill.solid(); sp.fill.fore_color.rgb = color
    sp.line.fill.background()
    _flat(sp)
    return sp


# -------------------------------------------------- slide chrome
def slide(eyebrow, title, sub=None, stage=None, notes="", focal_title_word=None):
    s = prs.slides.add_slide(BLANK)
    box(s, 0, 0, 13.333, 7.5, fill=PAPER, line=None, shape=RECT)
    # spark motif + eyebrow (top-left)
    if eyebrow is not None:
        spark(s, 1.04, 0.86, 0.17, color=CLAY, rays=12, lw=1.5)
        txt(s, 1.32, 0.66, 6.0, 0.4, eyebrow.upper(), 12.5, INK2, bold=True,
            align=PP_ALIGN.LEFT, font=SANS)
    # progress tracker (top-right): 5 stages
    if stage is not None:
        bx = 9.7; gap = 0.62
        for i, _ in enumerate(STAGES):
            cx = bx + i * gap
            if i < stage:
                dot(s, cx, 0.82, 0.055, CLAY)
            elif i == stage:
                dot(s, cx, 0.82, 0.10, CLAY)
            else:
                dot(s, cx, 0.82, 0.055, LINE)
    # serif title
    if isinstance(title, str):
        title = [title]
    _title(s, title, focal_title_word)
    if sub:
        txt(s, 1.04, 2.42, 10.8, 0.55, sub, 14.5, INK2, italic=True,
            align=PP_ALIGN.LEFT, font=SERIF)
    # footer
    txt(s, 1.04, 7.06, 8.0, 0.3, DECK, 9, INK2, align=PP_ALIGN.LEFT, font=SANS)
    s.notes_slide.notes_text_frame.text = notes
    return s


def _title(s, lines, focal_word=None):
    para = []
    for ln in lines:
        if focal_word and focal_word in ln:
            a, b = ln.split(focal_word, 1)
            seg = []
            if a:
                seg.append((a, INK, True, SERIF))
            seg.append((focal_word, CLAY, True, SERIF))
            if b:
                seg.append((b, INK, True, SERIF))
            para.append(seg)
        else:
            para.append([(ln, INK, True, SERIF)])
    txt(s, 1.0, 1.28, 11.3, 1.15, para, 31, INK, bold=True,
        align=PP_ALIGN.LEFT, font=SERIF, leading=1.0, space=2)


# ==================================================================== slides
def s01():
    s = prs.slides.add_slide(BLANK)
    box(s, 0, 0, 13.333, 7.5, fill=PAPER, line=None, shape=RECT)
    # big hero sparkle, right
    spark(s, 10.55, 3.5, 1.85, color=CLAY, glint=CLAY_HI)
    txt(s, 1.1, 2.35, 8.6, 2.0,
        [[("Don't let AI ", INK, True, SERIF)], [("freelance your UI.", CLAY, True, SERIF)]],
        50, INK, align=PP_ALIGN.LEFT, font=SERIF, leading=1.02, space=2)
    txt(s, 1.12, 4.55, 8.4, 0.7,
        "How Figma MCP + Claude Code put an AI coding agent on your component system's rails.",
        18, INK2, italic=True, align=PP_ALIGN.LEFT, font=SERIF)
    txt(s, 1.12, 5.5, 8.4, 0.5,
        "One small loan app · the whole workflow · design ↔ code as a living contract.",
        13, INK2, align=PP_ALIGN.LEFT, font=SANS)
    box(s, 1.12, 5.32, 0.62, 0.03, fill=CLAY, line=None, shape=RECT)
    s.notes_slide.notes_text_frame.text = (
        "开场。今天不是介绍一个工具，而是讲一个问题。当 AI 真的会写代码之后，它最大的风险不是写不出来，"
        "而是太能写——到处临时造轮子。我用一个很简单的贷款项目，演示我们怎么给 AI 套上“轨道”，"
        "让它只能说我们的产品语言。")


def s02():
    s = slide("Problem", "A chain of translations", "Designer → Figma → engineer → code → review → ship.",
              stage=0,
              notes="传统前端工作流是一条直线：设计师画图 → 工程师看图、猜结构、写代码 → 设计师最后审核 → 上线。"
                    "每一个箭头都是一次“翻译”，每次翻译都会丢信息。工程师常在猜：这块到底是按钮、卡片，还是状态提示？"
                    "而且审核在最后才发生，那时候改动最贵。AI 时代这条链可以被大幅压缩——但前提是我们得管好它。")
    nodes = ["Designer", "Figma", "Engineer", "Code", "Review", "Ship"]
    w, h, gap = 1.5, 0.92, 0.36
    x = 1.04; y = 3.55
    for i, n in enumerate(nodes):
        box(s, x, y, w, h, n, fill=CARD, fg=INK, line=LINE, size=13, font=SANS)
        if i < len(nodes) - 1:
            arrow(s, x + w + 0.02, y + (h - 0.26) / 2, gap - 0.04, 0.26, fill=SLATE)
        x += w + gap
    txt(s, 1.04, 4.85, 11.2, 0.5,
        "Every arrow is a translation — and every translation loses information.",
        15.5, INK2, italic=True, align=PP_ALIGN.LEFT, font=SERIF)
    txt(s, 1.04, 5.55, 11.2, 0.5,
        [[("AI can compress this chain — ", INK, False), ("if we govern it.", RUST, True)]],
        16, INK, align=PP_ALIGN.LEFT, font=SANS)


def s03():
    s = slide("Problem", "Hand-rolled UI bypasses the system",
              "A <button class=\"…\"> that \"works\" skips everything that makes it safe.",
              stage=0,
              notes="一个手写的按钮，看起来能用，但它一口气绕过了一整套东西：绕过 design tokens、"
                    "绕过 loading / disabled / 无障碍、绕过埋点 / 日志 / 权限 / 状态逻辑、绕过团队规范。"
                    "这是 AI coding agent 最危险的地方——它不是不会写，而是太会写，于是到处临时造轮子。"
                    "在 fintech 里，这些“绕过”直接就是风险。")
    box(s, 4.32, 2.95, 4.7, 0.82,
        [[("<button class=\"bg-blue-600 px-4 py-2\">", WHITE, True, MONO)]],
        fill=INKDK, line=None, size=14)
    tags = [("Design tokens", "hardcoded hex / spacing"),
            ("States", "loading · disabled · a11y"),
            ("Cross-cutting", "analytics · logging · permissions"),
            ("Standards", "naming · review rules")]
    w, h, gap = 2.7, 1.4, 0.2
    x = 1.04; y = 4.25
    for head, detail in tags:
        sp = box(s, x, y, w, h, "", fill=CARD, line=LINE)
        _set(sp.text_frame,
             [[("✗  ", BRICK, True), (head, INK, True)], [(detail, INK2, False)]], 13, INK, space=4)
        x += w + gap
    txt(s, 1.04, 5.85, 11.2, 0.5,
        "Looks fine alone · rots the system in aggregate · in fintech, every bypass is a risk.",
        13.5, INK2, italic=True, align=PP_ALIGN.LEFT, font=SERIF)


def s04():
    s = slide("Rails", "Design starts from components", "Foundations (tokens) → Components → Screens.",
              stage=1,
              notes="接下来用一个简单的贷款 app 演示整个工作流。起点是一个能用、但全是自定义样式的计算器，"
                    "工具是 Figma MCP + Claude Code。第一步：设计师从组件做起，而不是从页面做起——"
                    "先在 Figma 里建 Button 组件、绑定到变量；然后我用 prompt 让 Figma MCP 把 "
                    "Card、Input、StatusBanner、Modal、ChoiceCard 也建出来。现场演示。")
    box(s, 1.04, 3.0, 3.9, 2.12, ["Messy calculator", "custom, page-level UI"],
        fill=PANEL, fg=INK2, line=None, size=15, font=SERIF)
    arrow(s, 5.1, 3.85, 0.6, 0.42, fill=CLAY)
    comps = [("Button", True), ("Card", False), ("Input", False),
             ("StatusBanner", False), ("Modal", False), ("ChoiceCard", False)]
    cw, ch, gx, gy = 2.0, 0.95, 0.2, 0.22
    bx, by = 6.0, 3.0
    for i, (name, hi) in enumerate(comps):
        x = bx + (i % 3) * (cw + gx); y = by + (i // 3) * (ch + gy)
        box(s, x, y, cw, ch, name, fill=(CLAY if hi else CARD), fg=(WHITE if hi else INK),
            line=(None if hi else LINE), size=14, bold=hi)
    txt(s, 6.0, 5.18, 6.4, 0.4, "bound to the same Figma variables", 12, INK2, italic=True,
        align=PP_ALIGN.LEFT, font=SERIF)
    txt(s, 1.04, 6.15, 11.2, 0.4,
        [[("The designer builds components first", INK, True),
          (" — then prompts add the rest, inside Figma.", INK2, False)]],
        13.5, INK, align=PP_ALIGN.LEFT, font=SANS)


def s05():
    s = slide("Rails", "The bridge: two files, one contract",
              "A pattern from the Codex course, on Claude Code.", stage=1,
              notes="演示完组件，关键来了。这套 AI 桥梁来自 Codex 课程——figma-mapping.md + 一份 agent 操作手册——"
                    "是设计和代码之间的翻译层。mapping 文件说哪个 Figma 组件对应哪个 Vue 组件、什么 props，"
                    "我们叫它 Soft Code Connect。这里要点明：Codex 用的是 AGENTS.md，而我们用 Claude Code，"
                    "读的是 CLAUDE.md——Claude Code 默认不会自动加载 AGENTS.md（要桥接就用 @AGENTS.md import）。"
                    "一句话：你不能自由画 UI，只能用我们的组件库。")
    nodes = [("Figma\ncomponent", False), ("figma-mapping.md", True),
             ("CLAUDE.md", True), ("Vue\ncomponent", False), ("Generated\nUI", False)]
    w, h, gap = 2.0, 1.04, 0.36
    x = 1.0; y = 3.45
    bx0 = bx1 = None
    for i, (n, hi) in enumerate(nodes):
        box(s, x, y, w, h, n.split("\n"), fill=(CLAY if hi else CARD), fg=(WHITE if hi else INK),
            line=(None if hi else LINE), size=13, bold=hi, font=(MONO if hi else SANS))
        if hi:
            bx0 = x if bx0 is None else bx0; bx1 = x + w
        if i < len(nodes) - 1:
            arrow(s, x + w + 0.02, y + (h - 0.26) / 2, gap - 0.04, 0.26, fill=(CLAY if 0 < i < 3 else SLATE))
        x += w + gap
    txt(s, bx0, 3.06, bx1 - bx0, 0.34, "THE CONTRACT", 11, RUST, bold=True, font=SANS)
    box(s, bx0, 3.34, bx1 - bx0, 0.02, fill=CLAY, line=None, shape=RECT)
    txt(s, 1.0, 4.85, 11.3, 0.4,
        [[("Codex → ", INK2, False), ("AGENTS.md", RUST, True, MONO),
          ("      Claude Code → ", INK2, False), ("CLAUDE.md", RUST, True, MONO),
          ("   (not auto-loaded; bridge with @AGENTS.md)", INK2, False)]],
        12.5, INK2, align=PP_ALIGN.LEFT)
    txt(s, 1.0, 5.5, 11.3, 0.5,
        "You may not freely draw UI — you may only use our component library.",
        16, INK, bold=True, align=PP_ALIGN.LEFT, font=SERIF)


def s06():
    s = slide("Rails", "Paste the contract, generate from Figma",
              "prompt engineering → workflow engineering.", stage=1,
              notes="我把这两个文件复制进仓库，然后一个 prompt 让 Claude Code 读 Figma 组件、在本地生成 "
                    "Vue 组件代码和 tokens，并顺手更新文档，build 通过。最大的变化是：prompt 不再是临时指令，"
                    "而是沉淀成制度——以前每次都要重复“别手写 button、用 tokens”，现在规则写进了 repo，"
                    "prompt 可以很短。这就从 prompt engineering 升级到了 workflow engineering。现场演示。")
    box(s, 1.04, 3.1, 3.0, 0.74, "figma-mapping.md", fill=CARD, fg=INK, line=LINE, size=13, font=MONO)
    box(s, 1.04, 4.06, 3.0, 0.74, "CLAUDE.md", fill=CARD, fg=INK, line=LINE, size=13, font=MONO)
    arrow(s, 4.2, 3.62, 0.66, 0.42, fill=CLAY)
    box(s, 5.05, 3.2, 1.95, 1.5, ["ONE", "PROMPT"], fill=CLAY, fg=WHITE, line=None, size=15, bold=True)
    arrow(s, 7.15, 3.62, 0.66, 0.42, fill=CLAY)
    sp = box(s, 8.0, 2.85, 4.3, 2.2, "", fill=CARD, line=LINE)
    _set(sp.text_frame,
         [[("src/components/", RUST, True, MONO)], "Button.vue", "Card.vue", "Input.vue",
          "StatusBanner.vue", "Modal.vue", "ChoiceCard.vue", [("+ design tokens", INK2, False)]],
         12.5, INK, align=PP_ALIGN.LEFT)
    txt(s, 1.04, 5.55, 11.2, 0.5,
        "“Implement this Figma frame per CLAUDE.md and figma-mapping.md.”  —  the prompt is now an institution.",
        13.5, INK2, italic=True, align=PP_ALIGN.LEFT, font=SERIF)


def s07():
    s = slide("Loop", "The loop runs both ways",
              "Code can update the design, too — closing the contract.", stage=2,
              notes="这个链路不是单向的。AI 也能反过来：把原始代码组件化，再把结果写回 Figma。"
                    "实际交付里，工程师和设计师一起 review 真实跑起来的前端效果；设计师认可后，"
                    "用本地 UI 代码去更新 Figma 设计——合约闭环。注意：不是“无审查一键同步”，"
                    "而是 AI 提变更建议 → 开发 review diff → 跑测试 → 再 merge。AI 是提建议，不是无脑改生产代码。")
    box(s, 1.3, 3.15, 4.2, 2.35, ["FIGMA", "the design — source of truth"],
        fill=CARD, fg=INK, line=LINE, size=17, font=SERIF)
    box(s, 7.85, 3.15, 4.2, 2.35, ["CODE", "the running app"],
        fill=CARD, fg=INK, line=LINE, size=17, font=SERIF)
    arrow(s, 5.6, 3.35, 2.2, 0.46, fill=SLATE)
    txt(s, 5.6, 2.98, 2.2, 0.35, "generate (via mapping)", 11, INK2, font=SANS)
    arrow(s, 5.6, 4.85, 2.2, 0.46, fill=CLAY, shape=MSO_SHAPE.LEFT_ARROW)
    txt(s, 5.4, 5.34, 2.6, 0.35, "review + sign-off → write back", 11, RUST, bold=True, font=SANS)
    txt(s, 1.3, 6.0, 10.8, 0.5,
        "Not blind sync — AI proposes a diff · dev reviews · tests run · then merge.",
        14, INK, bold=True, align=PP_ALIGN.LEFT, font=SANS)


def s08():
    s = slide("Loop", "Handoff: a lookup, not a negotiation",
              "The old handoff is a game of telephone; the new one is a deterministic mapping.", stage=2,
              notes="这一页很核心。传统 handoff 像传话游戏：“跟上次那个按钮一样”——“哪个？”——“蓝色那个”——“哪个蓝？”"
                    "——最后又写了个新 class，沟通成本巨大还产生偏差。新的 handoff 变成确定性查表：Figma 的 "
                    "Button/Primary/Medium 就对应 <Button variant=primary size=md>。更重要的是 PR review 有了客观标准："
                    "页面里出现裸 <button>，直接打回。这就是交付质量实打实的提升。")
    txt(s, 1.04, 2.95, 4.4, 0.36, "BEFORE — telephone game", 12, INK2, bold=True, align=PP_ALIGN.LEFT)
    for j, b in enumerate(["“same as that button”", "“the blue one” — “which blue?”",
                           "→ engineer writes a new class"]):
        box(s, 1.04, 3.4 + j * 0.82, 4.5, 0.68, b, fill=PANEL, fg=INK2, line=None, size=12.5, font=SERIF)
    txt(s, 6.1, 2.95, 6.4, 0.36, "AFTER — deterministic mapping", 12, RUST, bold=True, align=PP_ALIGN.LEFT)
    rows = [("Button / Primary / Medium", "<Button variant=\"primary\" size=\"md\">"),
            ("Input / Tone=Success", "<Input tone=\"success\">"),
            ("Card / Variant=Highlight", "<Card variant=\"highlight\">")]
    for j, (fg_, code) in enumerate(rows):
        y = 3.4 + j * 0.82
        box(s, 6.1, y, 2.95, 0.68, fg_, fill=CLAYSFT, fg=RUST, line=None, size=11.5, bold=True)
        arrow(s, 9.1, y + 0.2, 0.36, 0.28, fill=CLAY)
        box(s, 9.5, y, 2.95, 0.68, code, fill=INKDK, fg=WHITE, line=None, size=11, font=MONO)
    box(s, 1.04, 5.95, 11.4, 0.66,
        [[("✗   ", BRICK, True), ("a raw <button> in a page is rejected on sight — review has an objective rule",
                                  INK, True)]],
        fill=BRICKBG, line=None, size=14)


def s09():
    s = slide("Payoff", "Change one component, the whole product follows",
              "Redesign the Button to feel alive (Hara's superellipse); the contract propagates it.",
              stage=3,
              notes="这是高潮。我们把 Button 重设计成“活的”——小米 Alive 的 superellipse 曲线、渐变、hover/press 形变，"
                    "但公开 API 没变。关键在于：因为每页用的都是 <Button>，一次重设计，所有屏幕同时升级，不用全局查找替换；"
                    "而且影响范围已知且收敛：token + Button.vue + Figma 组件，不会散落到 20 个页面。"
                    "这就是轨道最大的好处——你敢做系统级改动。剩下的就是拼装：一个 prompt 从 Figma frame 生成 "
                    "Loan Purpose 和 Loan Review 两个页面。")
    box(s, 1.5, 2.95, 2.85, 0.96, "Button", fill=PANEL, fg=INK2, line=None, size=16, font=SANS)
    txt(s, 1.5, 3.98, 2.85, 0.35, "plain rounded rectangle", 11, INK2, font=SERIF, italic=True)
    arrow(s, 4.7, 3.24, 1.45, 0.42, fill=CLAY)
    txt(s, 4.55, 2.84, 1.78, 0.4, "redesign once · API unchanged", 10.5, INK2, font=SANS)
    box(s, 6.5, 2.95, 2.85, 0.96, "", fill=CLAY, line=None)
    box(s, 6.5, 2.95, 2.85, 0.42, "", fill=CLAY_HI, line=None)
    txt(s, 6.5, 2.95, 2.85, 0.96, "Button", 16, WHITE, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    txt(s, 6.5, 3.98, 2.85, 0.35, "superellipse · alive", 11, RUST, bold=True, font=SANS)
    txt(s, 1.04, 4.62, 11.3, 0.4,
        [[("Every page uses <Button>", INK, True), (" → every screen upgrades in one move.", INK2, False)]],
        14, INK, align=PP_ALIGN.LEFT, font=SANS)
    screens = ["Calculator", "Loan Purpose", "Loan Review"]
    sw, gx = 2.5, 0.5
    sx = (13.333 - (3 * sw + 2 * gx)) / 2
    for name in screens:
        box(s, sx, 5.12, sw, 1.2, name, fill=CARD, fg=INK, line=LINE, size=13, font=SANS)
        sx += sw + gx
    txt(s, 1.04, 6.45, 11.3, 0.32,
        "Blast radius is known: token + Button.vue + the Figma component — not 20 pages.",
        11, INK2, italic=True, align=PP_ALIGN.CENTER, font=SERIF)


def s10():
    s = slide("Payoff", "What AI-on-rails buys you",
              "An AI-executable interface protocol — constrained, verifiable, scalable.", stage=3,
              notes="把价值收口。对 AI：不再自由发挥，用产品语言；prompt 变成可版本化的资产。"
                    "对设计/工程：交付语义、review 架构状态无障碍，而不是搬像素。对治理：Figma、Vue、token、文档"
                    "用同一套词汇，规则还能变成 lint / CI 检查——很多 design system 失败不是没组件，"
                    "而是设计侧和代码侧不是同一种语言。对我们 fintech：UI 背后有合规含义，"
                    "把高风险状态（提交、错误提示）封装进组件，比让 AI 每页临时发挥安全得多。")
    cells = [("AI", "uses the product language\nprompts = versioned assets"),
             ("Design + Engineering", "hand off semantics\nreview logic, not pixels"),
             ("Governance", "one shared vocabulary\nrules → lint / CI checks"),
             ("Team", "designer · engineer · AI · reviewer\nread one contract")]
    cw, ch, gx, gy = 5.55, 1.32, 0.3, 0.24
    x0, y0 = 1.04, 2.95
    for i, (head, body) in enumerate(cells):
        x = x0 + (i % 2) * (cw + gx); y = y0 + (i // 2) * (ch + gy)
        sp = box(s, x, y, cw, ch, "", fill=CARD, line=LINE)
        _set(sp.text_frame, [[(head, RUST, True)]] + [[(ln, INK, False)] for ln in body.split("\n")],
             13.5, INK, space=3)
    box(s, 1.04, 5.85, 11.45, 0.72,
        [[("For fintech:  ", WHITE, True),
          ("submit & error states are encapsulated, not improvised — a compliance control.", WHITE, False)]],
        fill=CLAY, line=None, size=15)


def s11():
    s = slide("The Catch", "One question before we celebrate",
              "The Codex team's approach has a shortcoming. What is it?", stage=4,
              notes="庆祝之前，先抛个问题给大家：Codex 团队教我们的这套方法，有一个短板。你们猜是什么？"
                    "（停顿，请大家回答）提示——看 figma-mapping.md。")
    txt(s, 3.5, 2.95, 6.0, 1.7, "?", 104, RUST, bold=True, font=SERIF, anchor=MSO_ANCHOR.MIDDLE)
    spark(s, 7.85, 3.05, 0.5, color=CLAY, glint=CLAY_HI)   # sparkle accent — a question that sparks
    box(s, 4.85, 5.0, 3.6, 0.78, "figma-mapping.md", fill=CARD, fg=INK, line=LINE, size=18, font=MONO)
    txt(s, 0, 5.95, 13.333, 0.5,
        [[("Hint  ↑        ", RUST, True), ("Where does this workflow break as it scales?", INK2, False, SERIF, True)]],
        15, INK2, align=PP_ALIGN.CENTER, font=SANS)


def s12():
    s = slide("The Catch", "It doesn't scale — and the fix costs money",
              "More components → a bigger mapping → it eats context and drifts.", stage=4,
              notes="答案：figma-mapping.md 不 scale。组件越多，这个手维护的映射文件越大，会撑爆上下文窗口，"
                    "还容易和实际代码不同步。Figma 其实有更好的方案——Code Connect，映射和组件代码放一起、自动化，"
                    "但只有企业版才有。在 Professional 上，我们手写的 Soft Code Connect 是诚实的替代品。"
                    "所以结论很朴实：这套流程真能提升生产力，我们应该尽快用 AI 来管理 Figma，唯一的代价是钱——"
                    "要正经用官方 Code Connect，至少一个 Dev 席位，每月 14 英镑。"
                    "（停顿）这比一个下午反复问“你说的到底是哪个蓝”便宜多了。谢谢大家。")
    steps = [("figma-mapping.md", "small & tidy", CARD, INK, LINE),
             ("grows huge", "blows context · drifts", BRICKBG, BRICK, None),
             ("Code Connect", "Figma's real fix —\nEnterprise only", CARD, INK, LINE),
             ("£14 / month", "Dev seat", CLAY, WHITE, None)]
    w, h, gap = 2.62, 1.5, 0.36
    x = 1.04; y = 3.2
    for i, (head, body, fill, fg, ln) in enumerate(steps):
        sp = box(s, x, y, w, h, "", fill=fill, line=ln)
        _set(sp.text_frame, [[(head, fg, True)]] + [[(b, fg, False)] for b in body.split("\n")], 14, fg, space=3)
        if i < len(steps) - 1:
            arrow(s, x + w + 0.01, y + (h - 0.26) / 2, gap - 0.02, 0.26, fill=CLAY)
        x += w + gap
    txt(s, 1.04, 5.1, 11.4, 0.45,
        [[("On Pro, ", INK, False), ("“Soft Code Connect”", RUST, True), (" is the honest stand-in.", INK, False)]],
        14, INK, align=PP_ALIGN.LEFT, font=SANS)
    txt(s, 1.04, 5.68, 11.4, 0.45,
        "Cheaper than one afternoon of “which blue did you mean?”",
        13, INK2, italic=True, align=PP_ALIGN.LEFT, font=SERIF)


for fn in [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12]:
    fn()

out = __file__.rsplit("/", 1)[0] + "/story-deck.pptx"
prs.save(out)
print("wrote", out, "(%d slides)" % len(prs.slides._sldIdLst))
