from lot_streaming import Job, Stage, compare_policies

job = Job(name="Order-A", quantity=120, due_date=95)
stages = [
    Stage("Cutting",  unit_time=0.40, setup=2.0, machines=2),
    Stage("Machining", unit_time=0.70, setup=3.0, machines=2),
    Stage("Assembly", unit_time=0.30, setup=1.5, machines=1),
]

print(f"{'policy':28s} {'sub-lots':28s} {'makespan':>9s} {'tardiness':>10s}")
for r in compare_policies(job, stages):
    print(f"{r['policy']:28s} {str(r['sub_lots']):28s} {r['makespan']:9.2f} {r['tardiness']:10.2f}")
