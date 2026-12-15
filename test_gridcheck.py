import unittest
from gridcheck import cases, grade


class Limits(unittest.TestCase):
    def test_exact_boundary(self):
        for case in cases(0, 36):
            lines = case["lines"]
            best = grade(case, 0)["maximum_additional_mw"]
            for answer in (best - 1, best, best + 1):
                export = case["existing_mw"] + answer
                violations = []
                for outage in [None, *lines]:
                    active = [v for k, v in lines.items() if k != outage]
                    total = sum(v["weight"] for v in active)
                    violations.extend(v for v in active if export*v["weight"] > total*v["rating_mw"])
                self.assertEqual(bool(violations), answer > best)
                self.assertEqual(grade(case, answer)["score"], int(answer == best))

    def test_invalid(self):
        for value in (True, -1, 1.5, "2"):
            with self.assertRaises(ValueError):
                grade(next(cases()), value)
