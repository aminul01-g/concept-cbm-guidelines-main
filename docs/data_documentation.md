# Data Documentation

## Datasets (not redistributed)

- **Derm7pt** (Kawahara et al., 2019): 1,011 dermoscopic cases with binary melanoma
  label and seven 3-level seven-point-checklist concept annotations. Obtained from
  the original distributors under research terms; stored locally at
  `data/Derm7pt/release_v0/` (gitignored, never tracked).
- **PH²** (Mendonça et al., 2013): 200 cases (40 melanoma), used only for
  prior-session transfer/consistency checks; local mirror `data/PH2/` (gitignored).

## Pools used in this study (tracked manifests in `data/manifests/`)

- **Pre-filter pool (n=609):** official Derm7pt train+validation (616 cases) minus
  7 non-dermoscopic images (PD-06 rule in `split_summary.json`); 149 melanoma (24.5%).
- **Filtered pool (n=534, primary as inherited):** asymmetric inconsistency filter
  additionally removes 75 non-melanoma cases whose concept profiles conflict with
  their label; 149 melanoma retained (27.9%). **Label-dependent filtering** — the
  pool is not a representative clinical sample. The Cycle-2 unfiltered-pool analysis
  (E3) quantifies this effect.
- Official test (n=393 reported; 80-case project split) was used repeatedly during
  earlier debugging and is reporting-only; no Cycle-2 claim uses it.

## Privacy / identifiers

Derm7pt has **no patient identifiers**. The filename prefix is a diagnosis-coded
source directory (33 prefixes in the filtered pool, 9 single-class), used only as a
grouping proxy for cross-validation — it is not a patient or site ID, and
patient-level independence cannot be verified from this dataset.

## Feature caches (gitignored local inputs)

`data/features/` holds frozen ResNet-50 (2,048-d) and DermLIP ViT-B/16 (512-d)
features plus layer-ablation derivatives. DermLIP-derived features embed
`licence = research-use-only` and must not be redistributed. CLIP ViT-B/16 features
are tracked under `experiments/clip_encoder_evaluation/` with a permissive-use
assertion in-file (verify against the OpenCLIP registry before redistribution).
See `NOTICE.md` for the full licensing separation.
