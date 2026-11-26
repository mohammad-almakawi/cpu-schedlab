"""Round Robin.

Owner: Mohammad Al-Dalain

Each process runs for at most `quantum` units, then goes to the back
of the ready queue. switch_cost (Phase 3) adds idle time between processes
-- add it as Slice(None, start, end).
"""

from schedlab.models import Process, Slice


def schedule(processes: list[Process], quantum: int = 2, switch_cost: int = 0) -> list[Slice]:
    raise NotImplementedError("Round Robin. is not done yet (Mohammad Al-Dalain)")
