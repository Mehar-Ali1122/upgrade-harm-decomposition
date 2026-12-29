"""Recompute the main numbers of the article from the released result tables.

Usage:  python scripts/verify_numbers.py
The script stops with an error if the decomposition F = N + R - G does not hold
in a table or if a headline number differs from the value given in the article.
"""
from pathlib import Path
import pandas as pd

RES = Path(__file__).resolve().parent.parent / "results"
UP = "DINOv2 → DINOv3"
main = pd.read_csv(RES / "main/table3_decomposition_full.csv")
rep = pd.read_csv(RES / "main/table14_replication_decomposition.csv")
hyp = pd.read_csv(RES / "main/table17_hypotheses.csv")
fine = pd.read_csv(RES / "finetuning/tableF1_decomposition.csv")
h4 = pd.read_csv(RES / "finetuning/tableF2_H4.csv")

milk = main[(main.cohort == "dermoscopic") & (main.population == "cancers")]
for name, t in (("MILK10k", milk), ("BCN20000", rep), ("fine-tuning", fine)):
    gap = (t.noise + t.realloc - t.gain - t.harm).abs().max()
    assert gap < 1e-9, f"identity violated in {name}: {gap}"
    print(f"{name:12s} identity F = N + R - G holds in {len(t)} rows")


def show(label, row, expected):
    got = tuple(round(1000 * row[c], 1) for c in ("harm", "noise", "realloc"))
    share = round(100 * row.noise / (row.noise + row.realloc))
    print(f"{label:22s} newly missed {got[0]}, noise {got[1]}, reallocation {got[2]} per 1,000; N/(N+R) = {share}%")
    assert (*got, share) == expected, (label, got, share, expected)


show("MILK10k, frozen", milk[milk.upgrade == UP].iloc[0], (33.6, 25.2, 11.2, 69))
show("BCN20000, frozen", rep[rep.upgrade == UP].iloc[0], (37.5, 33.5, 14.1, 70))
ft = fine[(fine.model == "fine-tuned") & (fine.comparison == UP)].set_index("cohort")
show("MILK10k, fine-tuned", ft.loc["dermoscopic"], (29.1, 29.2, 3.7, 89))
show("BCN20000, fine-tuned", ft.loc["BCN20000"], (35.4, 35.7, 2.4, 94))
print("\nRegistered hypotheses (per 1,000 cancers)")
for t in (hyp[hyp.cohort == "BCN20000"], h4):
    for _, r in t.iterrows():
        print(f"  {r.iloc[0] if 'id' not in r else r.id}: {1000*r.est:.1f} ({1000*r.lo:.1f} to {1000*r.hi:.1f})")
print("\nAll checks passed.")
