# Major Project Midterm Progress Report

Follows the DPC guidelines: Cover Page, Abstract, Table of Contents, Objectives,
Methodology, Results and Analysis, Remaining Work, with the emphasis on Results
and Analysis. Abstract is 196 words; every major section starts on a new page.
Effective length: 22 numbered pages (limit is 25).

Design and styling are inherited unchanged from `../progress-report`.

Source findings: `a.pdf`.

## Build

```
latexmk -pdf -interaction=nonstopmode main.tex
latexmk -pdf -pvc -interaction=nonstopmode main.tex   # watch mode
latexmk -c main.tex                                    # clean aux files
```

## Figures

All figures in `images/results/` are generated from the measured values by
`scripts/generate_figures.py` (matplotlib, Arial):

```
python3 scripts/generate_figures.py
```
