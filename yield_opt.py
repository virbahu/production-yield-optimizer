import numpy as np

def calculate_oee(availability, performance, quality):
    """Overall Equipment Effectiveness calculation."""
    oee = availability * performance * quality
    world_class = oee >= 0.85
    return {"oee": round(oee * 100, 1), "availability": round(availability * 100, 1),
            "performance": round(performance * 100, 1), "quality": round(quality * 100, 1),
            "world_class": world_class, "gap_to_wc": round(max(0, 85 - oee * 100), 1)}

def simulate_production(n_jobs, n_machines, processing_times, seed=42):
    """Production scheduling simulation with makespan calculation."""
    rng = np.random.default_rng(seed)
    machine_avail = np.zeros(n_machines)
    schedule = []
    for j in range(n_jobs):
        m = np.argmin(machine_avail)
        pt = processing_times[j] * rng.uniform(0.9, 1.1)
        start = machine_avail[m]
        end = start + pt
        machine_avail[m] = end
        schedule.append({"job": j+1, "machine": m+1, "start": round(start, 1), "end": round(end, 1)})
    makespan = max(s["end"] for s in schedule)
    utilization = [round(sum(s["end"]-s["start"] for s in schedule if s["machine"]==m+1)/makespan*100, 1) for m in range(n_machines)]
    return {"makespan": round(makespan, 1), "utilization": utilization, "schedule": schedule[:10]}

if __name__ == "__main__":
    print("OEE:", calculate_oee(0.90, 0.85, 0.95))
    rng = np.random.default_rng(42)
    result = simulate_production(20, 4, rng.uniform(5, 25, 20))
    print(f"Makespan: {result['makespan']} | Utilization: {result['utilization']}")
