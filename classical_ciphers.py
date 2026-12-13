"""Part A: Caesar, monoalphabetic substitution and Vigenere ciphers.

Letters are converted to uppercase A-Z; other characters are kept unchanged.

>>> caesar_encrypt('Hello!', 3)
'KHOOR!'
>>> substitute('HELLO', 'QWERTYUIOPASDFGHJKLZXCVBNM')
'ITSSG'
>>> vigenere_encrypt('HELLO', 'KEY')
'RIJVS'
"""
ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def _is_letter(char):
    return char.isascii() and char.isalpha()


def caesar_encrypt(message, shift):
    """Shift every letter forward by ``shift`` places, wrapping Z to A."""
    result = []
    for char in message:
        if _is_letter(char):
            index = ALPHABET.index(char.upper())
            result.append(ALPHABET[(index + shift) % 26])
        else:
            result.append(char)
    return "".join(result)


def caesar_decrypt(message, shift):
    """Undo caesar_encrypt with the same shift."""
    return caesar_encrypt(message, -shift)


def _translate(message, source, target):
    result = []
    for char in message:
        if _is_letter(char):
            result.append(target[source.index(char.upper())])
        else:
            result.append(char)
    return "".join(result)


def _check_alphabet(cipher_alphabet):
    cipher_alphabet = cipher_alphabet.upper()
    if len(cipher_alphabet) != 26 or set(cipher_alphabet) != set(ALPHABET):
        raise ValueError("Cipher alphabet must contain each letter A-Z once")
    return cipher_alphabet


def substitute(message, cipher_alphabet):
    """Encrypt with one fixed substitution alphabet."""
    return _translate(message, ALPHABET, _check_alphabet(cipher_alphabet))


def substitute_decrypt(message, cipher_alphabet):
    """Inverse of substitute."""
    return _translate(message, _check_alphabet(cipher_alphabet), ALPHABET)


def _vigenere(message, key, direction):
    if not key or not all(_is_letter(c) for c in key):
        raise ValueError("Key must contain letters only")
    shifts = [ALPHABET.index(c) for c in key.upper()]
    result = []
    used = 0  # the key advances only on letters
    for char in message:
        if _is_letter(char):
            shift = direction * shifts[used % len(shifts)]
            result.append(caesar_encrypt(char, shift))
            used += 1
        else:
            result.append(char)
    return "".join(result)


def vigenere_encrypt(message, key):
    """Encrypt using Caesar shifts taken from the repeating keyword."""
    return _vigenere(message, key, 1)


def vigenere_decrypt(message, key):
    """Inverse of vigenere_encrypt."""
    return _vigenere(message, key, -1)
