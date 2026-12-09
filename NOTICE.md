# NOTICE — licensing separation

This repository contains code, experiment scripts, result artifacts, audit
documents, and manuscripts authored for the Concept-CBM Guidelines project.
Licences differ by component:

| Component | Terms |
|---|---|
| Code and authored text (this repo, unless a file states otherwise) | MIT License (see `LICENSE`) |
| Derm7pt images and metadata (`data/Derm7pt/`, gitignored, not redistributed) | Original Derm7pt research terms (Kawahara et al.) — research use; do not redistribute via this repo |
| PH² images/metadata (`data/PH2/`, gitignored, not redistributed) | Original PH² research/education terms — redistribution restricted |
| DermLIP-derived features (`data/features/derivatives/`, gitignored) | Research-use-only (embedded `licence` field in the feature file). Sensitivity analyses only; never a primary redistributable artifact |
| ResNet-50 features | Regenerable from public Derm7pt images with standard ImageNet weights |
| CLIP ViT-B/16 features (`experiments/clip_encoder_evaluation/*.npz`) | Derived from permissive OpenCLIP weights as recorded in the feature file; verify against the current OpenCLIP model registry before redistribution |

No file in this repository grants rights over Derm7pt, PH², or DermLIP
material. Absence of a `data/` path in git history is deliberate (see
`.gitignore`).
