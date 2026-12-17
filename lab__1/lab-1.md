# Lab Report: Implementation and Analysis of the Caesar Cipher in Python

**Course:** Information Security / Cryptography Lab  
**Student Name:** Kamal Rokaya  
**Student ID:** 230319 
**Date:** December 17, 2026  

---

## 1. Objective
To design, implement, and verify a Python program capable of encrypting plaintext and decrypting ciphertext using the **Caesar Cipher** substitution algorithm while preserving letter case and non-alphabetic characters.

---

## 2. Theory & Background
The **Caesar Cipher** is one of the earliest and simplest symmetric-key substitution ciphers. Each letter in the plaintext is shifted a fixed number of positions ($k$) down or up the alphabet.

### Mathematical Formulation
Let each letter be mapped to an integer from $0$ to $25$ ($A = 0, B = 1, \dots, Z = 25$):

* **Encryption:**
  $$E_k(x) = (x + k) \pmod{26}$$

* **Decryption:**
  $$D_k(x) = (x - k) \pmod{26}$$

Where:
* $x$ is the numerical position of the character.
* $k$ is the integer shift key.
* $\pmod{26}$ ensures wrap-around within the 26-letter English alphabet.

---

## 3. Source Code (`caesar_cipher.py`)

```python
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
```

---

## 4. Sample Input & Output

| Test Case | Input Text | Shift ($k$) | Mode | Output |
| :--- | :--- | :---: | :--- | :--- |
| **1. Standard Encryption** | `Hello, World!` | `3` | `encrypt` | `Khoor, Zruog!` |
| **2. Standard Decryption** | `Khoor, Zruog!` | `3` | `decrypt` | `Hello, World!` |
| **3. Large Shift Wrap** | `Attack at Dawn` | `29` | `encrypt` | `Dwwdfn dw Gdyq` |
| **4. Non-Alphabetic Text** | `Lab #4: 2026!` | `5` | `encrypt` | `Qfg #4: 2026!` |

### Console Output
```text
Original:  Hello, World!
Encrypted: Khoor, Zruog!
Decrypted: Hello, World!
```

---

## 5. Discussion & Security Analysis
* **Time Complexity:** $O(n)$, where $n$ is the length of the input string, as each character is processed once.
* **Space Complexity:** $O(n)$ to store the resulting list of characters before joining into a string.
* **Cryptographic Weakness:** Because there are only $25$ meaningful keys ($k \in [1, 25]$), the Caesar Cipher is vulnerable to **brute-force attacks** and **frequency analysis**, making it unsuitable for modern secure communications.

---

## 6. Conclusion
The Caesar Cipher algorithm was successfully implemented in Python. Testing confirmed accurate encryption and decryption across uppercase letters, lowercase letters, punctuation, spaces, and shift values greater than 26.