"""Scheduler core: runs any algorithm and collects the raw results.

Owner: Mohammad Al-Makawi (team leader)

This is the one place the GUI talks to. It checks the input, calls the
chosen algorithm, cleans up the timeline and records when every process
started and finished. Averages and charts are built on top of this in
metrics.py and gui.py.

Adding a new algorithm = put a file in algorithms/ with a
schedule(processes, **options) function and register it in ALGORITHMS.
"""

from dataclasses import dataclass, field
from importlib import import_module

from schedlab.models import Process, Slice

# name shown in the GUI -> module in schedlab/algorithms/
ALGORITHMS = {
    "FCFS": "fcfs",
    "SJF": "sjf",
    "SRTF": "srtf",
    "Round Robin": "round_robin",
    "Priority": "priority",
}


@dataclass
class Result:
    algorithm: str
    processes: list[Process]
    timeline: list[Slice]
    first_start: dict[str, int] = field(default_factory=dict)  # first time on the CPU
    completion: dict[str, int] = field(default_factory=dict)   # time it finished

    def turnaround(self, pid: str) -> int:
        return self.completion[pid] - self._get(pid).arrival

    def waiting(self, pid: str) -> int:
        return self.turnaround(pid) - self._get(pid).burst

    def response(self, pid: str) -> int:
        return self.first_start[pid] - self._get(pid).arrival

    def _get(self, pid: str) -> Process:
        return next(p for p in self.processes if p.pid == pid)


def run(algorithm: str, processes: list[Process], **options) -> Result:
    if algorithm not in ALGORITHMS:
        raise ValueError(f"Unknown algorithm '{algorithm}'. Pick one of: {', '.join(ALGORITHMS)}")
    _check(processes)

    module = import_module(f"schedlab.algorithms.{ALGORITHMS[algorithm]}")
    # algorithms get copies so they can't mess up the user's table by accident
    work = [Process(p.pid, p.arrival, p.burst, p.priority) for p in processes]
    timeline = _merge(module.schedule(work, **options))

    result = Result(algorithm, list(processes), timeline)
    for s in timeline:
        if s.is_idle:
            continue
        result.first_start.setdefault(s.pid, s.start)
        result.completion[s.pid] = s.end

    _verify(result)
    return result


def available() -> list[str]:
    """Algorithms that are actually implemented right now."""
    ready = []
    for name, module in ALGORITHMS.items():
        try:
            fn = import_module(f"schedlab.algorithms.{module}").schedule
            fn([Process("probe", 0, 1)])
            ready.append(name)
        except NotImplementedError:
            pass
    return ready


def _check(processes: list[Process]) -> None:
    if not processes:
        raise ValueError("Add at least one process first.")
    seen = set()
    for p in processes:
        if p.pid in seen:
            raise ValueError(f"Process ID '{p.pid}' is used twice.")
        seen.add(p.pid)


def _merge(timeline: list[Slice]) -> list[Slice]:
    """Join back-to-back slices of the same process (P1 0-2 + P1 2-5 -> P1 0-5)."""
    merged: list[Slice] = []
    for s in timeline:
        if s.length <= 0:
            continue
        if merged and merged[-1].pid == s.pid and merged[-1].end == s.start:
            merged[-1] = Slice(s.pid, merged[-1].start, s.end)
        else:
            merged.append(s)
    return merged


def _verify(result: Result) -> None:
    """Catch broken algorithms early instead of drawing a wrong chart."""
    ran = {p.pid: 0 for p in result.processes}
    prev_end = 0
    for s in result.timeline:
        if s.start < prev_end:
            raise RuntimeError(f"{result.algorithm}: slices overlap at t={s.start}")
        prev_end = s.end
        if not s.is_idle:
            ran[s.pid] += s.length
    for p in result.processes:
        if ran[p.pid] != p.burst:
            raise RuntimeError(
                f"{result.algorithm}: {p.pid} ran {ran[p.pid]} units but needs {p.burst}"
            )
        if result.first_start[p.pid] < p.arrival:
            raise RuntimeError(f"{result.algorithm}: {p.pid} ran before it arrived")
