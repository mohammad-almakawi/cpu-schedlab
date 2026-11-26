"""Shortest Job First (non-preemptive).

Owner: Sami Al-Maaytah

When the CPU is free, pick the ready process with the smallest burst.
Ties -> earlier arrival first. Look at fcfs.py for the expected shape.
"""

from schedlab.models import Process, Slice


def schedule(processes: list[Process]) -> list[Slice]:
    raise NotImplementedError("Shortest Job First (non-preemptive). is not done yet (Sami Al-Maaytah)")
