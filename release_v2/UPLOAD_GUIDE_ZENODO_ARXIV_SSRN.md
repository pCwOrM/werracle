# Werracle v2.0 Release & Upload Guide (Zenodo -> arXiv -> SSRN)

**Release Date:** December 2, 2026  
**Canonical Title:** `Werracle v2.0: Constant-Storage EVM Procedural Oracles, Multi-Chain OEV Surveillance, and Formally Verified Liquidation Models`  
**Online Form Authors/Creators (Zenodo / arXiv / SSRN ASCII standard):**
- `Dagli, Volkan` — ORCID `0009-0000-1587-8703` — Affiliations (2): `Anadolu University`, `ITouch Systems, Cukurova University Technopark`
- `Dagli, Zerrin` — ORCID `0000-0001-9490-6425` — Affiliation (1): `Mersin University` *(or `Mersin Üniversitesi` as matched in Zenodo ROR)*
- `Dagli, Daghan` — ORCID `0009-0003-2492-8313` — Affiliation (1): `Toros University`

**PDF Print Masthead (embedded in `main.tex` / camera-ready PDF):**
- Volkan Dağlı$^{1,2,*}$, Zerrin Dağlı$^{3,4}$, Dağhan Dağlı$^{5}$ (with full Turkish diacritics and 5-line institutional masthead)  
**Terminology Standard:** `WERR-STD-2026-REV3` (Constant-Storage Procedural Boundary Dynamics, Polynomial Escape-Time Kernels, $\mathbb{Z}/9\mathbb{Z}$ Modular Residue Chassis; zero informal terms)

---

## Step 1 — Zenodo New Version (`10.5281/zenodo.22942598` -> v2.0) [DO FIRST]

1. Open **`https://doi.org/10.5281/zenodo.22942598`** (logs into existing record `22942599`) and click **"New version"**.
2. **Delete old v1.0 files** from the new version draft and upload these 2 fresh files from `C:\Users\maat\Documents\antigravity\werracle\release_v2\`:
   - `Werracle_EVM_AI_Oracle_Research_Paper.pdf` (7-page camera-ready v2.0 PDF)
   - `zenodo_bundle_werracle_v2.0.zip` (36 sanitized files: Solidity contracts, 40-theorem Lean 4 proofs + `CERTIFICATE.md`, 25-vector EVM gas benchmark JSON, sanitized Dec 1, 2026 OEV observatory snapshot JSON, 1,000-test sealed battery & `SEAL_MANIFEST.json`, NEAR/Aurora parity guard, LaTeX source & vector PDF figures)
3. **Metadata to paste:**
   - **Title:** `Werracle v2.0: Constant-Storage EVM Procedural Oracles, Multi-Chain OEV Surveillance, and Formally Verified Liquidation Models`
   - **Version:** `2.0.0`
   - **Publication date:** `2026-12-02`
   - **Description (copy-paste):**
     > Version 2.0 update of Werracle (Concept DOI: 10.5281/zenodo.22942598; arXiv:2609.30719; SSRN 7626279). Introduces Phase-2 WerracleTripodZMod9.sol (12-point, 3-plane Sparse Harmonic Tripod packed into a single 32-byte LSB-first PackedSeed slot using native int256 unchecked Q16.16 arithmetic), reducing pure view forward gas by 92.49% across a 25-vector Solidity 0.8.20 sweep from 226,363 ± 51 gas (v1.0) to 16,993 ± 8 gas (full warm tx: 38.5k–55.6k net gas, 4.9x–6.3x below EZKL verification). Aligns terminology with WERR-STD-2026-REV3 (FNS v4.0, arXiv:2611.32393), transparently decomposes Lean 4 formal models (13 core EVM-kernel theorems + 27 extended bio-swarm theorems locally, plus 43 companion theorems in Radar v3.0.0 [24665254] and OrakExecRV [24668311], 0 sorry), and bundles a sanitized read-only 12-chain Aave v3 (7d) & 1,344-market Morpho Blue (5.65d) OEV observatory snapshot (oev_observatory_snapshot_20261201.json; 87.2% Gate-A on L1 Morpho, 75%–85.7% SVR on Arbitrum/Base Aave). Source-available under BSL-1.1.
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
   > v2 (December 2026): Major architectural, formal-verification, and empirical update (7 pages, 3 vector figures, 4 tables). Introduces Phase-2 WerracleTripodZMod9.sol (-92.49% net gas to 16,993 +/- 8 gas), WERR-STD-2026-REV3 canonical terminology, decomposed Lean 4 formal models (13 core EVM + 27 extended local + 43 companion, 0 sorry), bit-exact PackedSeed layout, Aurora/NEAR parity, and live read-only 12-chain Aave v3 + 1,344-market Morpho Blue OEV observatory results. Replication package: https://doi.org/10.5281/zenodo.22942598
6. Wait for arXiv `v2` announcement to go live.

---

## Step 3 — SSRN Revision (`abstract=7626279`) [ALL STEPS COMPLETED — 2026-12-04]

**Status (2026-12-04):**
- Step 1 Zenodo v2.0: **PUBLISHED LIVE** — `https://doi.org/10.5281/zenodo.24732862` (Concept `10.5281/zenodo.22942598`)
- Step 2 arXiv v2 Replacement: **PUBLISHED LIVE** — `https://arxiv.org/abs/2609.30719` (`cs.CR`, `v2`)
- Step 3 SSRN `7626279`: **REVISION SUBMITTED** — `Werracle_v2.0_SSRN_7626279_CameraReady.pdf` (`CC-BY-NC-ND`, `02/12/2026`)
- Ecosystem Sync: **17 GitHub repos synced** + **Hugging Face Daily Papers (Dec 3, 3 media)** + **alphaXiv (`8/8` `my-publications`, links, AI Overview, 6:51 Audio)** completed.

Once `https://arxiv.org/abs/2609.30719` shows `v2`:
1. Open SSRN Author Dashboard -> **`Abstract ID 7626279`** -> **Revise / Upload New Version**.
2. Upload: `C:\Users\maat\Documents\antigravity\werracle\release_v2\Werracle_v2.0_SSRN_7626279_CameraReady.pdf` (`301,014` bytes, `sha256: acfeab5b32d47bf1...` — already embeds live `10.5281/zenodo.24732862` and `arXiv:2609.30719`).
3. **Title:** `Werracle v2.0: Constant-Storage EVM Procedural Oracles, Multi-Chain OEV Surveillance, and Formally Verified Liquidation Models`
4. **Authors (SSRN online ASCII):** `Volkan Dagli` (`Anadolu University`; `ITouch Systems, Cukurova University Technopark`), `Zerrin Dagli` (`Mersin University`), `Daghan Dagli` (`Toros University`).
5. **Abstract:** Copy the exact clean ASCII abstract used in `arXiv:submit/8460623`.
6. **Keywords:** `On-Chain AI, Constant-Storage Procedural Synthesis, EVM Smart Contracts, Z/9Z Modular Residue Ring, Uniswap v4 Hooks, Oracle Extractable Value (OEV), Chainlink SVR, Morpho Blue, Lean 4 Formal Verification, DeFi Security`
7. Submit revision and verify `DISTRIBUTED` status; then sync `corpus.html`, `werr.io/#corpus`, and `@pCwOrM` profile README with `10.5281/zenodo.24732862` and `arXiv:2609.30719v2`.
