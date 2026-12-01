#!/usr/bin/env python3
"""
Generate publication-grade figures for Werracle v2.0 (Zenodo v2.0 / arXiv:2609.30719v2 / SSRN 7626279).
All data points are verified against:
  - tests/results/evm_gas_ideal_benchmark.json (100-run Ganache EVM Solc 0.8.20 profile)
  - tests/results/test_1000_sealed_results.json (1000/1000 sealed battery)
  - Live pcworm OEV observatory snapshots (Dec 1-2, 2026: coklu_zincir, l1_morpho, morpho_golge, faz2)

Outputs to werracle/arxiv/figures/:
  1. fig1_werracle_architecture.{pdf,png}
  2. fig2_benchmarks_comparison.{pdf,png}
  3. fig3_multichain_oev_competition.{pdf,png}
"""

import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import matplotlib.ticker as ticker
import numpy as np

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "..", "arxiv", "figures")
os.makedirs(OUTPUT_DIR, exist_ok=True)

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
    "axes.edgecolor": "#334155",
    "axes.linewidth": 0.9,
    "axes.titlesize": 9.5,
    "axes.labelsize": 8.5,
    "xtick.labelsize": 7.8,
    "ytick.labelsize": 7.8,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})


def save_both(fig, stem: str):
    for ext in ("pdf", "png"):
        out_path = os.path.join(OUTPUT_DIR, f"{stem}.{ext}")
        fig.savefig(out_path, dpi=300, bbox_inches="tight", facecolor="white")
        print(f"Generated: {out_path}")
    plt.close(fig)


def generate_architecture_figure():
    """Figure 1: Werracle v2.0 Three-Tier Constant-Storage On-Chain + Radar + Formal Verification Architecture."""
    fig, ax = plt.subplots(figsize=(12.2, 5.6), dpi=300)
    ax.set_xlim(0, 12.6)
    ax.set_ylim(0, 6.0)
    ax.axis("off")

    c_navy = "#1e3a8a"
    c_navy_bg = "#eff6ff"
    c_indigo = "#4338ca"
    c_indigo_bg = "#eef2ff"
    c_teal = "#0f766e"
    c_teal_bg = "#f0fdfa"
    c_amber = "#92400e"
    c_amber_bg = "#fffbeb"
    c_slate = "#334155"
    c_slate_bg = "#f8fafc"

    # Title
    ax.text(6.3, 5.76,
            "Werracle v2.0 Architecture: Constant-Storage EVM Reflexes, Multi-Chain OEV Radar & Formal Verification",
            ha="center", va="center", fontsize=10.5, fontweight="bold", color="#0f172a")

    # --- TOP TIER ---
    # Box 1: Intra-Block Inputs
    b1 = patches.FancyBboxPatch((0.2, 2.40), 2.55, 2.95, boxstyle="round,pad=0.10",
                                edgecolor=c_navy, facecolor=c_navy_bg, linewidth=1.4)
    ax.add_patch(b1)
    ax.text(1.475, 5.10, "1. Intra-Block Inputs", ha="center", va="center",
            fontsize=8.8, fontweight="bold", color=c_navy)
    ax.text(1.475, 3.92,
            "• Uniswap v4 beforeSwap\n"
            "• Flash-loan & tick shocks\n"
            "• NEAR Intents / Aurora\n"
            "  pre-signing policy guard\n"
            "• Aave v3 & Morpho Blue\n"
            "  health-factor deltas",
            ha="center", va="center", fontsize=7.6, color="#1e293b", linespacing=1.42)
    ax.text(1.475, 2.66, "Zero Off-Chain Wait", ha="center", va="center", fontsize=7.6,
            fontweight="bold", fontstyle="italic", color=c_navy)

    # Arrow 1 -> 2
    ax.annotate("", xy=(3.18, 3.90), xytext=(2.82, 3.90),
                arrowprops=dict(arrowstyle="-|>", color=c_slate, lw=2.0, mutation_scale=14))

    # Box 2: Werracle v2.0 Core
    b2 = patches.FancyBboxPatch((3.22, 2.22), 5.65, 3.18, boxstyle="round,pad=0.10",
                                edgecolor=c_indigo, facecolor=c_indigo_bg, linewidth=1.5)
    ax.add_patch(b2)
    ax.text(6.045, 5.16, "2. Werracle v2.0 Constant-Storage EVM Core", ha="center", va="center",
            fontsize=9.0, fontweight="bold", color=c_indigo)

    # Sub-box 2a: Single bytes32 Slot
    b_slot = patches.FancyBboxPatch((3.42, 4.18), 5.25, 0.74, boxstyle="round,pad=0.06",
                                    edgecolor="#6366f1", facecolor="#ffffff", linewidth=1.0)
    ax.add_patch(b_slot)
    ax.text(6.045, 4.70, "Single Packed EVM Slot (bytes32) — 100 Gas Warm SLOAD",
            ha="center", va="center", fontsize=7.8, fontweight="bold", color="#3730a3")
    ax.text(6.045, 4.38, "[cx:64b | cy:64b | zoom:64b | threshold:16b | nonce:16b | flags:32b]",
            ha="center", va="center", fontsize=6.9, family="monospace", color="#1e1b4b")

    # Sub-box 2b: Procedural Boundary + Z/9Z Sparse Tripod
    b_math = patches.FancyBboxPatch((3.42, 3.04), 5.25, 0.98, boxstyle="round,pad=0.06",
                                    edgecolor="#6366f1", facecolor="#ffffff", linewidth=1.0)
    ax.add_patch(b_math)
    ax.text(6.045, 3.80, "Procedural Boundary Dynamics & Z/9Z Modular Residue Chassis",
            ha="center", va="center", fontsize=7.8, fontweight="bold", color="#3730a3")
    ax.text(6.045, 3.48, r"$z_{n+1} = z_n^2 + c$  (Q16.16 WerrMath.sol)  •  3-Arm Sparse Harmonic Tripod",
            ha="center", va="center", fontsize=7.7, color="#1e1b4b")
    ax.text(6.045, 3.20, r"$\tau \equiv 3, 6, 0\ (\mathrm{mod}\ 9)$ Regime Triage  •  Unchecked int256  •  0 B Weight Storage",
            ha="center", va="center", fontsize=7.1, fontstyle="italic", color="#4338ca")

    # Sub-box 2c: Gas Pill
    b_gas = patches.FancyBboxPatch((3.42, 2.38), 5.25, 0.50, boxstyle="round,pad=0.06",
                                   edgecolor="#059669", facecolor="#ecfdf5", linewidth=1.2)
    ax.add_patch(b_gas)
    ax.text(6.045, 2.63, "Phase-2 Net Forward Engine: 16,993 ± 8 Gas  (-92.49% vs. v1 | < $0.0004 L2)",
            ha="center", va="center", fontsize=6.2, fontweight="bold", color="#065f46")

    # Arrow 2 -> 3
    ax.annotate("", xy=(9.32, 3.90), xytext=(8.95, 3.90),
                arrowprops=dict(arrowstyle="-|>", color=c_slate, lw=2.0, mutation_scale=14))

    # Box 3: Atomic On-Chain Defenses & Solvers
    b3 = patches.FancyBboxPatch((9.36, 2.40), 3.04, 2.95, boxstyle="round,pad=0.10",
                                edgecolor=c_teal, facecolor=c_teal_bg, linewidth=1.4)
    ax.add_patch(b3)
    ax.text(10.88, 5.10, "3. Atomic Defenses & Execution", ha="center", va="center",
            fontsize=8.6, fontweight="bold", color=c_teal)
    ax.text(10.88, 3.92,
            "• WerracleFeeHook.sol (Uni v4)\n"
            "  0.05%–0.50% LVR (36.9k gas)\n"
            "• Flash-loan circuit breaker\n"
            "• Werracle Orak v3.3.0 (BSL-1.1):\n"
            "  FlashLiquidator & SvrSolver\n"
            "• EIP-1153 TSTORE profit guard",
            ha="center", va="center", fontsize=7.4, color="#134e4a", linespacing=1.40)
    ax.text(10.88, 2.66, "Atomic < 1 ms | 0 Capital Risk", ha="center", va="center",
            fontsize=7.5, fontweight="bold", color="#047857")

    # --- BOTTOM TIER ---
    # Bottom Left: Multi-Chain OEV Observatory
    b4 = patches.FancyBboxPatch((0.2, 0.22), 5.90, 1.56, boxstyle="round,pad=0.10",
                                edgecolor=c_amber, facecolor=c_amber_bg, linewidth=1.3)
    ax.add_patch(b4)
    ax.text(3.15, 1.55, "4. Live Multi-Chain OEV Observatory (radar.werracle.com)", ha="center", va="center",
            fontsize=8.4, fontweight="bold", color=c_amber)
    ax.text(3.15, 0.84,
            "• 12-Chain Aave v3 + L1 Morpho (1,130 mkts, 87.2% Gate-A) + Base Morpho (214 mkts)\n"
            "• Faz-2 Sequencer/Flashblock Decision Latency: 0.23 ms (Base) / 0.42 ms (Arbitrum)\n"
            "• Pro+ /v1/radar/opportunities/competition-map & sub-ms SSE /stream/oracle-shocks",
            ha="center", va="center", fontsize=7.1, color="#78350f", linespacing=1.42)

    # Bottom Right: Formal Verification & Determinism
    b5 = patches.FancyBboxPatch((6.50, 0.22), 5.90, 1.56, boxstyle="round,pad=0.10",
                                edgecolor=c_slate, facecolor=c_slate_bg, linewidth=1.3)
    ax.add_patch(b5)
    ax.text(9.45, 1.55, "5. Machine-Checked Formal Verification & Deterministic Seal", ha="center", va="center",
            fontsize=8.4, fontweight="bold", color="#0f172a")
    ax.text(9.45, 0.84,
            "• Lean 4 (0 sorry): 40 Core + 21 Radar v3.0.0 + 22 OrakExecRV (83 Theorems Total)\n"
            "• 1,000-Test SHA-256 Sealed Battery: 100.0% Parity (301.7 ms) | pytest: 25/25 PASS\n"
            "• Bit-Exact Parity: Solidity EVM ↔ Python ↔ Cairo 2.x ↔ Live Aurora Testnet",
            ha="center", va="center", fontsize=7.1, color="#1e293b", linespacing=1.42)

    # Vertical dashed connectors
    ax.annotate("", xy=(4.4, 2.18), xytext=(4.4, 1.84),
                arrowprops=dict(arrowstyle="<->", color=c_amber, lw=1.5, ls="--"))
    ax.annotate("", xy=(10.5, 2.34), xytext=(10.5, 1.84),
                arrowprops=dict(arrowstyle="<->", color=c_slate, lw=1.5, ls="--"))

    save_both(fig, "fig1_werracle_architecture")


def generate_benchmarks_figure():
    """Figure 2: Three-panel empirical EVM Gas, Multi-Choice Scaling, and Latency Benchmark."""
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(9.6, 3.15), dpi=300)

    # Panel (a): On-Chain Verification / Forward Engine Gas
    systems = ["ZK-ML\n(EZKL)", "Werracle\nv1.0", "Web2\nOracle", "Werracle v2\n(Z/9Z)"]
    gas_vals = [380000, 226363, 60000, 16993]
    colors_a = ["#f59e0b", "#94a3b8", "#64748b", "#059669"]
    bars1 = ax1.bar(systems, gas_vals, color=colors_a, width=0.56, edgecolor="#1e293b", linewidth=0.8)
    ax1.axhline(24000, color="#0f766e", linestyle=":", linewidth=1.1, label="24k Gas Ceiling")
    ax1.set_ylabel("Net Execution Gas", fontweight="bold")
    ax1.set_title("(a) On-Chain Inference Gas", fontweight="bold", pad=8)
    ax1.set_ylim(0, 450000)
    ax1.yaxis.set_major_formatter(ticker.FuncFormatter(lambda x, _: f"{int(x/1000)}k" if x > 0 else "0"))
    ax1.grid(axis="y", linestyle="--", alpha=0.35)
    for bar, val in zip(bars1, gas_vals):
        ax1.text(bar.get_x() + bar.get_width() / 2, val + 9000, f"{val:,}",
                 ha="center", va="bottom", fontsize=7.0, fontweight="bold", color="#0f172a")
    ax1.annotate("-92.5% vs v1\n22.4× vs ZK-ML", xy=(3, 46000), xytext=(2.2, 185000),
                 ha="center", fontsize=6.9, fontweight="bold", color="#065f46",
                 arrowprops=dict(arrowstyle="->", color="#059669", lw=1.2))
    ax1.legend(loc="upper right", fontsize=6.8, frameon=True)

    # Panel (b): Multi-Choice & Hook Scaling
    choices = ["2 Choices", "4 Choices", "8 Choices", "FeeHook\n(Shock)"]
    p2_net = [38082, 38400, 39036, 36886]
    v1_net = [247786, 249108, 251752]
    x = np.arange(len(choices))
    w = 0.36
    ax2.bar(x[:3] - w/2, v1_net, width=w, color="#cbd5e1", edgecolor="#475569", linewidth=0.8, label="v1.0 Dense Grid")
    bars_p2 = ax2.bar(x + np.array([w/2, w/2, w/2, 0.0]), p2_net, width=w, color="#2563eb", edgecolor="#1e3a8a", linewidth=0.8, label="v2.0 Z/9Z Tripod")
    ax2.set_xticks(x)
    ax2.set_xticklabels(choices, fontsize=7.3)
    ax2.set_ylabel("Net Transaction Gas", fontweight="bold")
    ax2.set_title("(b) Multi-Choice & Hook Scaling", fontweight="bold", pad=8)
    ax2.set_ylim(0, 325000)
    ax2.yaxis.set_major_formatter(ticker.FuncFormatter(lambda y, _: f"{int(y/1000)}k" if y > 0 else "0"))
    ax2.grid(axis="y", linestyle="--", alpha=0.35)
    for bar, val in zip(bars_p2, p2_net):
        ax2.text(bar.get_x() + bar.get_width() / 2, val + 7000, f"{val/1000:.1f}k",
                 ha="center", va="bottom", fontsize=7.0, fontweight="bold", color="#1e3a8a")
    ax2.legend(loc="upper right", fontsize=6.8, frameon=True, ncol=2)

    # Panel (c): Decision / Proving Latency (Log Scale)
    lat_labels = ["ZK-ML\nProver", "Web2\nOracle", "On-Chain\nWerracle", "Faz-2\nRadar"]
    lat_vals = [150.0, 24.0, 0.0008, 0.00032]
    colors_c = ["#f59e0b", "#64748b", "#059669", "#0ea5e9"]
    bars3 = ax3.bar(lat_labels, lat_vals, color=colors_c, width=0.56, edgecolor="#1e293b", linewidth=0.8)
    ax3.set_yscale("log")
    ax3.set_ylabel("Latency (Seconds, Log Scale)", fontweight="bold")
    ax3.set_title("(c) End-to-End Decision Latency", fontweight="bold", pad=8)
    ax3.set_ylim(0.00008, 1600)
    ax3.grid(axis="y", linestyle="--", alpha=0.35)
    txt_lbls = ["10–300 s", "12–36 s", "< 1 ms\n(Atomic)", "0.23–0.42\nms"]
    for bar, lbl, v in zip(bars3, txt_lbls, lat_vals):
        ax3.text(bar.get_x() + bar.get_width() / 2, v * 1.7, lbl,
                 ha="center", va="bottom", fontsize=6.8, fontweight="bold", color="#0f172a")

    plt.tight_layout(w_pad=1.6)
    save_both(fig, "fig2_benchmarks_comparison")


def generate_multichain_oev_figure():
    """Figure 3: Live Multi-Chain OEV Competition, SVR Share & Morpho Blue Shadow Telemetry (Dec 2026)."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.6, 3.45), dpi=300, gridspec_kw={"width_ratios": [1.18, 1.0]})

    # Panel (a): 7-Day Aave v3 Open-Race vs. SVR Dominance across active chains
    chains = ["Ethereum L1\n($125.8k)", "Base\n($1.30k)", "Arbitrum\n($571)", "Polygon\n($462)", "Avalanche\n($82)", "BNB\n($31)"]
    open_pct = [100.0, 14.0, 25.0, 100.0, 100.0, 100.0]
    svr_pct  = [0.0,   86.0, 75.0, 0.0,   0.0,   0.0]

    y = np.arange(len(chains))
    ax1.barh(y, open_pct, color="#0ea5e9", edgecolor="#0369a1", linewidth=0.8, height=0.58, label="Non-SVR Open-Race (%)")
    ax1.barh(y, svr_pct, left=open_pct, color="#f59e0b", edgecolor="#b45309", linewidth=0.8, height=0.58, label="Chainlink SVR Auction (%)")
    ax1.set_yticks(y)
    ax1.set_yticklabels(chains, fontsize=7.6)
    ax1.invert_yaxis()
    ax1.set_xlim(0, 105)
    ax1.set_xlabel("Share of Meaningful Liquidations (%, 7-Day Window)", fontweight="bold")
    ax1.set_title("(a) Aave v3 Multi-Chain SVR vs. Open-Race Regime", fontweight="bold", pad=22)
    ax1.grid(axis="x", linestyle="--", alpha=0.35)

    annotations = [
        "0% SVR • Top-1: 22.2%",
        "86% SVR ($25 open)",
        "75% SVR ($91 open)",
        "0% SVR • Low Gas",
        "0% SVR",
        "0% SVR",
    ]
    for idx, note in enumerate(annotations):
        ax1.text(50, idx, note, ha="center", va="center", fontsize=6.9, fontweight="bold",
                 color="white" if idx in (0, 3, 4, 5) else "#1e293b",
                 bbox=dict(boxstyle="round,pad=0.18",
                           facecolor="#0f172a" if idx in (0, 3, 4, 5) else "#fef3c7",
                           alpha=0.72 if idx in (0, 3, 4, 5) else 0.92, edgecolor="none"))
    ax1.legend(loc="upper center", bbox_to_anchor=(0.5, 1.13), ncol=2, fontsize=6.8, frameon=True)

    # Panel (b): Morpho Blue Shadow Observatory Metrics (L1 vs Base)
    categories = ["L1 Morpho\n(1,130 mkts)", "Base Morpho\n(214 mkts)"]
    gross_k = [899.13, 7.19]
    ax2.bar(categories, gross_k, color=["#4f46e5", "#10b981"], width=0.45, edgecolor="#1e293b", linewidth=0.9)
    ax2.set_yscale("log")
    ax2.set_ylim(1, 35000)
    ax2.set_ylabel("Observed Gross Bonus (USD Thousands, Log)", fontweight="bold")
    ax2.set_title("(b) Morpho Blue Shadow Observatory Performance", fontweight="bold", pad=22)
    ax2.grid(axis="y", linestyle="--", alpha=0.35)

    ax2.text(0, 899.13 * 1.45, "$899.1k Gross\n243 Meaningful\nGate-A: 87.2%\n(Median Acc: 1.00)",
             ha="center", va="bottom", fontsize=7.1, fontweight="bold", color="#312e81")
    ax2.text(1, 7.19 * 1.55, "$7.19k Gross\n80 Open / 13 SVR\nLead: 2,938 ms\n(5/5 Flagged Wins)",
             ha="center", va="bottom", fontsize=7.1, fontweight="bold", color="#065f46")

    plt.tight_layout(w_pad=1.8)
    save_both(fig, "fig3_multichain_oev_competition")


if __name__ == "__main__":
    generate_architecture_figure()
    generate_benchmarks_figure()
    generate_multichain_oev_figure()
