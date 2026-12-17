def caesar_cipher(text: str, shift: int, mode: str = "encrypt") -> str:
    shift = shift % 26
    if mode == "decrypt":
        shift = -shift
    elif mode != "encrypt":
        raise ValueError("mode must be 'encrypt' or 'decrypt'")

    result = []
    for char in text:
        if "A" <= char <= "Z":
            base = ord("A")
            result.append(chr((ord(char) - base + shift) % 26 + base))
        elif "a" <= char <= "z":
            base = ord("a")
            result.append(chr((ord(char) - base + shift) % 26 + base))
        else:
            result.append(char)
    return "".join(result)


if __name__ == "__main__":
    message = input("enter your message:  ")
    shift = int(input("enter your key:- "))

    encrypted = caesar_cipher(message, shift, mode="encrypt")
    decrypted = caesar_cipher(encrypted, shift, mode="decrypt")

    print("Original: ", message)
    print("Encrypted:", encrypted)
    print("Decrypted:", decrypted)
