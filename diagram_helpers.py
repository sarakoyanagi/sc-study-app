# -*- coding: utf-8 -*-
"""
Anki解説カード用の図解を生成する共通ヘルパー関数群。
シンプルな図形・表・グラフを一貫したスタイルで生成する。
"""
import matplotlib
matplotlib.use("Agg")
matplotlib.rcParams["font.family"] = "Hiragino Sans"
matplotlib.rcParams["axes.unicode_minus"] = False
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

BLUE = "#cfe2f3"
GREEN = "#d9ead3"
YELLOW = "#fff2cc"
RED = "#f4cccc"
GRAY = "#efefef"
DARK = "#333333"


def _save(fig, path):
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)


def flow_diagram(path, title, boxes, arrows, figsize=(7, 3), fontsize=12):
    """
    boxes: list of dict(x,y,w,h,text,color)
    arrows: list of (x1,y1,x2,y2) in data coords, or (x1,y1,x2,y2,label)
    """
    fig, ax = plt.subplots(figsize=figsize)
    for b in boxes:
        box = FancyBboxPatch(
            (b["x"], b["y"]), b["w"], b["h"],
            boxstyle="round,pad=0.02,rounding_size=0.05",
            linewidth=1.5, edgecolor=DARK, facecolor=b.get("color", BLUE),
        )
        ax.add_patch(box)
        ax.text(
            b["x"] + b["w"] / 2, b["y"] + b["h"] / 2, b["text"],
            ha="center", va="center", fontsize=b.get("fontsize", fontsize), wrap=True,
        )
    for a in arrows:
        x1, y1, x2, y2 = a[0], a[1], a[2], a[3]
        arrow = FancyArrowPatch(
            (x1, y1), (x2, y2), arrowstyle="-|>", mutation_scale=20,
            linewidth=1.5, color=DARK,
        )
        ax.add_patch(arrow)
        if len(a) > 4 and a[4]:
            ax.text((x1 + x2) / 2, (y1 + y2) / 2 + 0.03, a[4], ha="center", fontsize=fontsize - 2, color="#c00")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5)
    ax.axis("off")
    if title:
        ax.set_title(title, fontsize=fontsize + 2, pad=10)
    _save(fig, path)


def table_diagram(path, title, headers, rows, highlight=None, figsize=(6, 2.5), fontsize=12):
    """
    headers: list of column names
    rows: list of list of cell values
    highlight: list of (row_idx, col_idx) to highlight in yellow (0-indexed, excluding header row)
    """
    fig, ax = plt.subplots(figsize=figsize)
    ax.axis("off")
    tbl = ax.table(cellText=rows, colLabels=headers, loc="center", cellLoc="center")
    tbl.auto_set_font_size(False)
    tbl.set_fontsize(fontsize)
    tbl.scale(1, 2)
    for (r, c), cell in tbl.get_celld().items():
        cell.set_edgecolor(DARK)
        if r == 0:
            cell.set_facecolor(BLUE)
            cell.set_text_props(weight="bold")
        else:
            cell.set_facecolor("white")
    if highlight:
        for (r, c) in highlight:
            tbl[(r + 1, c)].set_facecolor(YELLOW)
    if title:
        ax.set_title(title, fontsize=fontsize + 2, pad=15)
    _save(fig, path)


def bar_chart(path, title, labels, values, ylabel="", highlight_idx=None, unit="", figsize=(5, 3.5), fontsize=12):
    fig, ax = plt.subplots(figsize=figsize)
    colors = [BLUE] * len(values)
    if highlight_idx is not None:
        colors[highlight_idx] = GREEN
    bars = ax.bar(labels, values, color=colors, edgecolor=DARK, linewidth=1.2)
    for b, v in zip(bars, values):
        ax.text(b.get_x() + b.get_width() / 2, v, f"{v:,}{unit}", ha="center", va="bottom", fontsize=fontsize - 1)
    ax.set_ylabel(ylabel, fontsize=fontsize)
    ax.tick_params(axis="both", labelsize=fontsize)
    if title:
        ax.set_title(title, fontsize=fontsize + 2)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    _save(fig, path)


def line_chart(path, title, x, y, xlabel="", ylabel="", annotate=None, hline=None, figsize=(5, 3.5), fontsize=12):
    fig, ax = plt.subplots(figsize=figsize)
    ax.plot(x, y, color="#1155cc", linewidth=2.5)
    if hline is not None:
        ax.axhline(hline, color="#c00", linestyle="--", linewidth=1.2)
    if annotate:
        for (px, py, text) in annotate:
            ax.plot([px], [py], "o", color="#c00", markersize=7)
            ax.annotate(text, (px, py), textcoords="offset points", xytext=(8, 8), fontsize=fontsize - 1, color="#c00")
    ax.set_xlabel(xlabel, fontsize=fontsize)
    ax.set_ylabel(ylabel, fontsize=fontsize)
    ax.tick_params(axis="both", labelsize=fontsize - 1)
    if title:
        ax.set_title(title, fontsize=fontsize + 2)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(alpha=0.3)
    _save(fig, path)


def quadrant_diagram(path, title, xlabel, ylabel, quadrant_labels, highlight_idx=None, figsize=(5.5, 5.5), fontsize=12):
    """
    quadrant_labels: [top-left, top-right, bottom-left, bottom-right] (4 strings)
    highlight_idx: index (0-3) of quadrant to highlight
    """
    fig, ax = plt.subplots(figsize=figsize)
    colors = [GRAY] * 4
    if highlight_idx is not None:
        colors[highlight_idx] = GREEN
    positions = [(0, 0.5, 0.5, 0.5), (0.5, 0.5, 0.5, 0.5), (0, 0, 0.5, 0.5), (0.5, 0, 0.5, 0.5)]
    for (x, y, w, h), label, c in zip(positions, quadrant_labels, colors):
        ax.add_patch(mpatches.Rectangle((x, y), w, h, facecolor=c, edgecolor=DARK, linewidth=1.5))
        ax.text(x + w / 2, y + h / 2, label, ha="center", va="center", fontsize=fontsize, wrap=True)
    ax.axhline(0.5, color=DARK, linewidth=1.5)
    ax.axvline(0.5, color=DARK, linewidth=1.5)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_xlabel(xlabel, fontsize=fontsize + 1)
    ax.set_ylabel(ylabel, fontsize=fontsize + 1)
    if title:
        ax.set_title(title, fontsize=fontsize + 2, pad=10)
    _save(fig, path)


def layered_diagram(path, title, layers, highlight_idx=None, figsize=(5, 4), fontsize=13):
    """layers: list of strings, ordered top to bottom"""
    fig, ax = plt.subplots(figsize=figsize)
    n = len(layers)
    h = 1.0 / n
    for i, label in enumerate(layers):
        y = 1 - (i + 1) * h
        color = GREEN if highlight_idx == i else BLUE
        ax.add_patch(mpatches.Rectangle((0.1, y), 0.8, h * 0.85, facecolor=color, edgecolor=DARK, linewidth=1.5))
        ax.text(0.5, y + h * 0.425, label, ha="center", va="center", fontsize=fontsize)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    if title:
        ax.set_title(title, fontsize=fontsize + 2, pad=10)
    _save(fig, path)


def stages_diagram(path, title, stages, highlight_idx=None, figsize=(8, 2.2), fontsize=12):
    """stages: list of strings in sequence, drawn left to right with arrows"""
    fig, ax = plt.subplots(figsize=figsize)
    n = len(stages)
    usable = 0.9
    gap = usable * 0.06 if n > 1 else 0
    w = (usable - (n - 1) * gap) / n
    x = 0.05
    centers = []
    for i, label in enumerate(stages):
        color = GREEN if highlight_idx == i else BLUE
        ax.add_patch(FancyBboxPatch((x, 0.35), w, 0.3, boxstyle="round,pad=0.01", facecolor=color, edgecolor=DARK, linewidth=1.5))
        ax.text(x + w / 2, 0.5, label, ha="center", va="center", fontsize=fontsize)
        centers.append(x + w / 2)
        x += w + gap
    for i in range(n - 1):
        ax.add_patch(FancyArrowPatch((centers[i] + w / 2 - 0.02, 0.5), (centers[i + 1] - w / 2 + 0.02, 0.5),
                                      arrowstyle="-|>", mutation_scale=15, color=DARK, linewidth=1.3))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    if title:
        ax.set_title(title, fontsize=fontsize + 2, pad=10)
    _save(fig, path)


def matrix_diagram(path, title, row_labels, col_labels, cell_texts, highlight=None, figsize=(6, 3), fontsize=11):
    """
    row_labels, col_labels: axis labels
    cell_texts: 2D list [row][col]
    highlight: (row_idx, col_idx) to highlight
    """
    headers = [""] + col_labels
    rows = []
    for i, rl in enumerate(row_labels):
        rows.append([rl] + cell_texts[i])
    hl = None
    if highlight:
        hl = [(highlight[0], highlight[1] + 1)]
    table_diagram(path, title, headers, rows, highlight=hl, figsize=figsize, fontsize=fontsize)


def timeline_diagram(path, title, events, figsize=(7, 2.5), fontsize=11):
    """
    events: list of (x_pos 0-1, label, color)
    draws a horizontal timeline with labeled points/segments
    """
    fig, ax = plt.subplots(figsize=figsize)
    ax.axhline(0.5, color=DARK, linewidth=2)
    for x, label, color in events:
        ax.plot([x], [0.5], "o", color=color, markersize=12, markeredgecolor=DARK)
        ax.text(x, 0.6, label, ha="center", va="bottom", fontsize=fontsize, rotation=0)
    ax.set_xlim(-0.05, 1.05)
    ax.set_ylim(0, 1)
    ax.axis("off")
    if title:
        ax.set_title(title, fontsize=fontsize + 2, pad=10)
    _save(fig, path)
