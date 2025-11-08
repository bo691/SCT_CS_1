"""#!/usr/bin/env python3
"""
"""caesar_cipher.py

Simple command-line tool to encrypt and decrypt messages using the Caesar cipher.

Usage examples:
    Interactive mode:
        $ python caesar_cipher.py

    Command-line mode:
        $ python caesar_cipher.py -m "Hello, World!" -s 3 -o encrypt
        $ python caesar_cipher.py -m "Khoor, Zruog!" -s 3 -o decrypt

It preserves letter case and leaves non-alphabetic characters unchanged.
"""

from __future__ import annotations
import argparse
import sys

ALPHABET_SIZE = 26

def _shift_char(c: str, shift: int) -> str:
    """Shift a single character by shift positions, preserving case. Non-letters are unchanged."""
    if 'a' <= c <= 'z':
        base = ord('a')
    elif 'A' <= c <= 'Z':
        base = ord('A')
    else:
        return c
    offset = ord(c) - base
    return chr((offset + shift) % ALPHABET_SIZE + base)

def encrypt(text: str, shift: int) -> str:
    """Return the Caesar-cipher encryption of text using shift."""
    s = shift % ALPHABET_SIZE
    return ''.join(_shift_char(c, s) for c in text)

def decrypt(text: str, shift: int) -> str:
    """Return the Caesar-cipher decryption of text using shift."""
    s = (-shift) % ALPHABET_SIZE
    return ''.join(_shift_char(c, s) for c in text)

def parse_args(argv=None):
    parser = argparse.ArgumentParser(description='Encrypt or decrypt text using the Caesar cipher.')
    parser.add_argument('-m', '--message', type=str, help='Message to encrypt/decrypt. If omitted the script enters interactive mode.')
    parser.add_argument('-s', '--shift', type=int, default=3, help='Shift value (integer). Defaults to 3.')
    parser.add_argument('-o', '--operation', choices=['encrypt', 'decrypt'], default='encrypt', help='Operation: encrypt or decrypt.')
    parser.add_argument('--no-newline', action='store_true', help='Do not print a trailing newline (useful for piping).')
    return parser.parse_args(argv)

def interactive_mode():
    print('Caesar Cipher CLI — interactive mode')
    while True:
        try:
            op = input("Choose operation ([e]ncrypt/[d]ecrypt/[q]uit): ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print('\nExiting.')
            return
        if not op:
            continue
        if op.startswith('q'):
            print('Goodbye.')
            return
        if op.startswith('e'):
            operation = 'encrypt'
        elif op.startswith('d'):
            operation = 'decrypt'
        else:
            print('Please enter e, d, or q.')
            continue
        try:
            message = input('Enter message: ')
        except (EOFError, KeyboardInterrupt):
            print('\nCancelled.')
            continue
        try:
            shift_str = input('Enter shift (integer): ').strip()
            shift = int(shift_str)
        except ValueError:
            print('Shift must be an integer. Try again.')
            continue
        if operation == 'encrypt':
            out = encrypt(message, shift)
        else:
            out = decrypt(message, shift)
        print(f'Result: {out}\n')

def main(argv=None):
    args = parse_args(argv)
    if args.message is None:
        interactive_mode()
        return
    if args.operation == 'encrypt':
        result = encrypt(args.message, args.shift)
    else:
        result = decrypt(args.message, args.shift)
    end = '' if args.no_newline else '\n'
    sys.stdout.write(result + end)

if __name__ == '__main__':
    main()
