def vigenere_cipher(text: str, key: str, mode: str = "encrypt") -> str:
    shifts = [ord(ch.upper()) - ord("A") for ch in key if ch.isalpha()]
    if not shifts:
        raise ValueError("key must contain at least one alphabetic character")
    if mode not in ("encrypt", "decrypt"):
        raise ValueError("mode must be 'encrypt' or 'decrypt'")

    result = []
    key_idx = 0

    for char in text:
        shift = shifts[key_idx % len(shifts)]
        if mode == "decrypt":
            shift = -shift

        if "A" <= char <= "Z":
            base = ord("A")
            result.append(chr((ord(char) - base + shift) % 26 + base))
            key_idx += 1
        elif "a" <= char <= "z":
            base = ord("a")
            result.append(chr((ord(char) - base + shift) % 26 + base))
            key_idx += 1
        else:
            result.append(char)

    return "".join(result)


if __name__ == "__main__":
    message = input("enter your message: ")
    key = input("enter your key:- ")

    encrypted = vigenere_cipher(message, key, mode="encrypt")
    decrypted = vigenere_cipher(encrypted, key, mode="decrypt")

    print("Original: ", message)
    print("Encrypted:", encrypted)
    print("Decrypted:", decrypted)
