"""First Come, First Served (non-preemptive).

Owner: Mohammad Al-Makawi

Processes run in the order they arrive. If two arrive at the same time,
the one entered first wins. Once a process gets the CPU it keeps it
until it finishes.
"""

from schedlab.models import Process, Slice


def schedule(processes: list[Process]) -> list[Slice]:
    # sorted() is stable, so ties keep the order the user typed them in
    queue = sorted(processes, key=lambda p: p.arrival)

    timeline: list[Slice] = []
    clock = 0
    for p in queue:
        if clock < p.arrival:
            # nobody is ready yet -> CPU sits idle until this one shows up
            timeline.append(Slice(None, clock, p.arrival))
            clock = p.arrival
        timeline.append(Slice(p.pid, clock, clock + p.burst))
        clock += p.burst

    return timeline
