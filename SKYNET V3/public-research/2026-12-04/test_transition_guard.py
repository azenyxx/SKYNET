import unittest
from transition_guard import Observation, validate_transition


class TestTransitionGuard(unittest.TestCase):
    def test_simple_progress(self):
        self.assertTrue(validate_transition(Observation(0, 0), Observation(1, 1)))

    def test_equal_time(self):
        self.assertTrue(validate_transition(Observation(1, 3), Observation(2, 3)))

    def test_append_completed(self):
        self.assertTrue(validate_transition(Observation(1, 2, ('a',)), Observation(2, 4, ('a', 'b'))))

    def test_wrong_sequence(self):
        with self.assertRaises(ValueError):
            validate_transition(Observation(1, 2), Observation(3, 3))

    def test_backwards_time(self):
        with self.assertRaises(ValueError):
            validate_transition(Observation(1, 5), Observation(2, 4))

    def test_rewritten_history(self):
        with self.assertRaises(ValueError):
            validate_transition(Observation(1, 2, ('a',)), Observation(2, 3, ('b',)))

    def test_dropped_history(self):
        with self.assertRaises(ValueError):
            validate_transition(Observation(1, 2, ('a',)), Observation(2, 3, ()))

    def test_duplicate_completed(self):
        with self.assertRaises(ValueError):
            validate_transition(Observation(0, 0), Observation(1, 1, ('a', 'a')))

    def test_bool_sequence(self):
        with self.assertRaises(ValueError):
            validate_transition(Observation(True, 0), Observation(2, 1))

    def test_wrong_collection_type(self):
        with self.assertRaises(ValueError):
            validate_transition(Observation(0, 0), Observation(1, 1, ['a']))


if __name__ == '__main__':
    unittest.main()
