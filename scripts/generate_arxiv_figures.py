#!/usr/bin/env python3
"""
Generate publication-grade figures for Werracle v2.0 (Zenodo v2.0 / arXiv:2609.30719v2 / SSRN 7626279).
100% aligned with verified code and artifacts:
  - contracts/WerracleTripodZMod9.sol (PackedSeed LSB-first layout, 12-point 3-plane int256 unchecked)
  - tests/results/evm_gas_ideal_benchmark.json (25-vector deterministic Ganache Solc 0.8.20 sweep)
  - tests/results/oev_observatory_snapshot_20261201.json (Dec 1, 2026 read-only observatory snapshot)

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
    "xtick.labelsize": 7.7,
    "ytick.labelsize": 7.7,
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
    """Figure 1: Code-accurate Werracle v2.0 architecture with exact PackedSeed LSB layout and clean arrow spacing."""
    fig, ax = plt.subplots(figsize=(12.2, 5.9), dpi=300)
    ax.set_xlim(0, 12.6)
    ax.set_ylim(0, 6.4)
    ax.axis("off")

    c_navy, c_navy_bg = "#1e3a8a", "#eff6ff"
    c_indigo, c_indigo_bg = "#4338ca", "#eef2ff"
    c_teal, c_teal_bg = "#0f766e", "#f0fdfa"
    c_amber, c_amber_bg = "#92400e", "#fffbeb"
    c_slate, c_slate_bg = "#334155", "#f8fafc"

    ax.text(6.3, 6.14,
            "Werracle v2.0 Architecture: Single-Slot EVM Procedural Kernel, Multi-Chain OEV Radar & Formal Verification",
            ha="center", va="center", fontsize=10.3, fontweight="bold", color="#0f172a")

    # --- TOP TIER (y = 2.55 .. 5.80) ---
    b1 = patches.FancyBboxPatch((0.2, 2.65), 2.55, 3.05, boxstyle="round,pad=0.10",
                                edgecolor=c_navy, facecolor=c_navy_bg, linewidth=1.4)
    ax.add_patch(b1)
    ax.text(1.475, 5.44, "1. On-Chain & Intent Inputs", ha="center", va="center",
            fontsize=8.6, fontweight="bold", color=c_navy)
    ax.text(1.475, 4.22,
            "• Risk score (Q16.16 FP)\n"
            "• Pool imbalance signal\n"
            "• NEAR Intents / Aurora\n"
            "  pre-signing policy guard\n"
            "• Aave v3 & Morpho Blue\n"
            "  health-factor telemetry",
            ha="center", va="center", fontsize=7.5, color="#1e293b", linespacing=1.42)
    ax.text(1.475, 2.92, "0 s Off-Chain Prover Wait", ha="center", va="center", fontsize=7.4,
            fontweight="bold", fontstyle="italic", color=c_navy)

    ax.annotate("", xy=(3.16, 4.20), xytext=(2.82, 4.20),
                arrowprops=dict(arrowstyle="-|>", color=c_slate, lw=2.0, mutation_scale=14))

    # Box 2: Werracle v2.0 Core (exact PackedSeed LSB-first layout!)
    b2 = patches.FancyBboxPatch((3.20, 2.50), 5.70, 3.25, boxstyle="round,pad=0.10",
                                edgecolor=c_indigo, facecolor=c_indigo_bg, linewidth=1.5)
    ax.add_patch(b2)
    ax.text(6.05, 5.50, "2. WerracleTripodZMod9.sol (Constant-Storage EVM Core)", ha="center", va="center",
            fontsize=8.8, fontweight="bold", color=c_indigo)

    b_slot = patches.FancyBboxPatch((3.38, 4.50), 5.34, 0.76, boxstyle="round,pad=0.06",
                                    edgecolor="#6366f1", facecolor="#ffffff", linewidth=1.0)
    ax.add_patch(b_slot)
    ax.text(6.05, 5.08, "PackedSeed Single Slot (32 B, LSB-First) — 100 Gas Warm SLOAD",
            ha="center", va="center", fontsize=6.9, fontweight="bold", color="#3730a3")
    ax.text(6.05, 4.72, "[0..63] cx:i64 | [64..127] cy:i64 | [128..191] zoom:u64\n[192..223] nonce:u32 | [224..239] th:u16 | [240..255] mode+flag",
            ha="center", va="center", fontsize=6.0, family="monospace", color="#1e1b4b", linespacing=1.25)

    b_math = patches.FancyBboxPatch((3.38, 3.34), 5.34, 1.00, boxstyle="round,pad=0.06",
                                    edgecolor="#6366f1", facecolor="#ffffff", linewidth=1.0)
    ax.add_patch(b_math)
    ax.text(6.05, 4.12, "Procedural Boundary Bias & Z/9Z Modular Residue Helpers",
            ha="center", va="center", fontsize=7.6, fontweight="bold", color="#3730a3")
    ax.text(6.05, 3.80, r"$z_{n+1} = z_n^2 + c$  (Native int256 unchecked) • 12-Pt 3-Plane Tripod (0.6×, 1.0×, 1.6×)",
            ha="center", va="center", fontsize=7.1, color="#1e1b4b")
    ax.text(6.05, 3.50, "0 B Weight Matrices (32 B Seed) • WerrMath.sigmoidBps • ResonanceMatrix (3.8k–7.5k gas)",
            ha="center", va="center", fontsize=5.9, fontstyle="italic", color="#4338ca")

    b_gas = patches.FancyBboxPatch((3.38, 2.66), 5.34, 0.52, boxstyle="round,pad=0.06",
                                   edgecolor="#059669", facecolor="#ecfdf5", linewidth=1.2)
    ax.add_patch(b_gas)
    ax.text(6.05, 2.92, "Phase-2 Net View: 16,993 ± 8 Gas (-92.49% vs. v1) | Full Warm Tx: 38.5k–55.6k Net",
            ha="center", va="center", fontsize=6.05, fontweight="bold", color="#065f46")

    ax.annotate("", xy=(9.32, 4.20), xytext=(8.96, 4.20),
                arrowprops=dict(arrowstyle="-|>", color=c_slate, lw=2.0, mutation_scale=14))

    # Box 3: Defenses & Companion Solvers
    b3 = patches.FancyBboxPatch((9.36, 2.65), 3.04, 3.05, boxstyle="round,pad=0.10",
                                edgecolor=c_teal, facecolor=c_teal_bg, linewidth=1.4)
    ax.add_patch(b3)
    ax.text(10.88, 5.44, "3. Adapters & Companion Solvers", ha="center", va="center",
            fontsize=8.3, fontweight="bold", color=c_teal)
    ax.text(10.88, 4.20,
            "• WerracleFeeHook.sol (BSL-1.1)\n"
            "  0.05%–0.50% via decideScore\n"
            "• Intra-block risk/revert gating\n"
            "• Companion Orak v3.3.0 (BSL):\n"
            "  FlashLiquidator & SvrSolver\n"
            "  (Base Sepolia E2E verified)",
            ha="center", va="center", fontsize=7.25, color="#134e4a", linespacing=1.40)
    ax.text(10.88, 2.92, "Source-Available (BSL-1.1)", ha="center", va="center",
            fontsize=7.3, fontweight="bold", color="#047857")

    # --- BOTTOM TIER (y = 0.22 .. 1.82) — generous 0.68-unit gap for crisp arrows! ---
    b4 = patches.FancyBboxPatch((0.2, 0.22), 5.90, 1.56, boxstyle="round,pad=0.10",
                                edgecolor=c_amber, facecolor=c_amber_bg, linewidth=1.3)
    ax.add_patch(b4)
    ax.text(3.15, 1.55, "4. Live Read-Only OEV Observatory (radar.werracle.com)", ha="center", va="center",
            fontsize=8.3, fontweight="bold", color=c_amber)
    ax.text(3.15, 0.84,
            "• 12-Chain Aave v3 (7d) + L1 Morpho (1,130 mkts, 87.2% Gate-A) + Base Morpho (214 mkts)\n"
            "• Phase-2 Sequencer/Flashblock Compute: 0.23 ms (Base) / 0.42 ms (Arbitrum), 0 Live Tx\n"
            "• Pro+ /v1/radar/opportunities/competition-map & sub-ms SSE /stream/oracle-shocks",
            ha="center", va="center", fontsize=6.95, color="#78350f", linespacing=1.42)

    b5 = patches.FancyBboxPatch((6.50, 0.22), 5.90, 1.56, boxstyle="round,pad=0.10",
                                edgecolor=c_slate, facecolor=c_slate_bg, linewidth=1.3)
    ax.add_patch(b5)
    ax.text(9.45, 1.55, "5. Formal Models (Lean 4) & Runtime Verification Batteries", ha="center", va="center",
            fontsize=8.3, fontweight="bold", color="#0f172a")
    ax.text(9.45, 0.84,
            "• Lean 4 (0 sorry): 13 EVM-Core + 27 Bio-Swarm (local) + 43 Companion (Radar/OrakExecRV)\n"
            "• Python v1.0 1,000-Test Sealed Battery (301.7 ms) | pytest Unit Suite: 25/25 PASS\n"
            "• Live Aurora Testnet Q16.16 Parity (0x1d7Ae9E...BaF) & Standalone Tripod Script",
            ha="center", va="center", fontsize=6.95, color="#1e293b", linespacing=1.42)

    # Crisp vertical dashed connectors with generous clearance
    ax.annotate("", xy=(4.4, 2.42), xytext=(4.4, 1.86),
                arrowprops=dict(arrowstyle="<->", color=c_amber, lw=1.6, ls="--", mutation_scale=12))
    ax.annotate("", xy=(10.5, 2.57), xytext=(10.5, 1.86),
                arrowprops=dict(arrowstyle="<->", color=c_slate, lw=1.6, ls="--", mutation_scale=12))

    save_both(fig, "fig1_werracle_architecture")


def generate_benchmarks_figure():
    """Figure 2: Apples-to-apples EVM Gas (both net view & full tx), Multi-Choice Scaling, and Measured Latency."""
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(9.8, 3.25), dpi=300)

    # Panel (a): Apples-to-apples Gas Comparison (shows BOTH v2 net view AND v2 full warm tx!)
    systems = ["ZK-ML\n(EZKL)", "Werracle\nv1 (view)", "Web2\nOracle", "v2 Full\nTx (shock)", "v2 Engine\n(view)"]
    gas_vals = [380000, 226363, 60000, 38469, 16993]
    colors_a = ["#f59e0b", "#94a3b8", "#64748b", "#2563eb", "#059669"]
    bars1 = ax1.bar(systems, gas_vals, color=colors_a, width=0.58, edgecolor="#1e293b", linewidth=0.8)
    ax1.axhline(24000, color="#0f766e", linestyle=":", linewidth=1.1, label="24k Engine Ceiling")
    ax1.set_ylabel("Execution Gas", fontweight="bold")
    ax1.set_title("(a) On-Chain Gas (Compute & Full Tx)", fontweight="bold", pad=8)
    ax1.set_ylim(0, 455000)
    ax1.yaxis.set_major_formatter(ticker.FuncFormatter(lambda x, _: f"{int(x/1000)}k" if x > 0 else "0"))
    ax1.tick_params(axis="x", labelsize=6.7)
    ax1.grid(axis="y", linestyle="--", alpha=0.35)
    for bar, val in zip(bars1, gas_vals):
        ax1.text(bar.get_x() + bar.get_width() / 2, val + 9000, f"{val/1000:.1f}k" if val >= 10000 else f"{val}",
                 ha="center", va="bottom", fontsize=6.7, fontweight="bold", color="#0f172a")
    ax1.annotate("-92.5% vs v1\n(22.4× compute,\n6.3× full tx vs EZKL)", xy=(4, 48000), xytext=(2.85, 215000),
                 ha="center", fontsize=6.4, fontweight="bold", color="#065f46",
                 arrowprops=dict(arrowstyle="->", color="#059669", lw=1.2))
    ax1.legend(loc="upper right", fontsize=6.5, frameon=True)

    # Panel (b): Multi-Choice & FeeHook Scaling (25-vector deterministic Ganache Solc 0.8.20 sweep)
    choices = ["2 Choices", "4 Choices", "8 Choices", "FeeHook\n(decideScore)"]
    p2_net = [38082, 38400, 39036, 36886]
    v1_net = [247786, 249108, 251752]
    x = np.arange(len(choices))
    w = 0.36
    ax2.bar(x[:3] - w/2, v1_net, width=w, color="#cbd5e1", edgecolor="#475569", linewidth=0.8, label="v1.0 Dense")
    bars_p2 = ax2.bar(x + np.array([w/2, w/2, w/2, 0.0]), p2_net, width=w, color="#2563eb", edgecolor="#1e3a8a", linewidth=0.8, label="v2.0 Phase-2")
    ax2.set_xticks(x)
    ax2.set_xticklabels(choices, fontsize=6.9)
    ax2.set_ylabel("Net Transaction Gas", fontweight="bold")
    ax2.set_title("(b) Multi-Choice & Adapter Scaling", fontweight="bold", pad=8)
    ax2.set_ylim(0, 325000)
    ax2.yaxis.set_major_formatter(ticker.FuncFormatter(lambda y, _: f"{int(y/1000)}k" if y > 0 else "0"))
    ax2.grid(axis="y", linestyle="--", alpha=0.35)
    for bar, val in zip(bars_p2, p2_net):
        ax2.text(bar.get_x() + bar.get_width() / 2, val + 7000, f"{val/1000:.1f}k",
                 ha="center", va="bottom", fontsize=6.8, fontweight="bold", color="#1e3a8a")
    ax2.legend(loc="upper right", fontsize=6.6, frameon=True, ncol=2)

    # Panel (c): Measured Off-Chain Proving / Decision Overhead (NO fabricated EVM wall-clock bar!)
    lat_labels = ["ZK-ML\nProver", "Web2\nOracle", "Phase-2\nArb Radar", "Phase-2\nBase Radar"]
    lat_vals = [150.0, 24.0, 0.00042, 0.00023]
    colors_c = ["#f59e0b", "#64748b", "#0284c7", "#059669"]
    bars3 = ax3.bar(lat_labels, lat_vals, color=colors_c, width=0.56, edgecolor="#1e293b", linewidth=0.8)
    ax3.set_yscale("log")
    ax3.set_ylabel("Off-Chain Overhead (s, Log Scale)", fontweight="bold")
    ax3.set_title("(c) Off-Chain Prover / Radar Latency", fontweight="bold", pad=8)
    ax3.set_ylim(0.00008, 2200)
    ax3.tick_params(axis="x", labelsize=6.8)
    ax3.grid(axis="y", linestyle="--", alpha=0.35)
    txt_lbls = ["10–300 s", "12–36 s", "0.42 ms", "0.23 ms"]
    for bar, lbl, v in zip(bars3, txt_lbls, lat_vals):
        ax3.text(bar.get_x() + bar.get_width() / 2, v * 1.75, lbl,
                 ha="center", va="bottom", fontsize=6.7, fontweight="bold", color="#0f172a")
    ax3.text(0.68, 0.72, "On-Chain Werracle:\n0 s prover wait\n(atomic in block)",
             transform=ax3.transAxes, ha="center", va="center", fontsize=6.2, fontweight="bold", color="#065f46",
             bbox=dict(boxstyle="round,pad=0.28", facecolor="#ecfdf5", edgecolor="#059669", lw=0.9))

    plt.tight_layout(w_pad=1.5)
    save_both(fig, "fig2_benchmarks_comparison")


def generate_multichain_oev_figure():
    """Figure 3: Consistent 12-chain Aave v3 (7d) & 5.65-day Morpho Blue Shadow Observatory."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.6, 3.55), dpi=300, gridspec_kw={"width_ratios": [1.22, 1.0]})

    # Panel (a): Matches Table 3 rows identically! (4 zero-meaningful chains noted in caption)
    chains = [
        "Ethereum L1\n($125.8k, n=18)",
        "Base\n($1.30k, n=7)",
        "Arbitrum\n($571, n=8)",
        "Polygon\n($462, n=5)",
        "Avalanche\n($82, n=1)",
        "BNB/Scroll/Sonic\n($52, n=5)",
    ]
    open_pct = [100.0, 14.3, 25.0, 100.0, 100.0, 100.0]
    svr_pct  = [0.0,   85.7, 75.0, 0.0,   0.0,   0.0]

    y = np.arange(len(chains))
    ax1.barh(y, open_pct, color="#0ea5e9", edgecolor="#0369a1", linewidth=0.8, height=0.58, label="Non-SVR Open-Race (%)")
    ax1.barh(y, svr_pct, left=open_pct, color="#f59e0b", edgecolor="#b45309", linewidth=0.8, height=0.58, label="Chainlink SVR Auction (%)")
    ax1.set_yticks(y)
    ax1.set_yticklabels(chains, fontsize=7.2)
    ax1.invert_yaxis()
    ax1.set_xlim(0, 105)
    ax1.set_xlabel("Share of Meaningful Liquidations (%, 7d to Dec 1)", fontweight="bold")
    ax1.set_title("(a) Aave v3 SVR vs. Open-Race (8 Active / 12 Monitored)", fontweight="bold", pad=22)
    ax1.grid(axis="x", linestyle="--", alpha=0.35)

    annotations = [
        "0% SVR • Top-1: 22.2%",
        "85.7% SVR (6/7; $25 open)",
        "75.0% SVR (6/8; $91 open)",
        "0% SVR • Low Gas",
        "0% SVR (n=1)",
        "0% SVR (n=5)",
    ]
    for idx, note in enumerate(annotations):
        ax1.text(50, idx, note, ha="center", va="center", fontsize=6.7, fontweight="bold",
                 color="white" if idx in (0, 3, 4, 5) else "#1e293b",
                 bbox=dict(boxstyle="round,pad=0.18",
                           facecolor="#0f172a" if idx in (0, 3, 4, 5) else "#fef3c7",
                           alpha=0.72 if idx in (0, 3, 4, 5) else 0.92, edgecolor="none"))
    ax1.legend(loc="upper center", bbox_to_anchor=(0.5, 1.13), ncol=2, fontsize=6.7, frameon=True)

    # Panel (b): Morpho Blue Shadow Observatory (5.65-day window: Nov 26 - Dec 1, 2026)
    categories = ["L1 Morpho\n(1,130 mkts)", "Base Morpho\n(214 mkts)"]
    gross_k = [899.13, 7.19]
    ax2.bar(categories, gross_k, color=["#4f46e5", "#10b981"], width=0.45, edgecolor="#1e293b", linewidth=0.9)
    ax2.set_yscale("log")
    ax2.set_ylim(1, 40000)
    ax2.set_ylabel("Observed Gross Bonus (USD Thousands, Log)", fontweight="bold")
    ax2.set_title("(b) Morpho Blue Shadow (Nov 26–Dec 1, 5.65 d)", fontweight="bold", pad=22)
    ax2.grid(axis="y", linestyle="--", alpha=0.35)

    ax2.text(0, 899.13 * 1.45, "$899.1k Gross\n243 Meaningful\nGate-A: 87.2%\n(Profit Match: 1.00)",
             ha="center", va="bottom", fontsize=7.0, fontweight="bold", color="#312e81")
    ax2.text(1, 7.19 * 1.55, "$7.19k Gross\n80 Open / 13 SVR (14%)\nLead: 2,938 ms\n(n=5 Flagged Wins)",
             ha="center", va="bottom", fontsize=7.0, fontweight="bold", color="#065f46")

    plt.tight_layout(w_pad=1.6)
    save_both(fig, "fig3_multichain_oev_competition")


if __name__ == "__main__":
    generate_architecture_figure()
    generate_benchmarks_figure()
    generate_multichain_oev_figure()
