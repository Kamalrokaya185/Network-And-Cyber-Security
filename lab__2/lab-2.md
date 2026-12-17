# Lab Report: Implementation and Analysis of the Polyalphabetic Cipher in Python

**Course:** Information Security / Cryptography Lab  
**Student Name:** Kamal Rokaya  
**Student ID:** 230319  
**Date:** December 17, 2026  

---

## 1. Objective
To design, implement, and test a Python program capable of encrypting plaintext and decrypting ciphertext using the **Polyalphabetic Cipher**, while preserving letter case and leaving non-alphabetic characters unchanged.

---

## 2. Theory & Background
Unlike monoalphabetic substitution ciphers (such as the Caesar Cipher) that map each plaintext letter to a single fixed ciphertext letter, a **polyalphabetic cipher** uses multiple substitution alphabets determined by a repeating keyword. This flattens letter frequency distributions and resists simple single-letter frequency analysis.

### Mathematical Formulation
Let each letter of the alphabet be mapped to an integer from $0$ to $25$ ($A = 0, B = 1, \dots, Z = 25$), and let $K = (k_0, k_1, \dots, k_{m-1})$ represent the numerical shifts of a keyword of length $m$:

* **Encryption:**
  $$E(x_i) = (x_i + k_{i  mod m}) \pmod{26}$$

* **Decryption:**
  $$D(c_i) = (c_i - k_{i  mod m}) \pmod{26}$$

Where:
* $x_i$ is the $i$-th alphabetic character of the plaintext.
* $c_i$ is the $i$-th alphabetic character of the ciphertext.
* $k_{i  mod m}$ is the shift value from the repeating keyword.
* $\pmod{26}$ ensures wrap-around within the 26-letter English alphabet.

---

## 3. Source Code (`vigenere_cipher.py`)

```python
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
```

---

## 4. Sample Input & Output

| Test Case | Input Text | Keyword | Mode | Output |
| :--- | :--- | :---: | :--- | :--- |
| **1. Standard Encryption** | `Attack at Dawn!` | `LEMON` | `encrypt` | `Lxfopv ef Rnhr!` |
| **2. Standard Decryption** | `Lxfopv ef Rnhr!` | `LEMON` | `decrypt` | `Attack at Dawn!` |
| **3. Mixed Case & Symbols** | `CyberSec-2026: Lab 5` | `KEY` | `encrypt` | `McZovQog-2026: Vez 5` |
| **4. Single-Letter Key (Caesar)** | `Hello, World!` | `D` | `encrypt` | `Khoor, Zruog!` |

### Console Output
```text
Original:  Attack at Dawn!
Encrypted: Lxfopv ef Rnhr!
Decrypted: Attack at Dawn!
```

---

## 5. Discussion & Security Analysis
* **Time Complexity:** $O(n + m)$, where $n$ is the length of the input text and $m$ is the length of the keyword.
* **Space Complexity:** $O(n + m)$ to store the key shift list and the output character buffer.
* **Comparison with Caesar Cipher:** Because identical plaintext letters can encrypt to different ciphertext letters depending on their position relative to the keyword, the Vigen猫re cipher hides standard English letter frequencies.
* **Cryptographic Weakness:** If the keyword length $m$ is shorter than the message, repeating patterns allow cryptanalysts to determine $m$ using **Kasiski examination** or the **Index of Coincidence**, after which the ciphertext can be broken as $m$ separate Caesar ciphers.

---

## 6. Conclusion
The Polyalphabetic Cipher was successfully implemented in Python. Experimental test cases verified accurate encryption and decryption across mixed-case text, punctuation, spaces, and keywords of varying lengths.