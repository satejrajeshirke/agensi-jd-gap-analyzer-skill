import unittest
from scripts.gap_analyzer import analyze_gap


class TestGapAnalyzer(unittest.TestCase):
    def test_analyze_gap(self):
        res = analyze_gap(["Python", "FastAPI"], ["Python", "FastAPI", "Kubernetes"])
        self.assertEqual(res["missing"], ["Kubernetes"])
        self.assertAlmostEqual(res["coverage_pct"], 66.67)


if __name__ == "__main__":
    unittest.main()
