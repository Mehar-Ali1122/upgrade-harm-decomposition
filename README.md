# Upgrade or retraining noise? Why cancers are newly missed when a medical foundation model is replaced

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25747352.svg)](https://doi.org/10.5281/zenodo.25747352)

Code, result tables, model scores and figures for the study of the same name.

Mehar Ali, Saira Khan, Muhammad Zain Khan

## Summary

When the foundation model behind a diagnostic classifier is replaced, some cancers that the old version caught are missed by the new one, even at the same target sensitivity. A before-and-after comparison blames the upgrade for all of them. Retraining the old model also changes which cancers are missed.

The **Upgrade Harm Decomposition** separates these causes. For a patient with cancer, let *p* and *q* be the probabilities, over retrainings, that the old and the new version catch the cancer. Then

$$p(1-q)=\tfrac12\left[p(1-p)+q(1-q)\right]+\tfrac12(p-q)^2-\tfrac12(q-p)$$

Averaged over patients this reads *F* = *N* + *R* − *G*: newly missed cancers = retraining noise + reallocation between patients − half the change in sensitivity. All terms are estimated without bias from repeated retrainings.

## Main results (DINOv2 replaced by DINOv3, target sensitivity 90%)

Values are per 1,000 cancers.

| Dataset | Encoder | Newly missed, *F* | Noise, *N* | Reallocation, *R* | *N*/(*N* + *R*) |
|---|---|---|---|---|---|
| MILK10k (discovery) | frozen | 33.6 | 25.2 | 11.2 | 69% |
| BCN20000 (confirmation) | frozen | 37.5 | 33.5 | 14.1 | 70% |
| MILK10k | fine-tuned | 29.1 | 29.2 | 3.7 | 89% |
| BCN20000 | fine-tuned | 35.4 | 35.7 | 2.4 | 94% |

Five hypotheses were registered before the data concerned were analysed, and all five were supported:

| | Hypothesis | Registration |
|---|---|---|
| H1 | Retraining noise explains more than half of newly missed cancers | https://osf.io/zfs38 |
| H2 | Reallocation is larger in melanoma than in basal cell carcinoma | https://osf.io/zfs38 |
| H3 | Averaging ten retrained models lowers the rate of newly missed cancers | https://osf.io/zfs38 |
| H4a, H4b | With fully fine-tuned encoders, noise is larger than reallocation (BCN20000, MILK10k) | https://osf.io/2mg57 |

**Limits.** All images show skin lesions. The rule for harm beyond retraining that was set in advance for MILK10k was not met. The analysis of MILK10k with frozen encoders was not registered, and the share *N*/(*N* + *R*) was introduced after the first registered results were known. This is research code and not a medical device.

![Fig. 1. Worked example](figures/Fig1.png)

*Fig. 1. Worked example (constructed, not study data): 100 cancers before and after an upgrade.*

![Fig. 10. Frozen and fine-tuned encoders](figures/Fig10.png)

*Fig. 10. Newly missed cancers and the share due to retraining noise with frozen and fully fine-tuned encoders.*

## Repository layout

```
notebooks/
  1_main_study.ipynb     frozen encoders: MILK10k, then the registered test on BCN20000
  2_robustness.ipynb     exploratory checks: separate training sets, other splits, neural classifier, melanoma difficulty
  3_finetuning.ipynb     registered experiment with fully fine-tuned DINOv2 and DINOv3
results/
  main/, robustness/, finetuning/     result tables written by the notebooks (.csv)
  finetuning/runs/                    scores of the 200 fine-tuned models (.npz)
figures/                              figures of the article and its supplement (600 dpi)
scripts/verify_numbers.py             recomputes the main numbers from the tables
environment/                          software versions and settings of the reported runs
RESULTS.md                            which file each table and figure comes from
DATA.md                               how to obtain the datasets, and their licences
```

## How to run

Quick check without images or a GPU:

```
pip install pandas
python scripts/verify_numbers.py
```

Full run on Google Colab with a GPU (the reported runs used an NVIDIA A100). Run the notebooks in the order 1, 2, 3, because notebooks 2 and 3 read the encoder features saved by notebook 1. Notebook 1 downloads the images from the ISIC Archive. DermLIP must first be unlocked on its Hugging Face page, with a read token stored in Colab Secrets as `HF_TOKEN`.

## Notes

* **Image outputs were removed** from the notebooks, because some of them show clinical photographs. The printed results are those of the reported runs. Fig. 3 and Fig. S8 of the article contain such photographs and are not included here either.
* **Names.** In the notebooks, "flips" are newly missed cancers, "½ reallocation" is *R*, "accuracy change" is the change in sensitivity, and the cohort `dermoscopic` is MILK10k.
* **Frozen encoders.** The single retrained classifiers are not stored. Notebook 1 reproduces them from fixed random seeds.
* **Explanations in the notebooks** were written before the runs and before the final literature search. Where they differ from the article, the article applies. One example: notebook 1 says that the choice of threshold is often the largest part of the noise, but the results show that it is the training sample.
* Some axis labels and panel titles were edited for the article. The data in the figures are those of the notebooks.

## Citation

Please cite the archived release, https://doi.org/10.5281/zenodo.25747352 (see [CITATION.cff](CITATION.cff)), and the datasets listed in [DATA.md](DATA.md).

## Licence

Code: MIT, see [LICENSE](LICENSE). Tables, figures and model scores: CC BY-NC 4.0, in line with the licence of the image datasets.
