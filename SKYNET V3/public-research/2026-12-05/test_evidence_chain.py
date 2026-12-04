import unittest
from dataclasses import replace
from evidence_chain import EvidenceEntry, append_entry, verify_chain

A = "a" * 64
B = "b" * 64


class EvidenceChainTests(unittest.TestCase):
    def test_empty_genesis(self):
        self.assertTrue(verify_chain(()))

    def test_one_entry(self):
        self.assertTrue(verify_chain(append_entry((), A)))

    def test_two_entries(self):
        chain = append_entry(append_entry((), A), B)
        self.assertTrue(verify_chain(chain))
        self.assertEqual(chain[1].previous_digest, chain[0].digest)

    def test_immutable_original(self):
        first = append_entry((), A)
        append_entry(first, B)
        self.assertEqual(len(first), 1)

    def test_modified_event_rejected(self):
        chain = append_entry((), A)
        self.assertFalse(verify_chain((replace(chain[0], event_digest=B),)))

    def test_broken_link_rejected(self):
        chain = append_entry(append_entry((), A), B)
        self.assertFalse(verify_chain((chain[0], replace(chain[1], previous_digest="0" * 64))))

    def test_out_of_order_rejected(self):
        chain = append_entry(append_entry((), A), B)
        self.assertFalse(verify_chain((chain[1], chain[0])))

    def test_duplicate_index_rejected(self):
        chain = append_entry(append_entry((), A), B)
        self.assertFalse(verify_chain((chain[0], replace(chain[1], index=0))))

    def test_invalid_digest_rejected(self):
        with self.assertRaises(ValueError):
            append_entry((), "not-a-hash")

    def test_corrupt_prior_chain_refused(self):
        chain = append_entry((), A)
        with self.assertRaises(ValueError):
            append_entry((replace(chain[0], digest=B),), B)

    def test_deterministic(self):
        self.assertEqual(append_entry((), A), append_entry((), A))

    def test_boolean_index_rejected(self):
        self.assertFalse(verify_chain((EvidenceEntry(True, "0" * 64, A, B),)))


if __name__ == "__main__":
    unittest.main()
