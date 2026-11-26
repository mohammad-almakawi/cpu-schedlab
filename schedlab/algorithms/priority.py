"""Priority scheduling.

Owner: Aroob Alamro

Lower priority number runs first (textbook convention).
preemptive and aging are Phase 3 options.
"""

from schedlab.models import Process, Slice


def schedule(processes: list[Process], preemptive: bool = False, aging: int = 0) -> list[Slice]:
    raise NotImplementedError("Priority scheduling. is not done yet (Aroob Alamro)")
