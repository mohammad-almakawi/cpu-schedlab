# CPU SchedLab

[![tests](https://github.com/mohammad-almakawi/cpu-schedlab/actions/workflows/tests.yml/badge.svg)](https://github.com/mohammad-almakawi/cpu-schedlab/actions/workflows/tests.yml)
![python](https://img.shields.io/badge/python-3.12-blue)
![license](https://img.shields.io/badge/license-MIT-green)

A small simulator that shows how an operating system decides which process gets the CPU next.
You give it a list of processes, pick an algorithm, and it builds the timeline (Gantt chart)
and works out waiting, turnaround and response times.

Operating Systems (2211431) project · Mutah University · Dr. Wafa Altarawneh
Team **Kernel Crew**

```
== FCFS ==
|    P1    |  P2  | P3 |
0          5      8    9

average waiting time: 3.33
```

## Algorithms

| Algorithm | Type | Status |
|---|---|---|
| FCFS | non-preemptive | ✅ done |
| SJF | non-preemptive | 🚧 in progress |
| SRTF | preemptive | 🚧 in progress |
| Round Robin | preemptive, time quantum | 🚧 in progress |
| Priority (+ aging) | both | 🚧 in progress |

## Run it

Needs Python 3.12+.

```bash
git clone https://github.com/mohammad-almakawi/cpu-schedlab.git
cd cpu-schedlab
python main.py                    # example from our proposal
python main.py --random 8         # 8 random processes
python -m unittest                # tests
```

The GUI (Tkinter) is on the way. For now `main.py` prints a text Gantt chart.

## How the code is laid out

```
schedlab/
  models.py          Process (our mini PCB) and Slice (one block of the timeline)
  scheduler.py       core: checks input, runs an algorithm, checks the result
  workload.py        random process generator
  metrics.py         averages, CPU utilization, throughput
  gui.py             Tkinter window + Gantt chart
  algorithms/
    fcfs.py  sjf.py  srtf.py  round_robin.py  priority.py
tests/
main.py
```

Every algorithm is one file with one function:

```python
def schedule(processes: list[Process], **options) -> list[Slice]
```

It gets a list of processes and returns the timeline. That's the whole contract,
so everyone can build and test their part alone and the GUI works with all of them the same way.
`scheduler.run()` also double-checks every timeline (no overlaps, every process gets exactly its burst,
nothing runs before it arrives), so a bug in an algorithm shows up as an error instead of a wrong chart.

## Team

| | Part |
|---|---|
| **Mohammad Al-Makawi** (lead) | core engine, process input, FCFS, random workload, integration |
| Sami Al-Maaytah | SJF, SRTF |
| Mohammad Al-Dalain | Round Robin, context-switch cost, comparison |
| Aroob Alamro | Priority + aging, metrics |
| Sara Almajali | GUI, Gantt chart |

## Working on this repo (team)

1. Don't push to `main` directly. Make a branch for your part:
   `git checkout -b sami/sjf`
2. Write your algorithm in your file and add a test in `tests/` (copy `test_fcfs.py` as a start).
   Use at least one example we solved by hand in the lectures.
3. `python -m unittest` must pass.
4. Open a pull request and I'll merge it.

## License

MIT. See [LICENSE](LICENSE).
