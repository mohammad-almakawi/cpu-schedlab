"""Random workload generator (F2).

Owner: Mohammad Al-Makawi

Handy for testing: instead of typing 10 processes by hand, generate them.
Pass a seed if you want the same "random" set every time (useful when
comparing algorithms or reproducing a bug).
"""

import random

from schedlab.models import Process


def random_workload(
    count: int = 5,
    max_arrival: int = 10,
    burst_range: tuple[int, int] = (1, 10),
    priority_range: tuple[int, int] = (1, 5),
    seed: int | None = None,
) -> list[Process]:
    if not 1 <= count <= 50:
        raise ValueError("Number of processes must be between 1 and 50.")
    if burst_range[0] < 1 or burst_range[0] > burst_range[1]:
        raise ValueError("Burst range must look like (min, max) with min >= 1.")

    rng = random.Random(seed)
    processes = [
        Process(
            pid=f"P{i}",
            arrival=rng.randint(0, max_arrival),
            burst=rng.randint(*burst_range),
            priority=rng.randint(*priority_range),
        )
        for i in range(1, count + 1)
    ]
    # make sure something is ready at t=0, otherwise the chart starts with a boring idle gap
    processes[0].arrival = 0
    return processes
