# Data

No images are redistributed here. Both datasets are available from the ISIC Archive under CC BY-NC 4.0.

| Dataset | Role | Source | Cite |
|---|---|---|---|
| MILK10k | discovery, 5,240 lesions | https://doi.org/10.34970/648456 | MILK study team, 2025; Tschandl et al., 2026 |
| BCN20000 | confirmation, 3,576 lesions after selection | ISIC 2019 challenge, https://challenge.isic-archive.com/data/ | Hernández-Pérez et al., 2024 |

Notebook 1 downloads the files and applies the selection described in the article: one dermoscopic image per lesion, one consistent public diagnosis, and no lesion shared between the two datasets. Lesions are divided 50/10/20/20 into training, validation, calibration and test sets with seed 2027.

## Model scores in `results/finetuning/runs/`

File names are `<kind>__<cohort>__<encoder>__<run>.npz`.

* `kind`: `resample` (new bootstrap sample and new seed, 40 runs) or `seed` (only the seed is new, 10 runs)
* `cohort`: `dermoscopic` (MILK10k) or `BCN20000`

| Array | Content |
|---|---|
| `val` | scores of the validation lesions |
| `ev` | scores of the held-out lesions (calibration and test sets), in the order of the lesion table built by notebook 3 |
| `boot` | indices of the validation lesions used to set the threshold |
| `lr`, `recipe` | learning rate and training settings |

## References

* MILK study team, 2025. MILK10k [dataset]. ISIC Archive. https://doi.org/10.34970/648456
* Tschandl, P., et al., 2026. MILK10k: A hierarchical multimodal imaging-learning toolkit for diagnosing pigmented and nonpigmented skin cancer and its simulators. J. Invest. Dermatol. 146 (2), 357–364.e7. https://doi.org/10.1016/j.jid.2025.06.1594
* Hernández-Pérez, C., et al., 2024. BCN20000: Dermoscopic lesions in the wild. Sci. Data 11, 641. https://doi.org/10.1038/s41597-024-03387-w
