# RC4 in Python

This project implements **RC4 (Rivest Cipher 4)** in Python for classroom use.

RC4 is a **stream cipher**, which means it creates a keystream and combines it
with plaintext using **XOR**.

## Important Security Note

RC4 is **not secure for modern real-world systems**. It is included here only
for learning, testing, and demonstration purposes.

## Files

- `rc4.py` - the RC4 algorithm implementation
- `main.py` - a simple command-line interface and live demo
- `test_rc4.py` - automated tests

## How to Run

Open a terminal in this folder and use:

```powershell
python main.py demo
```

That shows a short RC4 example with encryption and decryption.

## Encrypt Text

```powershell
python main.py encrypt --key "Secret" --text "Attack at dawn"
```

Example output:

```text
45A01F645FC35B383552544B9BF5
```

## Decrypt Hex Ciphertext

```powershell
python main.py decrypt --key "Secret" --hex "45A01F645FC35B383552544B9BF5"
```

Expected output:

```text
Attack at dawn
```

## Run Tests

```powershell
python -m unittest -v
```

or:

```powershell
python main.py selftest
```

## RC4 Process Summary

1. Initialize an array of numbers from 0 to 255.
2. Shuffle that array using the key. This is the **KSA** step.
3. Generate the keystream one byte at a time. This is the **PRGA** step.
4. XOR the keystream with the plaintext to produce ciphertext.
5. XOR the same keystream with the ciphertext to recover plaintext.
