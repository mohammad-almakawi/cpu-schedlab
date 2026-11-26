"""Quick text version of the simulator until the GUI is ready.

    python main.py                 # the 3-process example from our proposal
    python main.py --random 6      # random workload
    python main.py --random 6 --seed 42
"""

import argparse

from schedlab import scheduler
from schedlab.models import Process
from schedlab.workload import random_workload

EXAMPLE = [Process("P1", 0, 5), Process("P2", 1, 3), Process("P3", 2, 1)]


def text_gantt(result: scheduler.Result) -> str:
    bar, ticks = "|", "0"
    for s in result.timeline:
        label = (s.pid or "idle").center(max(len(s.pid or "idle") + 2, s.length * 2))
        bar += label + "|"
        ticks += str(s.end).rjust(len(label) + 1)
    return f"{bar}\n{ticks}"


def report(result: scheduler.Result) -> None:
    print(f"\n== {result.algorithm} ==")
    print(text_gantt(result))
    print(f"\n{'PID':<6}{'Arr':>5}{'Burst':>7}{'Done':>6}{'Wait':>6}{'TAT':>6}{'Resp':>6}")
    for p in result.processes:
        print(f"{p.pid:<6}{p.arrival:>5}{p.burst:>7}{result.completion[p.pid]:>6}"
              f"{result.waiting(p.pid):>6}{result.turnaround(p.pid):>6}{result.response(p.pid):>6}")
    n = len(result.processes)
    avg_wait = sum(result.waiting(p.pid) for p in result.processes) / n
    print(f"\naverage waiting time: {avg_wait:.2f}")


def main() -> None:
    ap = argparse.ArgumentParser(description="CPU SchedLab (text mode)")
    ap.add_argument("--random", type=int, metavar="N", help="generate N random processes")
    ap.add_argument("--seed", type=int)
    args = ap.parse_args()

    processes = random_workload(args.random, seed=args.seed) if args.random else EXAMPLE
    for name in scheduler.available():
        report(scheduler.run(name, processes))


if __name__ == "__main__":
    main()
