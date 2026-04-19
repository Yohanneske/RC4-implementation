"""Tests for the educational RC4 implementation."""

from __future__ import annotations

import unittest

from rc4 import RC4, decrypt, encrypt


class RC4Tests(unittest.TestCase):
    def test_known_vector_key_plaintext(self) -> None:
        ciphertext = RC4("Key").encrypt("Plaintext")
        self.assertEqual(ciphertext.hex().upper(), "BBF316E8D940AF0AD3")

    def test_known_vector_wiki(self) -> None:
        ciphertext = RC4("Wiki").encrypt("pedia")
        self.assertEqual(ciphertext.hex().upper(), "1021BF0420")

    def test_known_vector_secret(self) -> None:
        ciphertext = RC4("Secret").encrypt("Attack at dawn")
        self.assertEqual(ciphertext.hex().upper(), "45A01F645FC35B383552544B9BF5")

    def test_round_trip_bytes(self) -> None:
        plaintext = bytes([0, 1, 2, 3, 254, 255, 100, 50])
        ciphertext = RC4("classroom-key").encrypt(plaintext)
        recovered = RC4("classroom-key").decrypt(ciphertext)
        self.assertEqual(recovered, plaintext)

    def test_convenience_functions(self) -> None:
        plaintext = "RC4 Example"
        ciphertext = encrypt("demo", plaintext)
        self.assertEqual(decrypt("demo", ciphertext).decode("utf-8"), plaintext)

    def test_empty_key_raises(self) -> None:
        with self.assertRaises(ValueError):
            RC4("")

    def test_key_longer_than_256_bytes_raises(self) -> None:
        with self.assertRaises(ValueError):
            RC4(b"a" * 257)

    def test_negative_keystream_length_raises(self) -> None:
        with self.assertRaises(ValueError):
            RC4("key").keystream(-1)

    def test_empty_plaintext_returns_empty_ciphertext(self) -> None:
        self.assertEqual(RC4("key").encrypt(b""), b"")


if __name__ == "__main__":
    unittest.main(verbosity=2)
