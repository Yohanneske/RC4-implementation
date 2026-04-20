""" 
========== Group Members ==========
1. Mekrez Demeke		UGR/5376/15
2. Natnael Mesfin 		UGR/8654/15
3. Yabqal Brook 		UGR/2822/15
4. Yohannes Ketema 		UGR/6290/15

Submitted to Instructor Samuel Getechew (Phd)
Submitted on April  20, 2026

"""

"""Educational RC4 stream cipher implementation.

RC4 is no longer considered secure for real-world use, but it remains a
classic example for studying stream ciphers in computer security classes.
"""

from __future__ import annotations

from dataclasses import dataclass


def _to_bytes(value: bytes | bytearray | str, field_name: str) -> bytes:
    """Normalize supported inputs into bytes."""
    if isinstance(value, bytes):
        return value
    if isinstance(value, bytearray):
        return bytes(value)
    if isinstance(value, str):
        return value.encode("utf-8")
    raise TypeError(f"{field_name} must be bytes, bytearray, or str.")


@dataclass(frozen=True)
class RC4:
    """RC4 cipher that restarts the keystream for each encrypt/decrypt call."""

    key: bytes

    def __init__(self, key: bytes | bytearray | str) -> None:
        normalized_key = _to_bytes(key, "key")
        if not normalized_key:
            raise ValueError("Key must not be empty.")
        if len(normalized_key) > 256:
            raise ValueError("Key must be at most 256 bytes long.")
        object.__setattr__(self, "key", normalized_key)

    def _ksa(self) -> list[int]:
        """Key Scheduling Algorithm (KSA)."""
        state = list(range(256))
        j = 0

        for i in range(256):
            j = (j + state[i] + self.key[i % len(self.key)]) % 256
            state[i], state[j] = state[j], state[i]

        return state

    def keystream(self, length: int) -> bytes:
        """Generate a keystream of the requested length."""
        if length < 0:
            raise ValueError("length must be non-negative.")

        state = self._ksa()
        i = 0
        j = 0
        output = bytearray()

        for _ in range(length):
            i = (i + 1) % 256
            j = (j + state[i]) % 256
            state[i], state[j] = state[j], state[i]
            output_byte = state[(state[i] + state[j]) % 256]
            output.append(output_byte)

        return bytes(output)

    def encrypt(self, plaintext: bytes | bytearray | str) -> bytes:
        """Encrypt plaintext with RC4."""
        data = _to_bytes(plaintext, "plaintext")
        stream = self.keystream(len(data))
        return bytes(value ^ stream_byte for value, stream_byte in zip(data, stream))

    def decrypt(self, ciphertext: bytes | bytearray | str) -> bytes:
        """Decrypt ciphertext with RC4.

        RC4 uses XOR, so encryption and decryption are the same operation.
        """
        return self.encrypt(ciphertext)


def encrypt(key: bytes | bytearray | str, plaintext: bytes | bytearray | str) -> bytes:
    """Convenience function for one-off encryption."""
    return RC4(key).encrypt(plaintext)


def decrypt(key: bytes | bytearray | str, ciphertext: bytes | bytearray | str) -> bytes:
    """Convenience function for one-off decryption."""
    return RC4(key).decrypt(ciphertext)
