import unittest
from commitment_guard import Completed, validate_history

class Tests(unittest.TestCase):
    def setUp(self):
        self.a = Completed("a", 0, 2)
        self.b = Completed("b", 2, 5)
    def test_empty(self): self.assertTrue(validate_history((), ()))
    def test_same(self): self.assertTrue(validate_history((self.a,), (self.a,)))
    def test_append(self): self.assertTrue(validate_history((self.a,), (self.a,self.b)))
    def test_delete(self):
        with self.assertRaises(ValueError): validate_history((self.a,), ())
    def test_rewrite(self):
        with self.assertRaises(ValueError): validate_history((self.a,), (Completed("a", 1, 2),))
    def test_duplicate(self):
        with self.assertRaises(ValueError): validate_history((), (self.a,self.a))
    def test_bool(self):
        with self.assertRaises(ValueError): validate_history((), (Completed("a", True, 2),))
    def test_zero_duration(self):
        with self.assertRaises(ValueError): validate_history((), (Completed("a", 2, 2),))

if __name__ == "__main__":
    unittest.main()
