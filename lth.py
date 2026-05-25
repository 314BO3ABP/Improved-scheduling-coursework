from typing import List, Tuple
from jobs import Job

def lth(jobs: List[Job]) -> Tuple[List[int], int]:
    n = len(jobs)
    remaining = set(range(n))
    schedule = []
    tau = 0
    c_max = 0
    
    while remaining:
        available = [i for i in remaining if jobs[i].r <= tau]
        
        if not available:
            min_r = min(jobs[i].r for i in remaining)
            tau = min_r
            continue

        k = max(available, key=lambda i: jobs[i].q)

        start = max(tau, jobs[k].r)
        tau = start + jobs[k].d
        c_max = max(c_max, start + jobs[k].d + jobs[k].q)

        schedule.append(k)
        remaining.remove(k)
    
    return schedule, c_max