"""
visualizer.py - Single-Panel Bump Chart with Dynamic Month Labeling & Publication Theme
"""

import os
from typing import Dict
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Ensure TrueType (Type 42) outline fonts in vector PDF/PS exports for arXiv compliance
plt.rcParams["pdf.fonttype"] = 42
plt.rcParams["ps.fonttype"] = 42

MODEL_META: Dict[str, Dict[str, str]] = {
    "gatekeeper":  {"label": "GateKeeper",  "dark": "#ef4444", "pub": "#b91c1c"},
    "regimeecho":  {"label": "RegimeEcho",  "dark": "#38bdf8", "pub": "#0369a1"},
    "echophase":   {"label": "EchoPhase",   "dark": "#fbbf24", "pub": "#b45309"},
    "truetether":  {"label": "TrueTether",  "dark": "#10b981", "pub": "#047857"},
    "tailwhip":    {"label": "TailWhip",    "dark": "#ec4899", "pub": "#be185d"},
    "chamberlain": {"label": "Chamberlain", "dark": "#8b5cf6", "pub": "#6d28d9"},
}

THEMES = {
    "dark": {
        "fig_bg": "#0f172a",
        "ax_bg": "#1e293b",
        "grid": "#334155",
        "title": "#f8fafc",
        "ytick": "#f8fafc",
        "xtick": "#94a3b8",
        "label": "#94a3b8",
        "edge": "#0f172a",
    },
    "publication": {
        "fig_bg": "#ffffff",
        "ax_bg": "#ffffff",
        "grid": "#cbd5e1",
        "title": "#111827",
        "ytick": "#111827",
        "xtick": "#374151",
        "label": "#1f2937",
        "edge": "#ffffff",
    },
}


def render_ranking_bump_chart(
    df_ranks: pd.DataFrame,
    leaderboard: pd.DataFrame,
    output_path: str = "output/monthly_rankings.png",
    theme: str = "dark",
):
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    style = THEMES[theme]
    color_key = "pub" if theme == "publication" else "dark"

    months = sorted(df_ranks["Month"].unique())
    x_indices = np.arange(len(months))
    x_map = {m: i for i, m in enumerate(months)}

    # Dynamically extract abbreviated name of the final evaluated month (e.g., "Nov")
    last_month_abbr = pd.to_datetime(months[-1], format="%Y-%m").strftime("%b")
    cum_rank_map = dict(zip(leaderboard["Model"], leaderboard["Final_Rank"]))

    fig, ax = plt.subplots(figsize=(12, 6), facecolor=style["fig_bg"])
    ax.set_facecolor(style["ax_bg"])
    ax.grid(color=style["grid"], linestyle="--", linewidth=0.7, alpha=0.8)

    for model, meta in MODEL_META.items():
        m_df = df_ranks[df_ranks["Model"] == model].sort_values("Month")
        if m_df.empty:
            continue

        color = meta[color_key]
        xs = [x_map[m] for m in m_df["Month"]]
        ys = m_df["Rank"].values

        ax.plot(xs, ys, color=color, linewidth=3.0, label=meta["label"], zorder=3)
        ax.scatter(xs, ys, color=color, s=110, edgecolors=style["edge"], linewidth=2.0, zorder=4)

        last_x, last_y = xs[-1], ys[-1]
        cum_rank = cum_rank_map.get(model, last_y)
        label_text = f" {meta['label']} ({last_month_abbr} #{last_y} | Cum #{cum_rank})"

        ax.text(
            last_x + 0.08,
            last_y,
            label_text,
            color=color,
            va="center",
            ha="left",
            fontweight="bold",
            fontsize=10,
            zorder=5,
        )

    ax.set_yticks([1, 2, 3, 4, 5, 6])
    ax.set_yticklabels(["1st", "2nd", "3rd", "4th", "5th", "6th"], color=style["ytick"], fontsize=11, fontweight="bold")
    ax.invert_yaxis()
    ax.set_xticks(x_indices)
    ax.set_xticklabels(months, color=style["xtick"], fontsize=11, fontweight="bold")
    ax.set_xlim(-0.2, len(months) - 1 + 1.45)
    ax.set_title("Bitcoin Pricing Models: Monthly Performance Rank Trajectory", color=style["title"], fontsize=15, fontweight="bold", pad=15)
    ax.set_ylabel("Leaderboard Position", color=style["label"], fontsize=12)
    ax.set_xlabel("Evaluation Month (2026)", color=style["label"], fontsize=11, labelpad=10)

    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches="tight", facecolor=fig.get_facecolor())
    plt.close()
    print(f"Ranking bump chart ({theme}) generated at: {output_path}")