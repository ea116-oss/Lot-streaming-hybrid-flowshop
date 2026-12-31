# Lot Streaming in Hybrid Flow Shops — Variable Sub-Lot Sizes

Research code by **Enas Ahmed Zaky Ahmed** (PhD, Production Engineering and Design),
companion to published work on lot streaming with variable sub-lot sizes and
eligible parallel machines.

> The question: if a production lot can be split into sub-lots that move to the
> next stage before the whole lot finishes, how should it be split — and what
> does that decision cost or save in **makespan** and **tardiness**?

## Why this matters
Lot size is usually treated as fixed. Treating the **sub-lot split as a decision
variable** lets downstream stages start earlier, overlapping work across stages.
Success is measured the way operations managers measure it: earlier completion
and fewer late orders — not model fit alone. The same decision logic extends to
production and replenishment policies under uncertain demand: split, release,
and allocate scarce capacity where it improves cost and service.

## What the code does
- Models a hybrid flow shop: stages in sequence, eligible parallel machines per stage
- Evaluates a sub-lot split (setup per sub-lot + unit processing time)
- Compares policies: single lot (no streaming baseline), equal, front-loaded,
  and back-loaded splits, ranked by tardiness then makespan

## Run it
```bash
python run_example.py
python -m pytest -q
```
No dependencies — pure Python 3.

## Example output
```
policy                       sub-lots                      makespan  tardiness
back_loaded x6               [6, 11, 17, 23, 29, 34]          75.20       0.00
equal x6                     [20, 20, 20, 20, 20, 20]         76.00       0.00
equal x5                     [24, 24, 24, 24, 24]             79.70       0.00
back_loaded x5               [8, 16, 24, 32, 40]              81.10       0.00
equal x4                     [30, 30, 30, 30]                 83.00       0.00
back_loaded x4               [12, 24, 36, 48]                 85.30       0.00
front_loaded x6              [34, 29, 23, 17, 11, 6]          87.40       0.00
front_loaded x5              [40, 32, 24, 16, 8]              92.50       0.00
equal x3                     [40, 40, 40]                     93.50       0.00
front_loaded x4              [48, 36, 24, 12]                 99.80       4.80
back_loaded x3               [20, 40, 60]                    100.50       5.50
equal x2                     [60, 60]                        110.00      15.00
front_loaded x3              [60, 40, 20]                    111.50      16.50
back_loaded x2               [40, 80]                        118.50      23.50
front_loaded x2              [80, 40]                        132.00      37.00
single_lot (no streaming)    [120]                           174.50      79.50
```

## Related publications
- *Machine Learning Analysis of Lot Streaming Hybrid Flow Shop Scheduling with
  Variable Sub-lot Sizes: Impacts on Makespan and Tardiness* — Springer Nature, 2026
- *Lot Streaming of Hybrid Flowshops with Variable Lot Sizes and Eligible Machines*
  — International Journal of Industrial and Systems Engineering, 2021 (Scopus Q2)
- *Studying the Influence of Variable Sub-Lot Sizes on Hybrid Flowshop with
  Unrelated Eligible Parallel Machines* — IJMPERD, 2021 (Scopus Q3)
- PhD dissertation: *Optimization of Resources and Workload Control in
  Make-to-Order Manufacturing Systems*, Minia University, 2021

## Contact
ea116@fayoum.edu.eg
