from jobs import Job
from lth import lth
from mlth import mlth
from bnb import branch_and_bound_bfs, branch_and_bound_cbfs
from typing import List

def run_experiment(jobs: List[Job], name: str):
    """Запускает LTH, MLTH, B&B (BFS и CBFS) на одном примере"""
    print(f"\n{'='*50}")
    print(f"Пример: {name}")
    print(f"{'='*50}")
    
    # Вывод исходных данных
    print("\nРаботы (id: r, d, q):")
    for job in jobs:
        print(f"  {job.id}: r={job.r}, d={job.d}, q={job.q}")
    
    # LTH
    sched_lth, cmax_lth = lth(jobs)
    print(f"\nLTH: расписание {sched_lth}, C_max = {cmax_lth}")
    
    # MLTH
    sched_mlth, cmax_mlth = mlth(jobs)
    print(f"MLTH: расписание {sched_mlth}, C_max = {cmax_mlth}")
    
    # B&B с BFS (с использованием MLTH)
    ub_bfs, iter_bfs, maxq_bfs = branch_and_bound_bfs(jobs, mlth)
    print(f"\nB&B + BFS: C_max = {ub_bfs}, итераций = {iter_bfs}, max_queue = {maxq_bfs}")
    
    # B&B с CBFS
    ub_cbfs, iter_cbfs, maxq_cbfs = branch_and_bound_cbfs(jobs, mlth)
    print(f"B&B + CBFS: C_max = {ub_cbfs}, итераций = {iter_cbfs}, max_queue = {maxq_cbfs}")


if __name__ == "__main__":
    # Пример 1: базовый
    jobs1 = [
        Job(0, 0, 5, 10),
        Job(1, 0, 3, 20),
        Job(2, 8, 4, 5),
    ]
    
    # Пример 2: где MLTH выигрывает
    jobs2 = [
        Job(0, 0, 100, 1),
        Job(1, 10, 1, 100),
    ]
    
    # Пример 3: три работы, где MLTH выигрывает
    jobs3 = [
        Job(0, 0, 100, 1),
        Job(1, 10, 1, 100),
        Job(2, 20, 1, 50),
    ]
    
    run_experiment(jobs1, "Три работы (базовый)")
    run_experiment(jobs2, "Две работы: выигрыш MLTH над LTH")
    run_experiment(jobs3, "Три работы: ожидание будущей")

    # Пример 4: 50 случайных работ
    n=50; k=25; d_max=50
    q_max = r_max = int((1 / 50) * n * k * d_max) # Формула из статьи
    jobs4 = []
    for i in range(n):
        r = random.randint(1, r_max)
        d = random.randint(1, d_max)
        q = random.randint(1, q_max)
        jobs4.append(Job(i, r, d, q))

    run_experiment(jobs4, "50 работ ")
