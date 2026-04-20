""" 
========== Group Members ==========
1. Mekrez Demeke		UGR/5376/15
2. Natnael Mesfin 		UGR/8654/15
3. Yabqal Brook 		UGR/2822/15
4. Yohannes Ketema 		UGR/6290/15

Submitted to Instructor Samuel Getechew (Phd)
Submitted on April  20, 2026

"""
"""Command-line demo for the RC4 educational implementation."""

from __future__ import annotations

import argparse
import sys
import unittest

from rc4 import RC4


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="RC4 educational demo. Do not use RC4 for real security."
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    encrypt_parser = subparsers.add_parser("encrypt", help="Encrypt plaintext into hex.")
    encrypt_parser.add_argument("--key", required=True, help="Encryption key.")
    encrypt_parser.add_argument("--text", required=True, help="Plaintext to encrypt.")

    decrypt_parser = subparsers.add_parser("decrypt", help="Decrypt hex ciphertext.")
    decrypt_parser.add_argument("--key", required=True, help="Decryption key.")
    decrypt_parser.add_argument(
        "--hex",
        required=True,
        dest="ciphertext_hex",
        help="Ciphertext encoded as hexadecimal.",
    )

    subparsers.add_parser("demo", help="Run a short classroom-friendly demonstration.")
    subparsers.add_parser("selftest", help="Run the automated RC4 tests.")

    return parser


def run_demo() -> int:
    key = "Key"
    plaintext = "Plaintext"
    cipher = RC4(key)

    ciphertext = cipher.encrypt(plaintext)
    recovered = cipher.decrypt(ciphertext).decode("utf-8")

    print("RC4 Demonstration")
    print("-----------------")
    print(f"Key: {key}")
    print(f"Plaintext: {plaintext}")
    print(f"Ciphertext (hex): {ciphertext.hex().upper()}")
    print(f"Decrypted text: {recovered}")
    print()
    print("Note: RC4 is historically important, but it is insecure today.")

    return 0


def run_selftest() -> int:
    suite = unittest.defaultTestLoader.loadTestsFromName("test_rc4")
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    return 0 if result.wasSuccessful() else 1


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "encrypt":
        ciphertext = RC4(args.key).encrypt(args.text)
        print(ciphertext.hex().upper())
        return 0

    if args.command == "decrypt":
        try:
            ciphertext = bytes.fromhex(args.ciphertext_hex)
        except ValueError:
            print("Error: --hex must contain valid hexadecimal data.", file=sys.stderr)
            return 1

        plaintext = RC4(args.key).decrypt(ciphertext)

        try:
            print(plaintext.decode("utf-8"))
        except UnicodeDecodeError:
            print("Decryption succeeded, but the output is not valid UTF-8 text.")
            print(f"Plaintext (hex): {plaintext.hex().upper()}")
        return 0

    if args.command == "demo":
        return run_demo()

    if args.command == "selftest":
        return run_selftest()

    parser.error("Unknown command.")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
