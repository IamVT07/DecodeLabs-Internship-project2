"""
╔══════════════════════════════════════════════════════╗
║       Basic Encryption & Decryption Tool             ║
║       Cybersecurity Internship — Project 2           ║
╚══════════════════════════════════════════════════════╝

Ciphers implemented:
  1. Caesar Cipher      — Shift letters by N positions
  2. ROT13              — Special Caesar with shift=13
  3. Atbash Cipher      — Reverse alphabet substitution
  4. Vigenère Cipher    — Keyword-based polyalphabetic cipher
"""

# ─────────────────────────────────────────────
# 1. CAESAR CIPHER
# ─────────────────────────────────────────────

def caesar_encrypt(text: str, shift: int) -> str:
    """Encrypt text using Caesar cipher with given shift."""
    result = []
    for char in text:
        if char.isupper():
            shifted = (ord(char) - ord('A') + shift) % 26
            result.append(chr(shifted + ord('A')))
        elif char.islower():
            shifted = (ord(char) - ord('a') + shift) % 26
            result.append(chr(shifted + ord('a')))
        else:
            result.append(char)  # Keep spaces, digits, symbols as-is
    return ''.join(result)


def caesar_decrypt(text: str, shift: int) -> str:
    """Decrypt Caesar cipher — just shift in reverse."""
    return caesar_encrypt(text, 26 - shift)


# ─────────────────────────────────────────────
# 2. ROT13 CIPHER
# ─────────────────────────────────────────────

def rot13(text: str) -> str:
    """ROT13 is self-inverse — same function for encrypt & decrypt."""
    return caesar_encrypt(text, 13)


# ─────────────────────────────────────────────
# 3. ATBASH CIPHER
# ─────────────────────────────────────────────

def atbash(text: str) -> str:
    """Atbash substitution: A↔Z, B↔Y, C↔X ... (self-inverse)."""
    result = []
    for char in text:
        if char.isupper():
            result.append(chr(ord('Z') - (ord(char) - ord('A'))))
        elif char.islower():
            result.append(chr(ord('z') - (ord(char) - ord('a'))))
        else:
            result.append(char)
    return ''.join(result)


# ─────────────────────────────────────────────
# 4. VIGENÈRE CIPHER
# ─────────────────────────────────────────────

def vigenere_encrypt(text: str, key: str) -> str:
    """Encrypt using Vigenère cipher with a keyword."""
    key = key.upper()
    key_clean = [c for c in key if c.isalpha()]
    if not key_clean:
        raise ValueError("Key must contain at least one letter.")

    result = []
    key_index = 0
    for char in text:
        if char.isalpha():
            shift = ord(key_clean[key_index % len(key_clean)]) - ord('A')
            key_index += 1
            if char.isupper():
                result.append(chr((ord(char) - ord('A') + shift) % 26 + ord('A')))
            else:
                result.append(chr((ord(char) - ord('a') + shift) % 26 + ord('a')))
        else:
            result.append(char)
    return ''.join(result)


def vigenere_decrypt(text: str, key: str) -> str:
    """Decrypt Vigenère cipher by reversing each shift."""
    key = key.upper()
    key_clean = [c for c in key if c.isalpha()]
    if not key_clean:
        raise ValueError("Key must contain at least one letter.")

    result = []
    key_index = 0
    for char in text:
        if char.isalpha():
            shift = ord(key_clean[key_index % len(key_clean)]) - ord('A')
            key_index += 1
            if char.isupper():
                result.append(chr((ord(char) - ord('A') - shift + 26) % 26 + ord('A')))
            else:
                result.append(chr((ord(char) - ord('a') - shift + 26) % 26 + ord('a')))
        else:
            result.append(char)
    return ''.join(result)


# ─────────────────────────────────────────────
# DISPLAY HELPERS
# ─────────────────────────────────────────────

def print_header():
    print("\n" + "=" * 54)
    print("     Basic Encryption & Decryption Tool")
    print("     Cybersecurity Internship — Project 2")
    print("=" * 54)


def print_result(original: str, encrypted: str, decrypted: str, cipher_name: str):
    print(f"\n  Cipher     : {cipher_name}")
    print(f"  Original   : {original}")
    print(f"  Encrypted  : {encrypted}")
    print(f"  Decrypted  : {decrypted}")
    match = "✓ Match" if original == decrypted else "✗ Mismatch"
    print(f"  Verify     : {match}")
    print("-" * 54)


def show_char_map(original: str, encrypted: str):
    """Show character-by-character substitution map."""
    print("\n  Character Map (original → encrypted):")
    print("  ", end="")
    for o, e in zip(original, encrypted):
        if o != e:
            print(f"[{o}→{e}]", end=" ")
        else:
            print(f"[{o}]", end=" ")
    print()


# ─────────────────────────────────────────────
# INTERACTIVE MENU
# ─────────────────────────────────────────────

def get_cipher_choice():
    print("\n  Choose cipher:")
    print("  [1] Caesar Cipher")
    print("  [2] ROT13")
    print("  [3] Atbash Cipher")
    print("  [4] Vigenère Cipher")
    print("  [5] Demo — Run all ciphers on sample text")
    print("  [0] Exit")
    return input("\n  Enter choice: ").strip()


def get_action():
    print("\n  Action:")
    print("  [1] Encrypt")
    print("  [2] Decrypt")
    choice = input("  Enter choice: ").strip()
    return choice


def run_demo():
    sample = "Hello World"
    print(f"\n  Running all ciphers on: '{sample}'")
    print("=" * 54)

    # Caesar
    enc = caesar_encrypt(sample, 3)
    dec = caesar_decrypt(enc, 3)
    print_result(sample, enc, dec, "Caesar (shift=3)")

    # ROT13
    enc = rot13(sample)
    dec = rot13(enc)
    print_result(sample, enc, dec, "ROT13")

    # Atbash
    enc = atbash(sample)
    dec = atbash(enc)
    print_result(sample, enc, dec, "Atbash")

    # Vigenere
    key = "KEY"
    enc = vigenere_encrypt(sample, key)
    dec = vigenere_decrypt(enc, key)
    print_result(sample, enc, dec, f"Vigenère (key='{key}')")


def main():
    print_header()

    while True:
        choice = get_cipher_choice()

        if choice == '0':
            print("\n  Goodbye! Stay secure. 🔐\n")
            break

        elif choice == '5':
            run_demo()
            continue

        elif choice in ('1', '2', '3', '4'):
            text = input("\n  Enter text: ").strip()
            if not text:
                print("  [!] Text cannot be empty.")
                continue

            action = get_action()

            try:
                if choice == '1':
                    shift = int(input("  Enter shift (1-25): ").strip())
                    shift = shift % 26
                    if action == '1':
                        enc = caesar_encrypt(text, shift)
                        print_result(text, enc, caesar_decrypt(enc, shift), f"Caesar (shift={shift})")
                        show_char_map(text, enc)
                    else:
                        dec = caesar_decrypt(text, shift)
                        print(f"\n  Decrypted: {dec}")

                elif choice == '2':
                    enc = rot13(text)
                    if action == '1':
                        print_result(text, enc, rot13(enc), "ROT13")
                        show_char_map(text, enc)
                    else:
                        print(f"\n  Decrypted: {enc}")  # ROT13 is self-inverse

                elif choice == '3':
                    enc = atbash(text)
                    if action == '1':
                        print_result(text, enc, atbash(enc), "Atbash")
                        show_char_map(text, enc)
                    else:
                        print(f"\n  Decrypted: {enc}")  # Atbash is self-inverse

                elif choice == '4':
                    key = input("  Enter keyword: ").strip()
                    if action == '1':
                        enc = vigenere_encrypt(text, key)
                        dec = vigenere_decrypt(enc, key)
                        print_result(text, enc, dec, f"Vigenère (key='{key}')")
                        show_char_map(text, enc)
                    else:
                        dec = vigenere_decrypt(text, key)
                        print(f"\n  Decrypted: {dec}")

            except ValueError as e:
                print(f"\n  [!] Error: {e}")

        else:
            print("  [!] Invalid choice. Try again.")


# ─────────────────────────────────────────────
# ENTRY POINT
# ─────────────────────────────────────────────

if __name__ == "__main__":
    main()