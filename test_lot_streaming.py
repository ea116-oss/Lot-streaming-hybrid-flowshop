from lot_streaming import Job, Stage, evaluate, split_equal, compare_policies

def test_split_sums_to_quantity():
    assert sum(split_equal(120, 4)) == 120
    assert sum(split_equal(121, 4)) == 121

def test_streaming_beats_single_lot():
    job = Job("A", 120, due_date=10_000)
    stages = [Stage("S1", 0.5, setup=1.0), Stage("S2", 0.5, setup=1.0)]
    single, _, _ = evaluate(job, stages, [120])
    streamed, _, _ = evaluate(job, stages, split_equal(120, 6))
    assert streamed < single

def test_tardiness():
    job = Job("A", 10, due_date=5)
    makespan, tardiness, _ = evaluate(job, [Stage("S1", 1.0)], [10])
    assert makespan == 10 and tardiness == 5

def test_compare_sorted():
    rows = compare_policies(Job("A", 60, 80), [Stage("S1", .4, 2, 2), Stage("S2", .6, 2, 1)])
    assert rows[0]["makespan"] <= rows[-1]["makespan"] or rows[0]["tardiness"] < rows[-1]["tardiness"]
