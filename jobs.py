from dataclasses import dataclass
from typing import List

@dataclass
class Job:
    id: int
    r: int
    d: int
    q: int

@dataclass
class Node:
    """Узел дерева поиска в B&B"""
    scheduled: List[int]          # порядок уже назначенных работ
    tau: int                      # текущее время
    remaining_indices: List[int]  # индексы ещё не назначенных работ
    lb: float                     # нижняя граница
    depth: int                    # глубина = len(scheduled)