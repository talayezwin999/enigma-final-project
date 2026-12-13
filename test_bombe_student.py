"""Additional phase 2 tests.

Run: python -m unittest -v test_bombe_student.py
"""
import unittest

from bombe_starter_simplified import (
    BombeSimulator, CribMenu, crib_alignments, _assign,
)
from enigma_starter_simplified import make_machine

ORDER = ('I', 'II', 'III')
INTERCEPT_A = 'CLLRHUOGSYSDBJNMEBPBEVSGHYBSB'


class TestBombeStudent(unittest.TestCase):
    def test_invalid_crib(self):
        self.assertEqual(crib_alignments('AB', 'ABC'), [])  # too long
        with self.assertRaises(ValueError):
            CribMenu('QAXD', 'AB', 1)      # A would encrypt to A
        with self.assertRaises(ValueError):
            CribMenu('QAXD', '123', 0)     # no letters

    def test_contradiction_is_rejected(self):
        mapping = {}
        _assign(mapping, 'S', 'B')
        with self.assertRaises(ValueError):
            _assign(mapping, 'B', 'Q')     # B is already connected to S

    def test_short_crib_is_not_unique(self):
        attack = BombeSimulator(INTERCEPT_A, 'WE')
        matches = attack.search_no_plugboard(orders=[ORDER], offsets=[0])
        self.assertEqual(len(matches), 25)  # many false positives
        self.assertIn((ORDER, 'MCK', 0), matches)

    def test_full_search_result_reproduces_ciphertext(self):
        plaintext = make_machine(positions='MCK').process_text(INTERCEPT_A)
        self.assertEqual(plaintext, 'WETTERVORHERSAGEFOLGTAMMORGEN')
        again = make_machine(positions='MCK').process_text(plaintext)
        self.assertEqual(again, INTERCEPT_A)


if __name__ == '__main__':
    unittest.main()
