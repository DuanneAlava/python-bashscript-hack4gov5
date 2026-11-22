# Script 2: xor_vigenere_solver.py (Single-Byte XOR Brute-Forcer & Vigere Decoder)


# !/usr/bin/env python3

import sys

def single_byte_xor_hex(hex_str):
    raw = bytes.fromhex(hex_str.replace("", ""))
    print("===SINGLE-BYTE XOR BRUTE FORCE (printable hits) ===")
    
    for key in range(256):
        out = bytes(b ^ key for b in raw)
        if all(32 <= b <= 126 for in out):
            print(f"[Key 0x{key:02x} {{chr(key) if 32<=key<=126 else '?'}}]: {out.decode()}")
            
def vigenere_decrypt(ciphertext, key):
    key = key.upper()
    res = []
    k_idx = 0
    
    for ch in ciphertext:
        if ch.isalpha():
            shift = ord(key[k_idx % len(key)] - ord('A'))
            base = ord('A') if ch.isupper() else ord('a')
            res.append(chr((ord(ch) - base - shift) % 26 + base))
            k_idx += 1
            
        else:
            res.append(ch)
            return "".join(res)

if __name__ == "__main__":
    if len(sys.argv) == 2:
        single_byte_xor_hex(sys.argv[1])
    elif len(sys.argv) == 3:
        print("[+] Vigenere Decrypted:", vigenere_decrypt(sys.argv[1], sys.argv[2]))
    else:
        print("Usage 1 (Single-Byte XOR Hex): python3 xor_vigenere_solver.py '<hex_string>'")
        print("Usage 2 (Vigenere Decrypt): python3 xor_vigenere_solver.py " "")