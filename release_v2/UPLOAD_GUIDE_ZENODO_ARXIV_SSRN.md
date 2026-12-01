# Werracle v2.0 Release & Upload Guide (Zenodo -> arXiv -> SSRN)

**Release Date:** December 2, 2026  
**Canonical Title:** `Werracle: Constant-Storage Intra-Block AI Reflex Oracles, Multi-Chain OEV Surveillance, and Formally Verified Atomic Solvers for EVM Smart Contracts`  
**Authors:** Volkan Dağlı (ITouch Systems, Cukurova University Technopark; Anadolu University; ORCID `0009-0000-1587-8703`), Dr. Zerrin Dağlı (Mersin University; ORCID `0000-0001-9490-6425`), Dağhan Dağlı (Toros University; ORCID `0009-0003-2492-8313`)  
**Terminology Standard:** `WERR-STD-2026-REV3` (Constant-Storage Procedural Boundary Dynamics, Polynomial Escape-Time Kernels, $\mathbb{Z}/9\mathbb{Z}$ Modular Residue Chassis; zero informal terms)

---

## Step 1 — Zenodo New Version (`10.5281/zenodo.22942598` -> v2.0) [DO FIRST]

1. Open **`https://doi.org/10.5281/zenodo.22942598`** (logs into existing record `22942599`) and click **"New version"**.
2. **Delete old v1.0 files** from the new version draft and upload these 2 fresh files from `C:\Users\maat\Documents\antigravity\werracle\release_v2\`:
   - `Werracle_EVM_AI_Oracle_Research_Paper.pdf` (7-page camera-ready v2.0 PDF)
   - `zenodo_bundle_werracle_v2.0.zip` (35 sanitized files: Solidity contracts, 40-theorem Lean 4 proofs + `CERTIFICATE.md`, 100-run EVM gas benchmark JSON, 1,000-test sealed battery & `SEAL_MANIFEST.json`, NEAR/Aurora parity guard, LaTeX source & vector PDF figures)
3. **Metadata to paste:**
   - **Title:** `Werracle: Constant-Storage Intra-Block AI Reflex Oracles, Multi-Chain OEV Surveillance, and Formally Verified Atomic Solvers for EVM Smart Contracts`
   - **Version:** `2.0.0`
   - **Publication date:** `2026-12-02`
   - **Description (copy-paste):**
     > Version 2.0 major update of Werracle (Concept DOI: 10.5281/zenodo.22942598; arXiv:2609.30719; SSRN 7626279). Introduces the Phase-2 3-arm Sparse Harmonic Tripod over the Z/9Z modular residue chassis (`WerracleTripodZMod9.sol`), cutting net forward EVM execution gas by 92.49% from 226,363 ± 51 gas (v1.0) to 16,993 ± 8 gas (29.2% below 24k ceiling; 22.4x cheaper than EZKL ZK-ML). Aligns all terminology with WERR-STD-2026-REV3 (Fractal Neural Synthesis v4.0, arXiv:2611.32393), documents 83 machine-checked Lean 4 theorems (0 sorry) across the EVM core (40), Radar v3.0.0 (21, 10.5281/zenodo.24665254), and OrakExecRV (22, EIP-1153 TSTORE, 10.5281/zenodo.24668311), reports live read-only 12-chain Aave v3 + 1,344-market Morpho Blue OEV observatory results (radar.werracle.com; 87.2% Gate-A capture on L1 Morpho, 75%–86% SVR dominance on Arbitrum/Base Aave), and verifies Werracle Orak v3.3.0 (FlashLiquidator.sol & SvrSolver.sol) and live Aurora/NEAR bit-exact Q16.16 parity.
   - **Related Identifiers:**
     - `isSupplementTo` -> `arXiv:2609.30719`
     - `references` -> `10.5281/zenodo.24495977` (FNS v4.0), `10.5281/zenodo.24642180` (OED v4.0), `10.5281/zenodo.24664572` (WERR Map v3.0), `10.5281/zenodo.24665254` (Radar v3.0.0), `10.5281/zenodo.24668311` (OrakExecRV)
4. Click **Publish** and note the newly minted **Zenodo v2.0 Version DOI** (e.g. `10.5281/zenodo.XXXXXXX`).

---

## Step 2 — arXiv Replacement (`arXiv:2609.30719` -> v2) [DO SECOND]

1. *(Optional 10-second polish once Zenodo v2.0 publishes)* Tell me the new Zenodo v2.0 Version DOI and I will insert it alongside Concept DOI `10.5281/zenodo.22942598` into `arxiv/main.tex`, recompile `main.pdf`, and refresh `werracle_arxiv_v2_package.tar.gz` before you click Submit!
2. Go to arXiv dashboard -> **`2609.30719`** -> **Replace**.
3. Upload **`release_v2/werracle_arxiv_v2_package.tar.gz`** (self-contained: `main.tex`, `references.bib`, and 3 vector PDF figures in `figures/`).
4. **Update Title & Abstract** to match Section 1 above.
5. **Comments field (copy-paste):**
   > v2 (December 2026): Major architectural, formal-verification, and empirical update (7 pages, 3 vector figures, 4 tables). Introduces Phase-2 WerracleTripodZMod9.sol (-92.49% net gas to 16,993 +/- 8 gas), WERR-STD-2026-REV3 canonical terminology, 83 machine-checked Lean 4 theorems (0 sorry), Werracle Orak v3.3.0 (Base Sepolia E2E), Aurora/NEAR parity, and live read-only 12-chain Aave v3 + 1,344-market Morpho Blue OEV observatory results. Replication package: https://doi.org/10.5281/zenodo.22942598
6. Wait for arXiv `v2` announcement to go live.

---

## Step 3 — SSRN Revision (`abstract=7626279`) [DO LAST]

1. Open SSRN Author Dashboard -> **`Abstract ID 7626279`** -> **Revise / Upload New Version**.
2. Upload **`release_v2/Werracle_v2.0_SSRN_7626279_CameraReady.pdf`** (final PDF after Step 2 so both the live Zenodo v2.0 Version DOI and `arXiv:2609.30719v2` are embedded).
3. Update Title, Abstract, Affiliations (ITouch Systems, Cukurova University Technopark; Anadolu University; Mersin University; Toros University), and Keywords to match `main.tex`.
4. Submit revision and verify `DISTRIBUTED` status.
