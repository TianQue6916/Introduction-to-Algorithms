# -*- coding: utf-8 -*-
"""gen_snippet.py — 生成 insert_snippet.md：两张图 base64 内嵌 + 可反驳图注。

重跑：python gen_snippet.py
输入：同目录 fig1_static.png / fig2_anim.gif
输出：%TEMP%/fig_dp_coord/insert_snippet.md（再由 shell cp 回仓库目录）
"""
import base64
import os
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
TMP = os.path.join(tempfile.gettempdir(), "fig_dp_coord")


def b64(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode("ascii")


png_b64 = b64(os.path.join(HERE, "fig1_static.png"))
gif_b64 = b64(os.path.join(HERE, "fig2_anim.gif"))

CAP1 = (
    "> **图注 · 视角 A（现在越界多少）**：$n=1000$、$T=10^{6}$、$V=1000$ 时，"
    "总时间 $\\lvert X \\rvert \\times \\text{branching}$ 把 9 个问题摊在同一张双对数图上。"
    "Subset Sum 的 $10^{9}$ 个 state（状态）落在 $10^{6}$ 等时间线上方 $10^{3}$ 倍，"
    "其状态数相对 20 位输入是 $2^{20}/20 \\approx 5\\times10^{4}$ 倍；"
    "Fibonacci 的 $10^{3}$ 个 state 落在 $10^{3}$ 线上，却是其 10 位输入的 $10^{2}$ 倍——"
    "两者都沿「数值」而非「位数」增长，越界倍数是 $T/\\log_2 T$ 量级"
    "（$T=10^{6}$ 时约 $5\\times10^{4}$）。条形的红/蓝与斜纹分别标出 "
    "pseudopolynomial（伪多项式）与 polynomial（多项式）。"
)

CAP2 = (
    "> **图注 · 视角 B（从哪开始越界）**：横轴 $w=\\log_2 T$（输入位数）从 10 扫到 30。"
    "Subset Sum 的 state/bit 比值从 $1.0\\times10^{2}$ 升到 $3.6\\times10^{7}$，"
    "Euclid gcd 恒为 $1$（贴着临界线，真 polynomial（多项式）），"
    "Fibonacci 在 $n=2^{20}$ 固定时恒为 $n/\\log_2 n \\approx 5\\times10^{4}$。"
    "**比值曲线斜率为正即 pseudopolynomial（伪多项式），持平即 polynomial（多项式）；"
    "临界线在 $1$，跨过它的 w 就是该问题失去多项式性的起点。**"
    "右面板是同一时刻 states 与 bits 的绝对值对照，两者相差的数量级就是越界倍数。"
)

lines = [
    "### 图 1 · 现在越界多少（视角 A：|X| 与 branching 的双对数图）",
    "",
    "![图 1 · 9 个问题的 state 数与 branching，等时间线 |X|·branching = const]"
    "(data:image/png;base64," + png_b64 + ")",
    "",
    CAP1,
    "",
    "### 图 2 · 从哪开始越界（视角 B：w = log₂ T 扫描 10 → 30）",
    "",
    "![图 2 · state/bit 比值随输入位数 w 的走向，左侧曲线 + 右侧当期 states/bits 条形]"
    "(data:image/gif;base64," + gif_b64 + ")",
    "",
    CAP2,
    "",
]

out = os.path.join(TMP, "insert_snippet.md")
with open(out, "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(lines))

data = open(out, "rb").read()
print("snippet", out, "lines", len(lines), "bytes", len(data))
print("png_b64", len(png_b64), "gif_b64", len(gif_b64))
