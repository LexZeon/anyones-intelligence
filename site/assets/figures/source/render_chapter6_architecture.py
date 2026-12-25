"""Bilingual, editable conceptual diagrams for Chapter 6 (v1.1.0).

Covers:
- Figure 10: Concentrated probability vat vs. flowing river & U-shaped meaning-hash loop
- Figure 11: Dynamic meaning-fission ladder (P1-P4) & three-tier hardware mapping
- Figure 12: Internalized sensor-hormone pathfinding & subtraction from human to AI

Positions, line widths, and illustrative scores express proposed mechanisms and analogies,
not empirical measurements or validated model benchmarks.
"""

from __future__ import annotations

import json
import os
from pathlib import Path

os.environ.setdefault("MPLCONFIGDIR", "/tmp/mpl-anyones-intelligence")
if "DIAGRAM_CJK_FONT" not in os.environ and not Path("C:/Windows/Fonts/msyh.ttc").is_file():
    for _mac_font in ("/System/Library/Fonts/Hiragino Sans GB.ttc", "/System/Library/Fonts/STHeiti Medium.ttc"):
        if Path(_mac_font).is_file():
            os.environ["DIAGRAM_CJK_FONT"] = _mac_font
            os.environ.setdefault("DIAGRAM_CJK_BOLD_FONT", "/System/Library/Fonts/STHeiti Medium.ttc")
            break

from diagram_scene import Scene


BLUE = "#0072B2"
ORANGE = "#D55E00"
NEUTRAL = "#334155"
INK = "#17212B"
MUTED = "#5B6775"
LINE = "#CBD5E1"
PALE_BLUE = "#F2F8FC"
PALE_ORANGE = "#FFF6F0"
PALE_GRAY = "#F8FAFC"
WHITE = "#FFFFFF"
WIDTH = 1200


def _t(lang: str, zh: str, en: str) -> str:
    return zh if lang == "zh" else en


def _page(number: str, title: str, subtitle: str, height: int) -> Scene:
    scene = Scene(WIDTH, height, title=title)
    scene.rect(0, 0, WIDTH, height, fill=WHITE)
    scene.text(56, 28, f"FIGURE {number}", size=14, color=BLUE, weight="bold")
    scene.text(1144, 28, "ANYONE'S INTELLIGENCE", size=14, color=MUTED, anchor="end")
    scene.text(56, 58, title, size=27, color=INK, weight="bold", width=1088)
    scene.text(56, 102, subtitle, size=17, color=MUTED, width=1088)
    scene.poly([(56, 144), (1144, 144)], color=LINE, sw=1.2)
    return scene


def _footer(scene: Scene, height: int, text: str) -> None:
    scene.poly([(56, height - 70), (1144, height - 70)], color=LINE, sw=1)
    scene.text(56, height - 52, text, size=14, color=MUTED, width=1088)


def _card(
    scene: Scene,
    x: float,
    y: float,
    w: float,
    h: float,
    title: str,
    body: str = "",
    accent: str = NEUTRAL,
    fill: str = WHITE,
    title_size: float = 20,
    body_size: float = 16.5,
    kicker: str = "",
) -> None:
    scene.rect(x, y, w, h, fill=fill, stroke=LINE, sw=1.3, r=8)
    scene.rect(x, y + 12, 4.5, h - 24, fill=accent)
    cy = y + 16
    if kicker:
        scene.text(x + 22, cy, kicker, size=13, color=accent, weight="bold", width=w - 40)
        cy += 24
    scene.text(x + 22, cy, title, size=title_size, color=INK, weight="bold", width=w - 40)
    if body:
        title_lines = len(title.split("\n"))
        by = cy + title_lines * (title_size * 1.35) + 8
        scene.text(x + 22, by, body, size=body_size, color=MUTED, width=w - 40)


def _vat_vs_river_and_hash_graph(lang: str) -> tuple[str, Scene]:
    height = 1090
    scene = _page(
        "10",
        _t(
            lang,
            "概率浓缩坍缩 vs 活水冲刷与词—意思解耦环",
            "Recursive vat collapse vs. flowing river and meaning-hash loop",
        ),
        _t(
            lang,
            "想象类比与架构假说｜摒弃词与意思杂糅的静态权重缸，转向活水冲刷的稀疏意思图谱。",
            "Analogy & architecture hypothesis | From static dense weights to a self-scouring meaning-hash graph.",
        ),
        height,
    )

    # Top comparison panels
    scene.text(
        56,
        166,
        _t(lang, "A · 递归自我进化（RSI）的两种状态隐喻", "A · Two metaphors for recursive self-improvement (RSI)"),
        size=20,
        color=INK,
        weight="bold",
        width=1088,
    )

    _card(
        scene,
        56,
        206,
        524,
        228,
        _t(lang, "静态大水缸：概率浓缩导致杂质富集", "Static tensor vat: impurity concentration"),
        _t(
            lang,
            "• 词与意思杂糅于冻结稠密权重，仅靠统计概率拼词\n"
            "• 产出 1% 高度自洽、难以人工筛除的“完美小错误”\n"
            "• 反复浓缩路径腾空间再加水 → 杂质逐代放大至坍缩",
            "• Words and meanings fuse in frozen dense weights\n"
            "• Emits 1% self-consistent 'perfect minor errors'\n"
            "• Repeated distillation concentrates errors to collapse",
        ),
        accent=ORANGE,
        fill=PALE_ORANGE,
        kicker=_t(lang, "传统概率底座死穴", "PROBABILISTIC BOTTLENECK"),
    )

    _card(
        scene,
        620,
        206,
        524,
        228,
        _t(lang, "活水思维河流：交互冲刷与河底沉积", "Flowing river: scouring & sediment"),
        _t(
            lang,
            "• 持续进出交互，建模重点转向“水流冲刷法则本身”\n"
            "• 预测激素分与真实传感器反馈背离时，冲淡错误旧连线\n"
            "• 反复核验的因果联系沉入河底，表层生长语言与观点",
            "• Continuous I/O; design targets the flow law itself\n"
            "• Prediction-feedback mismatch scours faulty edges\n"
            "• Verified causal links settle; language grows on top",
        ),
        accent=BLUE,
        fill=PALE_BLUE,
        kicker=_t(lang, "本文假说方向", "PROPOSED FLOW PARADIGM"),
    )

    scene.poly([(56, 464), (1144, 464)], color=LINE, sw=1)
    scene.text(
        56,
        486,
        _t(
            lang,
            "B · 后语言（物理信号）与先语言（纯净意思哈希）的 U 型双向升降环",
            "B · U-shaped loop decoupling post-linguistic signals from pre-linguistic meaning hashes",
        ),
        size=20,
        color=INK,
        weight="bold",
        width=1088,
    )

    # Top layer inside B: Pre-linguistic pure meaning hash graph
    scene.rect(240, 534, 720, 206, fill=PALE_BLUE, stroke=BLUE, sw=1.8, r=10)
    scene.text(
        266,
        552,
        _t(lang, "先语言核心层（零稠密权重矩阵）", "PRE-LINGUISTIC CORE (NO DENSE WEIGHT MATRIX)"),
        size=13.5,
        color=BLUE,
        weight="bold",
        width=668,
    )
    _card(
        scene,
        266,
        584,
        320,
        134,
        _t(lang, "1. 单一意思哈希节点层", "1. Meaning-hash nodes"),
        _t(
            lang,
            "每个纯粹意思对应唯一 Hash ID\n支持无限新建节点学习新概念",
            "Unique Hash ID per distinct sense\nUnbounded creation of new nodes",
        ),
        accent=BLUE,
        fill=WHITE,
        title_size=17.5,
        body_size=14.5,
    )
    _card(
        scene,
        614,
        584,
        320,
        134,
        _t(lang, "2. 显式经验连线层", "2. Explicit relation edges"),
        _t(
            lang,
            "学新经验 = 画连线并标多维激素分\n单句仅激活少数节点，无组合爆炸",
            "Learning adds hormone-tagged edges\nSparse activation avoids explosion",
        ),
        accent=BLUE,
        fill=WHITE,
        title_size=17.5,
        body_size=14.5,
    )
    scene.poly([(586, 651), (614, 651)], color=BLUE, sw=2.6, arrow=True)

    # Bottom left & bottom right: Post-linguistic physical world signals
    _card(
        scene,
        56,
        808,
        460,
        172,
        _t(lang, "后语言输入（物理世界表层信号）", "Post-linguistic input (physical signals)"),
        _t(
            lang,
            "文字、语音特殊频段、面部表情、传感器信号\n（可经底层 0/1 动态金字塔逐层解包上浮）",
            "Text, audio frequency bands, expressions, sensors\n(Candidate 0/1 dynamic pyramid unpacks upward)",
        ),
        accent=NEUTRAL,
        fill=PALE_GRAY,
        title_size=18,
        body_size=15,
    )

    _card(
        scene,
        684,
        808,
        460,
        172,
        _t(lang, "后语言输出（语言表达或具身动作）", "Post-linguistic output (words or action)"),
        _t(
            lang,
            "胜出意思链逐层下沉组装为自然词句，\n或直接将具身动作绑定在意思节点上驱动执行",
            "Winning chain descends into surface phrasing,\nor drives actions bound to meaning nodes",
        ),
        accent=ORANGE,
        fill=PALE_ORANGE,
        title_size=18,
        body_size=15,
    )

    # U-loop arrows: Upward unpack (left) and downward verbalize/act (right)
    scene.poly([(160, 808), (160, 637), (240, 637)], color=BLUE, sw=3, arrow=True)
    scene.text(
        176,
        748,
        _t(lang, "↑ 解包上浮：拆出意思与激素", "↑ Unpack upward: hashes & hormones"),
        size=14,
        color=BLUE,
        weight="bold",
        width=330,
    )

    scene.poly([(960, 637), (1040, 637), (1040, 808)], color=ORANGE, sw=3, arrow=True)
    scene.text(
        1024,
        748,
        _t(lang, "逐层下沉：还原语言／动作 ↓", "Descend to words / motion ↓"),
        size=14,
        color=ORANGE,
        weight="bold",
        anchor="end",
        width=330,
    )

    # Environment feedback dashed return
    scene.poly([(684, 894), (516, 894)], color=NEUTRAL, sw=2.4, dash=True, arrow=True)
    scene.text(
        600,
        852,
        _t(lang, "真实环境与社会反馈\n（活水持续冲刷）", "World feedback\n(active scouring)"),
        size=14,
        color=NEUTRAL,
        anchor="middle",
        width=164,
    )

    _footer(
        scene,
        height,
        _t(
            lang,
            "概念架构示意 · 延续第 5.6–5.8 节升降曲线思想，将“共享词／词元”推进为“词与意思彻底解耦”的显式节点图。",
            "Conceptual architecture · Extends Sections 5.6–5.8 by decoupling surface words/tokens from explicit meaning-hash nodes.",
        ),
    )
    return "10_vat_vs_river_and_hash_graph", scene


def _fission_pyramid_and_hardware_tiers(lang: str) -> tuple[str, Scene]:
    height = 1080
    scene = _page(
        "11",
        _t(
            lang,
            "意思节点的动态裂变阶梯与三级硬件认知同构",
            "Dynamic meaning-fission ladder and three-tier hardware mapping",
        ),
        _t(
            lang,
            "本文假说｜破除人工预设绝对原子义原；以上下文记忆切片支撑节点拆合，并映射至异构硬件。",
            "Author's hypothesis | Experience-driven chunk fission backed by context slices across GPU, CPU, and Disk.",
        ),
        height,
    )

    scene.text(
        56,
        166,
        _t(lang, "左：由混沌整块到元逻辑的四级裂变／重组", "Left: Four-level fission & fusion ladder"),
        size=20,
        color=BLUE,
        weight="bold",
        width=524,
    )
    scene.text(
        620,
        166,
        _t(lang, "右：硬件 × 认知三级分工（零显存负担破黑箱）", "Right: Hardware-cognition three-tier division"),
        size=20,
        color=ORANGE,
        weight="bold",
        width=524,
    )

    levels = [
        (
            210,
            _t(lang, "P1 · 混沌整块层（只知痛爽，不知主次）", "P1 · Unanalyzed holophrase chunk"),
            _t(
                lang,
                "例：婴儿挨打并听见“你不能这么做”，整团信号\n打包为单个粗哈希节点，直接绑定高痛觉分保命",
                "E.g., infant hit while hearing 'Don't do that': whole\nsignal stored as one coarse hash tied to pain",
            ),
            ORANGE,
            PALE_ORANGE,
        ),
        (
            408,
            _t(lang, "P2 · 对比拆解层（反差碰撞，裂变零件）", "P2 · Contrastive fission into sub-nodes"),
            _t(
                lang,
                "与新经历（如被抱并听见“你真乖”→多巴胺）对比，\n向下切分剥离出「#你」与「#不能这么做」独立节点",
                "Contrasted with 'You're good' (+dopamine), coarse\nnode splits into '#you' and '#do-not-do-that'",
            ),
            BLUE,
            WHITE,
        ),
        (
            606,
            _t(lang, "P3 · 主次结构层（理清槽位，跨场景重组）", "P3 · Relational slots & recombination"),
            _t(
                lang,
                "区分施动者、动作与否定关系，支持自由聚变拼装\n未见过的新复合意思，无需人工预设固定原子表",
                "Separates agent, action, and negation slots;\nfreely recombines without a fixed sememe list",
            ),
            BLUE,
            WHITE,
        ),
        (
            804,
            _t(lang, "P4 · 底层元逻辑层（河底沉淀，可逆切分）", "P4 · Sedimented causal meta-logic"),
            _t(
                lang,
                "剥离具体场景沉淀通用因果律；遇新反例仍可继续\n向下切分，高频熟路则可向上封装为宏节点提速",
                "Distills abstract causal rules; remains splittable\non counterexamples or packable into macro-nodes",
            ),
            NEUTRAL,
            PALE_BLUE,
        ),
    ]

    for idx, (y, title, body, accent, fill) in enumerate(levels):
        _card(scene, 56, y, 524, 152, title, body, accent=accent, fill=fill, title_size=18.5, body_size=15.5)
        if idx < len(levels) - 1:
            scene.poly([(318, y + 152), (318, y + 198)], color=BLUE, sw=2.6, arrow=True)

    # Right side: Three hardware tiers
    tiers = [
        (
            210,
            _t(lang, "热区 1 · GPU + 显存 VRAM", "Tier 1 · GPU + VRAM (Fast intuitive core)"),
            _t(
                lang,
                "先语言快直觉并发寻路：\n"
                "• 仅驻留几字节纯数字 Hash ID 与激素边短向量\n"
                "• 绝不塞入文字释义，0 额外显存开销极速并行算分",
                "Pre-linguistic concurrent pathfinding:\n"
                "• Holds only compact numeric Hash IDs & hormone edges\n"
                "• Zero text in VRAM; fast parallel path scoring",
            ),
            ORANGE,
            PALE_ORANGE,
            212,
        ),
        (
            476,
            _t(lang, "热区 2 · CPU + 系统内存 RAM", "Tier 2 · CPU + System RAM (Logic workshop)"),
            _t(
                lang,
                "后语言慢逻辑归因与节点手术工坊：\n"
                "• 热缓存近期活跃哈希的「当时理解上下文记忆切片」\n"
                "• 执行因果归因，对比切片拆解粗哈希或重组新节点\n"
                "• 手术完成后将更新后的纯哈希拓扑同步回 VRAM",
                "Post-linguistic attribution & graph surgery:\n"
                "• Caches 'birth-context memory slices' of active hashes\n"
                "• Compares slices to split/merge nodes & trace causes\n"
                "• Syncs updated pure hash topology back to VRAM",
            ),
            BLUE,
            PALE_BLUE,
            238,
        ),
        (
            768,
            _t(lang, "冷区 3 · 硬盘 Disk（思维的 .dSYM 符号表）", "Tier 3 · Disk (Cold .dSYM genealogy archive)"),
            _t(
                lang,
                "终身绝对记忆冷库与离线破黑箱审计：\n"
                "• 新建哈希时强制归档原始情境切片与父节点来源\n"
                "• 平时 0 内存占用；需复盘时调入 RAM，或供人类离线\n"
                "  按寻路哈希序列一键反查为白话思考轨迹",
                "Lifelong raw slice store & black-box audit:\n"
                "• Logs original context snapshot & lineage at node birth\n"
                "• Zero runtime VRAM cost; loaded to RAM for refactoring\n"
                "  or queried offline to decode hash traces into words",
            ),
            NEUTRAL,
            PALE_GRAY,
            218,
        ),
    ]

    for x_tier, (y, title, body, accent, fill, h) in enumerate(tiers):
        _card(scene, 620, y, 524, h, title, body, accent=accent, fill=fill, title_size=19, body_size=15.5)

    # Bidirectional sync arrows between VRAM <-> RAM <-> Disk
    scene.poly([(805, 422), (805, 476)], color=BLUE, sw=2.6, arrow=True)
    scene.poly([(955, 476), (955, 422)], color=ORANGE, sw=2.6, arrow=True)
    scene.text(880, 439, _t(lang, "拓扑同步", "Topology sync"), size=14, color=INK, anchor="middle", width=136)

    scene.poly([(805, 714), (805, 768)], color=NEUTRAL, sw=2.4, arrow=True)
    scene.poly([(955, 768), (955, 714)], color=BLUE, sw=2.4, dash=True, arrow=True)
    scene.text(880, 731, _t(lang, "归档／调取切片", "Archive / recall"), size=14, color=INK, anchor="middle", width=136)

    # Cross-link arrow from CPU/RAM workshop to P1->P4 fission ladder
    scene.poly([(620, 595), (580, 595)], color=BLUE, sw=2.6, dash=True, arrow=True)

    _footer(
        scene,
        height,
        _t(
            lang,
            "概念示意 · 右侧硬件分工与第二章“理性的虚拟机（CPU 归因拆合）运行在感性的系统（GPU 激素快寻路）上”形成工程呼应。",
            "Conceptual mapping · Echoes Chapter 2's 'rational VM (CPU refactoring) on an emotional host OS (GPU hormone flow)'.",
        ),
    )
    return "11_fission_pyramid_and_hardware_tiers", scene


def _hormone_pathfinding_and_subtraction(lang: str) -> tuple[str, Scene]:
    height = 1090
    scene = _page(
        "12",
        _t(
            lang,
            "内化传感器激素寻路与“在人之上做减法”",
            "Hormone-modulated pathfinding and subtraction from human to AI",
        ),
        _t(
            lang,
            "本文假说｜以多维激素状态表取代单一温度随机抽卡；从 0 意思婴儿起步，先模拟人再删减为任务型 AI。",
            "Author's hypothesis | State-driven hormone scoring over temperature sampling; infant start and affective subtraction.",
        ),
        height,
    )

    scene.text(
        56,
        166,
        _t(
            lang,
            "A · 内化感受传感器与并发寻路计分（以“烧红的铁块”与状态调制为例）",
            "A · Internalized sensor-butler & concurrent path scoring ('glowing red iron' illustration)",
        ),
        size=20,
        color=INK,
        weight="bold",
        width=1088,
    )

    _card(
        scene,
        56,
        208,
        320,
        234,
        _t(lang, "内化传感器管家", "Internalized sensor-butler"),
        _t(
            lang,
            "非脑外硬编码拦截脚本，\n而是底层生命感受机能：\n"
            "• 触觉／痛觉 → 去甲肾上腺素\n"
            "• 奖赏／喜爱 → 多巴胺\n"
            "• 话语冲击 → 冷静／委屈／愤怒\n"
            "实时维护流动的「多维激素表」",
            "Not an external hardcoded script,\nbut an intrinsic bodily sensor:\n"
            "• Pain/alert → norepinephrine\n"
            "• Reward/liking → dopamine\n"
            "• Social tone → calm/hurt/anger\n"
            "Updates live multi-hormone table",
        ),
        accent=ORANGE,
        fill=PALE_ORANGE,
        title_size=19,
        body_size=15.5,
    )

    # Concurrent candidate chains in middle-right
    scene.rect(416, 208, 728, 234, fill=PALE_GRAY, stroke=LINE, sw=1.3, r=9)
    scene.text(
        440,
        224,
        _t(
            lang,
            "激活节点「#烧红铁块」后并发扩散寻路（数值仅作机制示意，非实测生理常量）",
            "Concurrent paths from '#glowing-iron' (illustrative scores, not empirical constants)",
        ),
        size=14,
        color=NEUTRAL,
        weight="bold",
        width=680,
    )

    _card(
        scene,
        440,
        260,
        680,
        74,
        _t(lang, "候选链 1：#红光 → #可爱喜爱 → #伸手触碰", "Path 1: #red-glow → #cute-liking → #reach-and-touch"),
        _t(lang, "初见时的喜爱连线（示意：多巴胺边分量 +2）", "Initial curiosity link (illustrative dopamine edge +2)"),
        accent=BLUE,
        fill=WHITE,
        title_size=16.5,
        body_size=14.5,
    )

    _card(
        scene,
        440,
        350,
        680,
        76,
        _t(lang, "候选链 2：#烧红铁块 → #烫伤剧痛 → #缩手避险  [胜出下沉]", "Path 2: #glowing-iron → #severe-burn → #withdraw [Selected]"),
        _t(lang, "触碰被烫后传感器新写痛觉边（示意：痛觉警觉 +90 >> +2，逻辑必然避险）", "Sensor-written burn edge (+90 pain alert >> +2; deterministic state-driven choice)"),
        accent=ORANGE,
        fill=WHITE,
        title_size=16.5,
        body_size=14.5,
    )

    scene.poly([(376, 325), (416, 325)], color=ORANGE, sw=3, arrow=True)

    # State-determinism banner
    scene.rect(56, 458, 1088, 72, fill=WHITE, stroke=BLUE, sw=1.3, r=8)
    scene.text(
        600,
        471,
        _t(
            lang,
            "状态决定论：摒弃单一 Temperature 随机掷骰子；给定当下激素表走哪条链是函数计分必然结果，\n但激素表本身每刻都在随内外部交互而持续流动。",
            "State determinism: replaces single-parameter Temperature sampling; given the live hormone table,\npath selection is functional, while the hormone state itself flows continuously with interaction.",
        ),
        size=14.5,
        color=INK,
        anchor="middle",
        width=1040,
    )

    scene.poly([(56, 554), (1144, 554)], color=LINE, sw=1)
    scene.text(
        56,
        576,
        _t(
            lang,
            "B · 从「0 意思婴儿冷启动」到「先模拟完整的人，再做减法删减成任务型 AI」",
            "B · From 'zero-meaning infant start' to 'simulate human first, then subtract into task AI'",
        ),
        size=19,
        color=INK,
        weight="bold",
        width=1088,
    )

    stages = [
        (
            56,
            _t(lang, "阶段 1 · 冷启动起点", "STAGE 1 · COLD START"),
            _t(lang, "0 意思婴儿状态\n（零海量预训练）", "Zero-meaning infant\n(no mass pretraining)"),
            _t(
                lang,
                "开机 0 个意思哈希节点；\n底层仅具先天 foundation\n激素传感器，靠环境与对话\n反馈归因从零建点连线。",
                "Starts with 0 meaning nodes;\nonly innate foundation hormone\nsensors, growing nodes & edges\nbottom-up from feedback.",
            ),
            NEUTRAL,
            WHITE,
        ),
        (
            440,
            _t(lang, "阶段 2 · 完整激素区间", "STAGE 2 · FULL AFFECT RANGE"),
            _t(lang, "模拟真人的思考与共情\n（含情绪理解偏差）", "Human-like cognition\n(with affective bias)"),
            _t(
                lang,
                "不同激素基线对应不同性格；\n开心与伤心时解读同一事激活\n不同通道。首版语言原型拟切入\n深度共情伴侣对话验证理解对齐。",
                "Hormone baselines shape traits;\nmood shifts active interpretation\npaths. First text MVP targets\nempathic companion dialogue.",
            ),
            BLUE,
            PALE_BLUE,
        ),
        (
            824,
            _t(lang, "阶段 3 · 在人之上做减法", "STAGE 3 · SUBTRACTION"),
            _t(lang, "删减特定情绪激素\n转化为冷静任务型 AI", "Subtract affective weights\ninto calm task-oriented AI"),
            _t(
                lang,
                "AI 不是在人之上堆黑箱，而是\n在人之上做减法：同一套认知\n图谱，调低或归零“愤怒／上头”\n等激素权重即成高效任务 Agent。",
                "AI subtracts from human cognition\nrather than piling black boxes:\nzeroing 'anger/tilt' weights turns\nthe same graph into a calm Agent.",
            ),
            ORANGE,
            PALE_ORANGE,
        ),
    ]

    for x, kicker, title, body, accent, fill in stages:
        _card(
            scene,
            x,
            620,
            320,
            290,
            title,
            body,
            accent=accent,
            fill=fill,
            title_size=18,
            body_size=15,
            kicker=kicker,
        )

    scene.poly([(376, 765), (440, 765)], color=BLUE, sw=3, arrow=True)
    scene.poly([(760, 765), (824, 765)], color=ORANGE, sw=3, arrow=True)
    scene.text(800, 725, _t(lang, "激素减法", "Subtract"), size=14, color=ORANGE, anchor="end", weight="bold")

    scene.rect(56, 928, 1088, 72, fill=PALE_GRAY, stroke=LINE, sw=1, r=7)
    scene.text(
        80,
        941,
        _t(
            lang,
            "当前阶段重点与待解难点：训练语料与日常交互皆处后语言层，如何在不依赖传统黑箱预训练的前提下，\n将复杂的自然语言输入可靠解包上浮为意思哈希与激素分值。",
            "Open engineering challenge: reliably unpacking post-linguistic natural language into pre-linguistic\nmeaning hashes and hormone scores without falling back on black-box pretraining.",
        ),
        size=14,
        color=MUTED,
        width=1040,
    )

    _footer(
        scene,
        height,
        _t(
            lang,
            "概念示意 · 回应第 5.9 与 5.12 节关于婴儿起点、生理状态作用方式及理解偏差的讨论；尚未包含原型实测数据。",
            "Conceptual diagram · Addresses Sections 5.9 and 5.12 on infant origins, state modulation, and interpretive bias; no empirical results yet.",
        ),
    )
    return "12_hormone_pathfinding_and_subtraction", scene


def build(lang: str) -> list[tuple[str, Scene]]:
    """Return Chapter 6 editable scenes without writing output files."""
    if lang not in ("zh", "en"):
        raise ValueError("lang must be 'zh' or 'en'")
    return [
        _vat_vs_river_and_hash_graph(lang),
        _fission_pyramid_and_hardware_tiers(lang),
        _hormone_pathfinding_and_subtraction(lang),
    ]


def export_chapter6_only() -> None:
    """Export only Figures 10-12 and refresh manifest.json while keeping Figures 01-09 untouched."""
    out = Path(__file__).resolve().parent.parent
    manifest_path = out / "source" / "manifest.json"
    existing = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.exists() else []
    new_names = {
        "10_vat_vs_river_and_hash_graph",
        "11_fission_pyramid_and_hardware_tiers",
        "12_hormone_pathfinding_and_subtraction",
    }
    kept_zh = [m for m in existing if m["language"] == "zh" and m["name"] not in new_names]
    kept_en = [m for m in existing if m["language"] == "en" and m["name"] not in new_names]
    added = {"zh": [], "en": []}

    overflows = []
    for lang in ("zh", "en"):
        folder = out if lang == "zh" else out / "en"
        folder.mkdir(parents=True, exist_ok=True)
        for name, scene in build(lang):
            for idx, item in enumerate(scene.items):
                if item.get("overflow"):
                    overflows.append((lang, name, idx, item["text"], item["measured_width"], item["width"]))
            scene.save(folder / name)
            added[lang].append(
                {
                    "language": lang,
                    "name": name,
                    "width": scene.width,
                    "height": scene.height,
                    "elements": len(scene.items),
                }
            )

    if overflows:
        raise SystemExit(f"Text overflow detected in figures: {overflows}")

    merged = kept_zh + added["zh"] + kept_en + added["en"]
    manifest_path.write_text(json.dumps(merged, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"exported": len(added["zh"]) + len(added["en"]), "total_manifest": len(merged)}))


if __name__ == "__main__":
    export_chapter6_only()
