# -*- coding: utf-8 -*-
"""fig_static.py — 图 1：现在越界多少（静态总图，双面板）

规模: n=1000, T=10^6, V=1000, k=V-1, m=n
重跑: python fig_static.py
输出: fig1_static.png（左 = |X| vs branching 双对数 + 等时间线；右 = 总时间条形图）
"""
import os
import tempfile
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
# 本机 dsh shell 写仓库目录受 Low IL 限制，Python 统一先写 %TEMP%，再尝试拷回
TMP_OUT = os.path.join(tempfile.gettempdir(), "fig_dp_coord")
PARTS = os.path.join(TMP_OUT, "_parts")
os.makedirs(PARTS, exist_ok=True)

plt.rcParams["font.family"] = ["Microsoft YaHei"]
plt.rcParams["axes.unicode_minus"] = False

BLUE = "#0072B2"
RED = "#D55E00"
GREY = "#909090"

n, T, V, k, m = 1000, 10 ** 6, 1000, 999, 1000

# label, |X|, branching, pseudo, offset(pt), ha, size
PTS = [
    ("Fibonacci", n, 1, True, (14, 16), "left", 270),
    ("Subset Sum", n * (T + 1), 1, True, (14, 32), "left", 230),
    ("Floyd–Warshall", V ** 3, 1, False, (16, -14), "left", 320),
    ("LCS / Alternating\nCoin Game", n * m, 1, False, (18, 10), "left", 175),
    ("Bellman–Ford", V * k, 4, False, (14, 14), "left", 175),
    ("Rod Cutting / LIS", n + 1, n, False, (16, 4), "left", 175),
    ("Arithmetic\nParenthesization", n * m, n, False, (16, 6), "left", 175),
]

XL = (4e2, 4e9)
YL = (0.4, 4e3)


def sci(v):
    if v < 1e4:
        return f"{v:.0f}"
    e = int(np.floor(np.log10(v)))
    mant = v / 10 ** e
    if abs(mant - round(mant)) < 1e-7:
        return rf"${int(round(mant))}\times10^{{{e}}}$"
    return rf"${mant:.7g}\times10^{{{e}}}$"


# ---------------- 左面板 ----------------
fig1 = plt.figure(figsize=(8.4, 7.6), dpi=160)
ax = fig1.add_subplot(111)
ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xlim(*XL)
ax.set_ylim(*YL)
ax.grid(True, which="major", color="#e8e8e8", lw=0.8)
ax.set_axisbelow(True)

xs = np.logspace(np.log10(XL[0]), np.log10(XL[1]), 500)
for C, lab, lw, ls, tax, tay in [
    (1e3, r"$10^{3}$ 步", 1.2, (0, (4, 3)), 7.0e2, 2.05),
    (1e6, r"$10^{6}$ 步 = T", 2.6, "-", 5.0e4, 26),
    (1e9, r"$10^{9}$ 步", 1.2, (0, (4, 3)), 3.2e8, 4.36),
]:
    ax.plot(xs, C / xs, color=GREY, lw=lw, ls=ls, zorder=1)
    ax.text(tax, tay, lab, fontsize=10.5, color="#5f5f5f", ha="left", va="bottom")

for lab, x, y, ps, off, ha, sz in PTS:
    if ps:
        ax.scatter([x], [y], s=sz, marker="o", c=RED, edgecolors="black",
                   linewidths=1.4, zorder=5)
    else:
        ax.scatter([x], [y], s=sz, marker="s", facecolors="none",
                   edgecolors=BLUE, linewidths=2.2, zorder=6)
    ax.annotate(lab, xy=(x, y), xytext=off, textcoords="offset points",
                fontsize=11.5, color=RED if ps else BLUE, ha=ha,
                va="bottom" if off[1] >= 0 else "top", zorder=6)

ax.annotate(r"越界 $\times$100（10 位输入）", xy=(n, 1), xytext=(14, 3),
            textcoords="offset points", fontsize=9.5, color="#8a4b00",
            ha="left", va="bottom", zorder=7)
ax.annotate(r"越界 $5\times10^{4}$（20 位输入）", xy=(n * (T + 1), 1), xytext=(14, 2),
            textcoords="offset points", fontsize=9.5, color="#8a4b00",
            ha="left", va="bottom", zorder=7)

ax.set_xticks([1e3, 1e5, 1e7, 1e9])
ax.set_xticklabels([r"$10^{3}$", r"$10^{5}$", r"$10^{7}$", r"$10^{9}$"], fontsize=11.5)
ax.set_yticks([1, 10, 100, 1000])
ax.set_yticklabels(["1", "10", r"$10^{2}$", r"$10^{3}$"], fontsize=11.5)
ax.set_xlabel("|X|：state（状态）数 —— 对数轴", fontsize=12.5)
ax.set_ylabel("branching（分支数）—— 对数轴", fontsize=12.5)
ax.set_title("视角 A：state 数 × branching = 总时间（等时间线 |X|·branching = const）",
             fontsize=12.5, pad=10)

# ---------------- 右面板 ----------------
rows = [
    ("Arithmetic Parenthesization（算术括号化）", n * m * n, False),
    ("Floyd–Warshall", V ** 3, False),
    ("Subset Sum（子集和）", n * (T + 1), True),
    ("Bellman–Ford", V * k * 4, False),
    ("Rod Cutting（切杆）", (n + 1) * n, False),
    ("LIS（最长递增子序列）", n * n, False),
    ("LCS（最长公共子序列）", n * m, False),
    ("Alternating Coin Game（交替取硬币）", n * m, False),
    ("Fibonacci（斐波那契）", n, True),
]
labels = [r[0] for r in rows]
vals = [r[1] for r in rows]
cols = [RED if r[2] else BLUE for r in rows]

fig2 = plt.figure(figsize=(9.4, 7.6), dpi=160)
ax2 = fig2.add_subplot(111)
ax2.set_xscale("log")
ypos = np.arange(len(rows))
hatches = ["//" if r[2] else "" for r in rows]
ax2.barh(ypos, vals, color=cols, height=0.62, edgecolor="black",
         linewidth=0.7, hatch=hatches, zorder=3)
ax2.set_yticks(ypos)
ax2.set_yticklabels(labels, fontsize=11)
ax2.set_ylim(len(rows) - 0.35, -1.05)
ax2.set_xlim(1e2, 6e10)
for i, v in enumerate(vals):
    ax2.text(v * 1.16, i, sci(v), va="center", ha="left", fontsize=10.5,
             color="#1a1a1a", zorder=6)
ax2.axvline(T, color="black", ls=(0, (5, 3)), lw=1.8, zorder=4)
ax2.text(T * 1.07, len(rows) - 0.75, r"$T = 10^{6}$ 步（1 s 预算）", fontsize=10.5, va="center")
ax2.set_xticks([1e2, 1e4, 1e6, 1e8, 1e10])
ax2.set_xticklabels([r"$10^{2}$", r"$10^{4}$", r"$10^{6}$", r"$10^{8}$", r"$10^{10}$"], fontsize=11.5)
ax2.set_xlabel("总时间 = |X| × branching（步，对数轴）", fontsize=12.5)
ax2.set_title("视角 B：同一批问题的总时间（pseudo（伪多项式）红 / poly（多项式）蓝）",
              fontsize=12.5, pad=10)
ax2.grid(True, axis="x", which="major", color="#e8e8e8", lw=0.8)
ax2.set_axisbelow(True)

fig1.savefig(os.path.join(PARTS, "left.png"), bbox_inches="tight", facecolor="white")
fig2.savefig(os.path.join(PARTS, "right.png"), bbox_inches="tight", facecolor="white")
plt.close("all")


def trim(img, pad=26):
    arr = np.array(img.convert("L"))
    ys, xs = np.where(arr < 246)
    return img.crop((max(0, xs.min() - pad), max(0, ys.min() - pad),
                     min(img.width, xs.max() + pad), min(img.height, ys.max() + pad)))


H = 1150
a = trim(Image.open(os.path.join(PARTS, "left.png")).convert("RGB"))
a = a.resize((int(a.width * H / a.height), H), Image.LANCZOS)
b = trim(Image.open(os.path.join(PARTS, "right.png")).convert("RGB"))
b = b.resize((int(b.width * H / b.height), H), Image.LANCZOS)

GAP, PAD, TOP = 74, 58, 132
C = Image.new("RGB", (a.width + b.width + GAP + 2 * PAD, H + TOP + PAD), "white")
C.paste(a, (PAD, TOP))
C.paste(b, (PAD + a.width + GAP, TOP))
d = ImageDraw.Draw(C)
f1 = ImageFont.truetype("C:/Windows/Fonts/msyh.ttc", 44)
d.text((PAD, 42), "DP 设计坐标系：时间 = 状态数 × 分支数，pseudo 在哪越界",
       font=f1, fill=(24, 24, 24))
xm = PAD + a.width + GAP // 2
d.line([(xm, TOP), (xm, TOP + H)], fill=(224, 224, 224), width=2)

out = os.path.join(TMP_OUT, "fig1_static.png")
C.save(out, optimize=True)
print("saved", out, C.size, "bytes", os.path.getsize(out))
try:
    import shutil
    dst = os.path.join(HERE, "fig1_static.png")
    shutil.copyfile(out, dst)
    print("copied ->", dst)
except Exception as exc:
    print("copy to repo failed (use bash cp):", exc)
