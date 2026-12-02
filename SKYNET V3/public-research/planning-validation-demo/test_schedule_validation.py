"""Public unit tests for the standalone validator."""
import unittest
from schedule_validation import Operation, validate_schedule


class ScheduleValidationTests(unittest.TestCase):
    def setUp(self):
        self.ops = {
            "build": Operation(2, "cpu"),
            "verify": Operation(2, "cpu", predecessors=("build",)),
        }
        self.capacity = {"cpu": 1}

    def test_valid_sequential(self):
        valid, errors = validate_schedule(self.ops, {"build": 0, "verify": 2}, self.capacity, 4)
        self.assertTrue(valid)
        self.assertEqual(errors, ())

    def test_precedence_violation(self):
        valid, errors = validate_schedule(self.ops, {"build": 0, "verify": 1}, self.capacity, 4)
        self.assertFalse(valid)
        self.assertTrue(any("precedence" in e for e in errors))

    def test_capacity_violation(self):
        ops = {"a": Operation(3, "cpu"), "b": Operation(2, "cpu")}
        valid, errors = validate_schedule(ops, {"a": 0, "b": 1}, self.capacity, 4)
        self.assertFalse(valid)
        self.assertTrue(any("capacity" in e for e in errors))

    def test_missing_operation(self):
        valid, errors = validate_schedule(self.ops, {"build": 0}, self.capacity, 4)
        self.assertFalse(valid)
        self.assertTrue(any("every operation" in e for e in errors))

    def test_horizon_violation(self):
        valid, errors = validate_schedule(self.ops, {"build": 0, "verify": 2}, self.capacity, 3)
        self.assertFalse(valid)
        self.assertTrue(any("horizon" in e for e in errors))

    def test_reject_boolean_time(self):
        valid, errors = validate_schedule(self.ops, {"build": False, "verify": 2}, self.capacity, 4)
        self.assertFalse(valid)
        self.assertTrue(any("invalid start" in e for e in errors))

    def test_unknown_predecessor(self):
        ops = {"a": Operation(1, "cpu", predecessors=("missing",))}
        valid, errors = validate_schedule(ops, {"a": 0}, self.capacity, 2)
        self.assertFalse(valid)
        self.assertTrue(any("unknown predecessor" in e for e in errors))

    def test_unknown_resource(self):
        ops = {"a": Operation(1, "gpu")}
        valid, errors = validate_schedule(ops, {"a": 0}, self.capacity, 2)
        self.assertFalse(valid)
        self.assertTrue(any("unknown resource" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
