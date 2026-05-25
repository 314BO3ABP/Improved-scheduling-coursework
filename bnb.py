from typing import List, Tuple
import heapq
from jobs import Job, Node

def compute_lb(scheduled: List[int], tau: int, remaining_indices: List[int], jobs: List[Job]) -> float:
    if not remaining_indices: return tau
    
    min_r = min(jobs[i].r for i in remaining_indices)
    sum_d = sum(jobs[i].d for i in remaining_indices)
    max_q = max(jobs[i].q for i in remaining_indices)
    
    return max(tau, min_r + sum_d + max_q)


def branch_and_bound_bfs(jobs: List[Job], heuristic) -> Tuple[int, int, int]:
    n = len(jobs)
    
    _, ub = heuristic(jobs)
    iterations = 0
    max_queue_size = 0
    
    root = Node(
        scheduled=[],
        tau=0,
        remaining_indices=list(range(n)),
        lb=compute_lb([], 0, list(range(n)), jobs),
        depth=0
    )
    
    queue = []
    node_counter = 0
    heapq.heappush(queue, (root.lb, node_counter, root))
    
    while queue:
        iterations += 1
        max_queue_size = max(max_queue_size, len(queue))
        
        lb, _, node = heapq.heappop(queue)
        
        # Отсечение
        if lb >= ub: continue
        
        # Когда полное расписание составленно, считаем для него c_max и пересчитываем ub
        if not node.remaining_indices:
            tau = 0
            c_max = 0
            for i in node.scheduled:
                start = max(tau, jobs[i].r)
                tau = start + jobs[i].d
                c_max = max(c_max, start + jobs[i].d + jobs[i].q)
            ub = min(ub, c_max)
            continue
        
        # Ветвление: создаём детей для каждой оставшейся работы
        for j in node.remaining_indices:
            new_scheduled = node.scheduled + [j]
            new_remaining = [i for i in node.remaining_indices if i != j]
            new_tau = max(node.tau, jobs[j].r) + jobs[j].d
            new_lb = compute_lb(new_scheduled, new_tau, new_remaining, jobs)

            # Отсечение
            if new_lb >= ub: continue
            
            node_counter += 1
            child = Node(
                scheduled=new_scheduled,
                tau=new_tau,
                remaining_indices=new_remaining,
                lb=new_lb,
                depth=node.depth + 1
            )
            heapq.heappush(queue, (new_lb, node_counter, child))
    
    return ub, iterations, max_queue_size


def branch_and_bound_cbfs(jobs: List[Job], heuristic) -> Tuple[int, int, int]:
    n = len(jobs)
    
    _, ub = heuristic(jobs)
    iterations = 0
    max_queue_size = 0
    
    contours = [[] for _ in range(n + 1)]
    node_counter = 0
    
    root = Node(
        scheduled=[],
        tau=0,
        remaining_indices=list(range(n)),
        lb=compute_lb([], 0, list(range(n)), jobs),
        depth=0
    )
    heapq.heappush(contours[0], (root.lb, node_counter, root))
    
    current_contour = 0
    total_nodes = 1
    
    while total_nodes > 0:
        iterations += 1
        
        # Найти следующий непустой контур (начиная с current_contour)
        while current_contour <= n and not contours[current_contour]:
            current_contour += 1
        if current_contour > n:
            current_contour = 0
            continue
        
        # Взять лучший узел из текущего контура
        lb, _, node = heapq.heappop(contours[current_contour])
        total_nodes -= 1
        
        max_queue_size = max(max_queue_size, 
                              sum(len(q) for q in contours))
        
        if lb >= ub:continue
        
        # Полное расписание:
        if not node.remaining_indices:
            tau = 0
            c_max = 0
            for i in node.scheduled:
                s = max(tau, jobs[i].r)
                tau = s + jobs[i].d
                c_max = max(c_max, s + jobs[i].d + jobs[i].q)
            if c_max < ub:
                ub = c_max
            continue
        
        # Ветвление
        for j in node.remaining_indices:
            new_scheduled = node.scheduled + [j]
            new_remaining = [i for i in node.remaining_indices if i != j]
            new_tau = max(node.tau, jobs[j].r) + jobs[j].d
            new_lb = compute_lb(new_scheduled, new_tau, new_remaining, jobs)
            
            if new_lb >= ub: continue
            
            node_counter += 1
            child = Node(
                scheduled=new_scheduled,
                tau=new_tau,
                remaining_indices=new_remaining,
                lb=new_lb,
                depth=node.depth + 1
            )
            heapq.heappush(contours[node.depth + 1], 
                          (new_lb, node_counter, child))
            total_nodes += 1
        
        # Переход к следующему контуру
        current_contour = (current_contour + 1) % (n + 1)
    
    return ub, iterations, max_queue_size