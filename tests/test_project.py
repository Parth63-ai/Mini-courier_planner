import json
import unittest
from pathlib import Path
from courier.algorithms import merge_sort, zero_one_knapsack, build_graph, dijkstra, path_to
from courier.planner import create_plan

class ProjectTests(unittest.TestCase):
    def test_merge_sort(self):
        self.assertEqual(merge_sort([5, 1, 4, 2]), [1, 2, 4, 5])

    def test_knapsack(self):
        items = [{"id":"A","weight":2,"value":3},{"id":"B","weight":3,"value":4},{"id":"C","weight":4,"value":5}]
        chosen, value, weight = zero_one_knapsack(items, 5)
        self.assertEqual(value, 7)
        self.assertEqual(weight, 5)
        self.assertEqual({x["id"] for x in chosen}, {"A", "B"})

    def test_dijkstra(self):
        g = build_graph(["S","A","B"], [
            {"from":"S","to":"A","distance":5},
            {"from":"S","to":"B","distance":2},
            {"from":"B","to":"A","distance":1}
        ])
        dist, parent = dijkstra(g, "S")
        self.assertEqual(dist["A"], 3)
        self.assertEqual(path_to(parent, "S", "A"), ["S","B","A"])

    def test_sample_integration(self):
        data = json.loads((Path(__file__).parents[1] / "data" / "sample_parcels.json").read_text())
        plan = create_plan(data)
        self.assertLessEqual(plan["total_weight"], data["capacity"])
        self.assertEqual(plan["route"][0], data["depot"])
        self.assertEqual(plan["route"][-1], data["depot"])

if __name__ == "__main__":
    unittest.main()
