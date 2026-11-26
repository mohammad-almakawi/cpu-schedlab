import unittest

from schedlab import scheduler
from schedlab.models import Process, Slice
from schedlab.workload import random_workload


class FCFSTest(unittest.TestCase):
    def test_example_from_proposal(self):
        # same example as page 3 of the Phase 1 PDF -> avg waiting 3.33
        ps = [Process("P1", 0, 5), Process("P2", 1, 3), Process("P3", 2, 1)]
        r = scheduler.run("FCFS", ps)
        self.assertEqual(r.timeline, [Slice("P1", 0, 5), Slice("P2", 5, 8), Slice("P3", 8, 9)])
        self.assertEqual([r.waiting(p.pid) for p in ps], [0, 4, 6])
        self.assertAlmostEqual(sum(r.waiting(p.pid) for p in ps) / 3, 3.33, places=2)

    def test_idle_gap(self):
        r = scheduler.run("FCFS", [Process("A", 0, 2), Process("B", 5, 1)])
        self.assertEqual(r.timeline, [Slice("A", 0, 2), Slice(None, 2, 5), Slice("B", 5, 6)])
        self.assertEqual(r.response("B"), 0)

    def test_same_arrival_keeps_input_order(self):
        r = scheduler.run("FCFS", [Process("X", 0, 3), Process("Y", 0, 1)])
        self.assertEqual([s.pid for s in r.timeline], ["X", "Y"])

    def test_input_is_not_modified(self):
        ps = [Process("B", 3, 2), Process("A", 0, 1)]
        scheduler.run("FCFS", ps)
        self.assertEqual([p.pid for p in ps], ["B", "A"])

    def test_random_workloads_are_valid(self):
        for seed in range(30):
            scheduler.run("FCFS", random_workload(10, seed=seed))  # _verify raises if wrong


class InputTest(unittest.TestCase):
    def test_bad_values_are_rejected(self):
        for args in [("P1", -1, 3), ("P1", 0, 0), ("", 0, 1), ("P1", 0, 2.5)]:
            with self.assertRaises(ValueError):
                Process(*args)

    def test_duplicate_pid(self):
        with self.assertRaises(ValueError):
            scheduler.run("FCFS", [Process("P1", 0, 1), Process("P1", 1, 1)])

    def test_empty_list(self):
        with self.assertRaises(ValueError):
            scheduler.run("FCFS", [])

    def test_random_seed_repeats(self):
        self.assertEqual(random_workload(5, seed=7), random_workload(5, seed=7))


if __name__ == "__main__":
    unittest.main()
