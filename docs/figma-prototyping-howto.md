# Figma 交互动画速查 — Prototype & Present

为什么你"只看到静态设计、做不出动画":Figma 把工作分成三层,动画在后两层。

| 层 | 在哪 | 作用 |
| --- | --- | --- |
| **Design(设计)** | 右侧面板 `Design` 标签 | 画静态界面 —— 你之前看到的就是这层 |
| **Prototype(原型)** | 右侧面板 `Prototype` 标签 | 连交互(触发器 + 动作 + 动画) |
| **Present(演示 ▶)** | 右上角播放键 | 真正"跑"动画的地方 |

**动画永远在 Present 模式里播,画布上看不到。** 这是第一个关键。

---

## A. 先播我连好的(30 秒)

1. 打开 Figma 文件 → `Components` 页,找最右下角的 **「▶ Try it」** 帧。
2. 选中它 → 右上角点 **▶ Present**(快捷键 Mac `Cmd+Alt+Enter` / Win `Ctrl+Alt+Enter`)。
3. 在弹出的演示窗里:**悬停按钮**(角变挺+抬升)、**按住**(变软下沉);**点 ChoiceCard**(浮现圆点);**点 Input**(青色聚焦边框)。

> 注意:要 Present **放了实例的帧**(Try it 帧),不是 Present 那几排"状态格子"(那是组件的源变体,定格用的)。

---

## B. 自己做一个"交互组件"(hover/press 变体动画)

这就是按钮/选项卡那种"状态随触摸变化"的动画。前提:有一个**带多个状态变体的组件集**(如 `State=Default / Hover / Pressed`)。

1. 选中组件集里的 **Default 变体**(单个那个,不是整组)。
2. 右侧切到 **`Prototype`** 标签。
3. 鼠标移到该变体上,边缘出现一个**蓝色小圆点(+)**;从它**拖一条线**到 **Hover 变体**。
4. 松手弹出交互设置:
   - **Trigger(触发)** = `While hovering`(悬停时)
   - **Action(动作)** = `Change to` → `Hover`
   - **Animation(动画)** = `Smart Animate`,时长 `180ms`,缓动 `Ease out`
5. 再连一条:Default → **Pressed**,Trigger 选 `While pressing`(按住时)。
6. **放一个实例**:把组件拖到任意画布(得到 instance)→ 选中 → **Present** → 悬停/按住,就会动。

做完后实例在 Present 里就会 Smart Animate。这套就叫 **Interactive Components(交互组件)**。

---

## C. 头号坑:Smart Animate 要"同名图层"才会补间

Smart Animate 的原理是:在两个变体(或两帧)之间,**找名字相同的图层**,把它们的位置/大小/颜色/圆角/透明度**补间**过去。

- 如果两个变体里对应图层**同名**(都叫 `Label`、`Ring`、`Field`)→ 平滑变形(我那几个就是这么命名的,所以会"呼吸")。
- 如果**名字不一样** → Figma 找不到对应,只能**整体淡入淡出**,看着就"没动画/很生硬"。

**这通常就是"我做不出动画"的真正原因。** 检查两个状态里的图层名是否一致。

其他常见坑:
- 在 **Design 标签**里连不了交互 —— 必须切到 **Prototype 标签**。
- 想看动画却在**画布**上看 —— 必须 **Present**。
- 触发器选错:状态变化用 `While hovering` / `While pressing`(会自动回弹);`On click` 是点一下切过去不回弹。

---

## D. 顺带:屏幕之间的跳转动画(Calculator → Loan Purpose)

1. 选中某个按钮/实例(如 Continue)。
2. `Prototype` 标签 → 从它拖线到**目标屏幕的 Frame**。
3. Trigger = `On click`;Action = `Navigate to` → 目标;Animation 可选 `Smart Animate` 或 `Move in`。
4. 选起始屏 → Present → 点按钮就跳转。

---

## E. 这套动画 = 给代码的"动效规格"

Figma 的 Smart Animate 是**近似 + 意图**(它补间圆角/平滑度/位置,但跑不了 CSS `corner-shape: superellipse()` 的精确指数曲线,也不循环 Loading 转圈)。它的价值是把**时长(180ms)、缓动(ease-out)、各状态长相**定下来,代码再用 CSS 过渡精确实现 —— 然后用 `docs/prompt-claude/15-verify-fidelity.md` 逐态对照验证。
