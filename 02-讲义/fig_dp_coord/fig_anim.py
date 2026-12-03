# -*- coding: utf-8 -*-
"""fig_anim.py — 图 2：从哪开始越界（单画布双面板联动动图）

横轴 w = log2(T)：输入位数，t 从 10 扫到 30。
左：三条比值曲线（state / bit）+ 当前 w 竖线；右：当期 states 与 bits 条形对照。
一个 render(t) 驱动两个面板。
重跑：python fig_anim.py
输出：fig2_anim.gif
"""
import os
import shutil
import subprocess
import tempfile
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
TMP = os.path.join(tempfile.gettempdir(), "fig_dp_coord")
FR = os.path.join(TMP, "frames")
os.makedirs(FR, exist_ok=True)
for f in os.listdir(FR):
    os.remove(os.path.join(FR, f))

plt.rcParams["font.family"] = ["Microsoft YaHei"]
plt.rcParams["axes.unicode_minus"] = False

RED = "#D55E00"
BLUE = "#0072B2"
ORANGE = "#E69F00"
GREY = "#7f7f7f"
LIGHT = "#cfcfcf"

N_SUB = 1000
FIB_N = 2 ** 20
FIB_BITS = 20
FIB_RATIO = FIB_N / FIB_BITS

NFRAMES = 41
W0, W1 = 10.0, 30.0


def render(t):
    """唯一的变量 w = 输入位数；两个面板都由它派生。"""
    w = float(t)
    sub_states = N_SUB * (2.0 ** w)
    sub_bits = (N_SUB + 1) * w
    return {
        "w": w,
        "sub_states": sub_states,
        "sub_bits": sub_bits,
        "sub_ratio": sub_states / sub_bits,
        "euc_states": w,
        "euc_bits": w,
        "euc_ratio": 1.0,
        "fib_states": float(FIB_N),
        "fib_bits": float(FIB_BITS),
        "fib_ratio": FIB_RATIO,
    }


def fmt(v):
    if v < 10:
        return f"{v:.1f}"
    e = int(np.floor(np.log10(v)))
    mant = v / 10 ** e
    if abs(mant - round(mant)) < 1e-6:
        return rf"${int(round(mant))}\times10^{{{e}}}$"
    return rf"${mant:.2g}\times10^{{{e}}}$"


grid = np.linspace(W0, W1, 300)
sub_curve = N_SUB * 2.0 ** grid / ((N_SUB + 1) * grid)

fig = plt.figure(figsize=(16, 9), dpi=100)
ax1 = fig.add_axes([0.062, 0.105, 0.395, 0.74])
ax2 = fig.add_axes([0.565, 0.105, 0.405, 0.74])

ws = np.linspace(W0, W1, NFRAMES)
for i, w in enumerate(ws):
    r = render(w)
    ax1.cla()
    ax2.cla()

    # ---------- 左面板：比值曲线 ----------
    ax1.set_yscale("log")
    ax1.set_xlim(W0, W1)
    ax1.set_ylim(0.5, 3e8)
    ax1.set_xticks([10, 15, 20, 25, 30])
    ax1.grid(True, which="major", color="#ececec", lw=0.8)
    ax1.set_axisbelow(True)

    ax1.axhline(1.0, color=GREY, lw=1.6, ls=(0, (3, 2)), zorder=2,
                label="比值 = 1（临界线）")
    ax1.plot(grid, sub_curve, color=RED, lw=2.8, zorder=4,
             label="Subset Sum（子集和）：斜率 > 0")
    ax1.plot(grid, np.full_like(grid, 1.0), color=BLUE, lw=4.0, zorder=5,
             label="Euclid gcd（欧几里得）：恒 = 1")
    ax1.plot(grid, np.full_like(grid, FIB_RATIO), color=ORANGE, lw=2.8,
             ls="-.", zorder=4,
             label=r"Fibonacci（斐波那契，$n = 2^{20}$）：恒 ≈ 5×10⁴")
    ax1.axvline(w, color="black", lw=1.1, alpha=0.55, zorder=6)

    ax1.plot([w], [r["sub_ratio"]], "o", color=RED, ms=9, mec="black", zorder=7)
    ax1.plot([w], [1.0], "o", color=BLUE, ms=9, mec="black", zorder=7)
    ax1.plot([w], [FIB_RATIO], "o", color=ORANGE, ms=9, mec="black", zorder=7)

    side = -1.0 if w > 24 else 1.0
    ha = "right" if w > 24 else "left"
    ax1.annotate(fmt(r["sub_ratio"]), xy=(w, r["sub_ratio"]), xytext=(8 * side, 9),
                 textcoords="offset points", fontsize=11, color=RED,
                 ha=ha, va="bottom", zorder=8)
    ax1.annotate("1", xy=(w, 1.0), xytext=(8 * side, -13), textcoords="offset points",
                 fontsize=11, color=BLUE, ha=ha, va="top", zorder=8)
    ax1.annotate("5.2×10⁴", xy=(w, FIB_RATIO), xytext=(8 * side, -13),
                 textcoords="offset points", fontsize=11, color=ORANGE,
                 ha=ha, va="top", zorder=8)

    ax1.text(0.985, 0.30, f"w = {w:.1f}，T = 2^{w:.0f}", transform=ax1.transAxes,
             ha="right", va="bottom", fontsize=13, color="#222",
             bbox=dict(boxstyle="round,pad=0.35", fc="white", ec="#dddddd"))

    ax1.set_xlabel("w = log₂ T：输入位数", fontsize=12.5)
    ax1.set_ylabel("比值 state / bit（对数轴）", fontsize=12.5)
    ax1.set_title("视角 A：比值随 w 的走向（斜率为正 = pseudopolynomial（伪多项式））",
                  fontsize=12.5, pad=10)
    ax1.legend(loc="upper left", fontsize=10.5, framealpha=0.92)

    # ---------- 右面板：当期 states 与 bits ----------
    items = [
        ("Subset Sum · states", r["sub_states"], RED),
        ("Subset Sum · bits", r["sub_bits"], LIGHT),
        ("Euclid gcd · states", r["euc_states"], BLUE),
        ("Euclid gcd · bits", r["euc_bits"], LIGHT),
        ("Fibonacci · states", r["fib_states"], ORANGE),
        ("Fibonacci · bits", r["fib_bits"], LIGHT),
    ]
    yy = np.arange(len(items))
    ax2.set_xscale("log")
    ax2.set_xlim(1, 1e13)
    ax2.barh(yy, [v - 1 for _, v, _ in items], left=1,
             color=[c for _, _, c in items], height=0.6,
             edgecolor="black", linewidth=0.6, zorder=3)
    ax2.set_yticks(yy)
    ax2.set_yticklabels([n for n, _, _ in items], fontsize=11)
    ax2.set_ylim(len(items) - 0.4, -0.7)
    for k, (_, v, _) in enumerate(items):
        ax2.text(v * 1.25, k, fmt(v), va="center", fontsize=10.5, zorder=6)
    ax2.grid(True, axis="x", which="major", color="#ececec", lw=0.8)
    ax2.set_axisbelow(True)
    ax2.set_xlabel("数量（对数轴）", fontsize=12.5)
    ax2.set_title("视角 B：当期 states 与 bits 的绝对值对照", fontsize=12.5, pad=10)

    fig.suptitle("图 2 · 从哪开始越界：比值 state/bit 随输入位数 w 的走向（w = log₂ T）",
                 fontsize=15.5, y=0.965)

    fig.savefig(os.path.join(FR, f"f{i:03d}.png"), facecolor="white")
    if i % 10 == 0:
        print("frame", i)

plt.close(fig)

FF = r"D:\Octave-11.3.0\mingw64\bin\ffmpeg.exe"
gif_tmp = os.path.join(TMP, "fig2_anim.gif")
subprocess.run([
    FF, "-y", "-framerate", "10",
    "-i", os.path.join(FR, "f%03d.png"),
    "-vf", "scale=1200:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=200[p];[b][p]paletteuse",
    gif_tmp,
], check=True)
print("gif saved", gif_tmp, os.path.getsize(gif_tmp))
try:
    shutil.copyfile(gif_tmp, os.path.join(HERE, "fig2_anim.gif"))
    print("copied to repo")
except Exception as exc:
    print("copy to repo failed (use bash cp):", exc)
