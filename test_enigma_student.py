"""Extra tests for the Enigma simulator and the classical ciphers.

Run: python -m unittest -v test_enigma_student.py
"""
import unittest

from classical_ciphers import (
    caesar_encrypt, substitute, substitute_decrypt,
    vigenere_encrypt, vigenere_decrypt,
)
from enigma_starter_simplified import ALPHABET, Plugboard, make_machine


class TestEnigmaStudent(unittest.TestCase):
    def test_invalid_plugboard_pairs_are_rejected(self):
        too_many = [ALPHABET[i:i + 2] for i in range(0, 22, 2)]  # 11 pairs
        for pairs in (("AA",), ("ABC",), ("A1",), ("AB", "BC"), too_many):
            with self.subTest(pairs=pairs), self.assertRaises(ValueError):
                Plugboard(pairs)

    def test_bad_rotor_positions_change_nothing(self):
        machine = make_machine(positions="ADU")
        for bad in ("A?A", "AB", "ABCD", 123):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                machine.set_positions(bad)
            self.assertEqual(machine.positions, "ADU")

    def test_duplicate_rotor_is_rejected(self):
        with self.assertRaises(ValueError):
            make_machine(order=("I", "I", "III"))

    def test_nonletters_do_not_step_the_rotors(self):
        machine = make_machine()
        self.assertEqual(machine.process_text("A 1-2, !"), "B")
        self.assertEqual(machine.positions, "AAB")

    def test_no_letter_encrypts_to_itself(self):
        machine = make_machine(pairs=("AB", "CD"))
        for _ in range(200):
            self.assertNotEqual(machine.encipher_letter("E"), "E")

    def test_round_trip_with_plugboard(self):
        settings = dict(positions="MCK", pairs=("AB", "CD", "EF"))
        ciphertext = make_machine(**settings).process_text("ATTACK")
        self.assertEqual(make_machine(**settings).process_text(ciphertext),
                         "ATTACK")

    def test_reference_vector(self):
        self.assertEqual(make_machine().process_text("HELLOWORLD"), "ILBDAAMTAZ")

    def test_classical_ciphers(self):
        self.assertEqual(caesar_encrypt("abc xyz", 26), "ABC XYZ")
        key = "QWERTYUIOPASDFGHJKLZXCVBNM"
        self.assertEqual(substitute_decrypt(substitute("HELLO", key), key), "HELLO")
        self.assertEqual(vigenere_encrypt("HELLO", "KEY"), "RIJVS")
        self.assertEqual(vigenere_decrypt("RIJVS", "KEY"), "HELLO")


if __name__ == "__main__":
    unittest.main()
