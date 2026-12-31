"""Lot streaming in a hybrid flow shop with variable sub-lot sizes.

Research code companion to work on lot streaming with variable sub-lot
sizes and eligible parallel machines, evaluating policies by makespan
and total tardiness -- operational outcomes, not model fit alone.

Model
-----
- A job (lot) of Q units passes through stages in order.
- At each stage, one of the eligible parallel machines processes it.
- The lot may be split into sub-lots; a sub-lot can move to the next
  stage as soon as it finishes the current one (lot streaming), so
  stages overlap instead of waiting for the whole lot.
- Processing time of a sub-lot = setup (per sub-lot, per stage)
  + unit_time[stage] * sub_lot_size.

This module evaluates a given sub-lot split and searches over splits
(equal, front-loaded, back-loaded, and single-lot baselines) to show
how the split decision changes makespan and tardiness.
"""
from dataclasses import dataclass


@dataclass
class Job:
    name: str
    quantity: int
    due_date: float


@dataclass
class Stage:
    name: str
    unit_time: float      # time per unit
    setup: float = 0.0    # setup per sub-lot
    machines: int = 1     # eligible parallel machines


def split_equal(quantity, k):
    base, rem = divmod(quantity, k)
    return [base + (1 if i < rem else 0) for i in range(k) if base + (1 if i < rem else 0) > 0]


def split_front_loaded(quantity, k):
    """Larger sub-lots first: downstream stages start early with big pieces."""
    weights = list(range(k, 0, -1))
    return _split_by_weights(quantity, weights)


def split_back_loaded(quantity, k):
    weights = list(range(1, k + 1))
    return _split_by_weights(quantity, weights)


def _split_by_weights(quantity, weights):
    total = sum(weights)
    raw = [quantity * w / total for w in weights]
    sizes = [max(1, int(round(r))) for r in raw]
    while sum(sizes) > quantity:
        i = sizes.index(max(sizes)); sizes[i] -= 1
    while sum(sizes) < quantity:
        i = sizes.index(min(sizes)); sizes[i] += 1
    return [s for s in sizes if s > 0]


def evaluate(job, stages, sub_lots):
    """Return (makespan, tardiness, schedule) for one job and split.

    Greedy earliest-available eligible machine at each stage; sub-lots
    keep their order (permutation schedule).
    """
    machine_free = [[0.0] * s.machines for s in stages]
    ready = [0.0] * len(sub_lots)   # when each sub-lot leaves previous stage
    schedule = []
    for si, stage in enumerate(stages):
        for li, size in enumerate(sub_lots):
            m = min(range(stage.machines), key=lambda i: machine_free[si][i])
            start = max(ready[li], machine_free[si][m])
            finish = start + stage.setup + stage.unit_time * size
            machine_free[si][m] = finish
            ready[li] = finish
            schedule.append((job.name, stage.name, li, size, m, round(start, 2), round(finish, 2)))
    makespan = max(ready)
    tardiness = max(0.0, makespan - job.due_date)
    return makespan, tardiness, schedule


def compare_policies(job, stages, max_sub_lots=6):
    """Compare split policies against the no-streaming baseline."""
    policies = {"single_lot (no streaming)": [job.quantity]}
    for k in range(2, max_sub_lots + 1):
        policies[f"equal x{k}"] = split_equal(job.quantity, k)
        policies[f"front_loaded x{k}"] = split_front_loaded(job.quantity, k)
        policies[f"back_loaded x{k}"] = split_back_loaded(job.quantity, k)
    rows = []
    for name, split in policies.items():
        makespan, tardiness, _ = evaluate(job, stages, split)
        rows.append({"policy": name, "sub_lots": split,
                     "makespan": round(makespan, 2), "tardiness": round(tardiness, 2)})
    return sorted(rows, key=lambda r: (r["tardiness"], r["makespan"]))
