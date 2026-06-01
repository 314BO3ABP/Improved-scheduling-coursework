import time
from jobs import Job
from lth import lth
from mlth import mlth


def read_jobs_from_file(file):
    with open(file) as f:
        n = int(f.readline())
        return [Job(i, *map(int, f.readline().split())) for i in range(n)]

jobs = read_jobs_from_file("sample29.txt")
n = len(jobs)

# LTH
start = time.time()
sched_lth, cmax_lth = lth(jobs)
time_lth = time.time() - start
print(f"LTH: C_max = {cmax_lth}, время = {time_lth:.4f} сек")

# MLTH
start = time.time()
sched_mlth, cmax_mlth = mlth(jobs)
time_mlth = time.time() - start
print(f"MLTH: C_max = {cmax_mlth}, время = {time_mlth:.4f} сек")