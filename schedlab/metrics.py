"""Performance metrics (F9).

Owner: Aroob Alamro

scheduler.run() returns a Result that already knows, for every process,
when it first ran and when it finished, and has waiting(pid),
turnaround(pid) and response(pid). Build the averages, CPU utilization
and throughput here on top of that.
"""

from schedlab.scheduler import Result


def summary(result: Result) -> dict[str, float]:
    raise NotImplementedError("metrics are not done yet (Aroob)")
