"""Core data types shared by every part of the project.

Owner: Mohammad Al-Makawi (team leader)

Every algorithm takes a list of Process objects and returns a timeline,
which is just a list of Slice objects in time order. Keep it that way so
the GUI and metrics can work with any algorithm without special cases.
"""

from dataclasses import dataclass


@dataclass
class Process:
    """One process as the scheduler sees it (a very small PCB)."""

    pid: str
    arrival: int
    burst: int
    priority: int = 0  # lower number = higher priority (same as the textbook)

    def __post_init__(self):
        self.pid = str(self.pid).strip()
        if not self.pid:
            raise ValueError("Process ID can't be empty.")
        for name in ("arrival", "burst", "priority"):
            value = getattr(self, name)
            if isinstance(value, bool) or not isinstance(value, int):
                raise ValueError(f"{self.pid}: {name} must be a whole number, got {value!r}.")
        if self.arrival < 0:
            raise ValueError(f"{self.pid}: arrival time can't be negative.")
        if self.burst <= 0:
            raise ValueError(f"{self.pid}: burst time must be at least 1.")


@dataclass(frozen=True)
class Slice:
    """A piece of the CPU timeline. pid=None means the CPU was idle."""

    pid: str | None
    start: int
    end: int

    @property
    def length(self) -> int:
        return self.end - self.start

    @property
    def is_idle(self) -> bool:
        return self.pid is None
