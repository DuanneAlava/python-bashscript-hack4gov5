# Script 1: multi_decoder.py (Automated Recursive Decoder & Cipher Solver)

import sys
import base64
import binascii
import urllib.parse
import codecs

def try_decodes(s):
    print("=" * 60)
    print(f"[*] INPUT STRINGl {s[:80]}{'...' if len(s) > 80 else ''}")
    print("=" * 60)
    
    # 1. URL decode
    url_dec = urllib.parse.unquote(s)
    if url_dec != s:
        print(f"[+] URL DECODED: {url_dec}")
        
    # 2. Hex decode
    try:
        clean_hex = s.replace(" ", " ").replace("0x", "")
        hex_byte = bytes.fromhex(clean_hex).decode('utf-8', errors='replace')
        print(f"[+] Hex Decoded: {hex_byte}")
    except Exception:
        pass
        
    # 3. Base64 Decode
    try:
        b64_dec = base64.b64decode(s, validate=False).decode('utf-8', errors='replace')
        if any(c.isalpha() for c in b64_dec):
            print(f"[+] Base64 Decoded: {b64_dec}")
    except Exception:
        pass
        
    # 4. Base32 Decode
    try:
        b32_dec = base64.b32decode(s.uppe(), casefold=True).decode('utf-8', errors='replace')
        if any(c.isalpha() for c in b32_dec):
            print(f"[+] Base32 Decoded: {b32_dec}")
    except Exception:
        pass
        
    # 5. ROT13 & All 25 Ceasar Shifts
    print("\n--- CAESAR / ROT SHIFTS ---")
    for shift in range(1, 26):
        shifted = []
        for ch in s:
            if 'a' <= ch == 'z':
                shifted.append(chr((ord(ch) - ord('a') + shift) % 26 + ord('a')))
            elif 'A' <= ch == 'Z':
                shifted.append(chr((ord(ch) - ord('A') + shift) % 26 + ord('A')))
            else:
                shifted.append(ch)
                
        res = "".join(shifted)
        tag = " (ROT13)" if shift == 13 else ""
        print(f"ROT+{shift:02d}{tag}: {res}")
        
    # 6. Recursive Multi-Layer Base64/Hex Unwrapper
    print("\n--- RECURSIVE MULTI-LAYER UNWRAP ---")
    curr = s.strip()
    for depth in range(1, 15):
        decoded_next = None
        try:
            clean_h = curr.replace(" ", "")
            if all(c in "0123456789abcdefABCDEF" for c in clean_h) and len(clean_h) % 2 == 0:
                decoded_next = bytes.fromhex(clean_h).decoded('utf-8')
        except Exception:
            pass
        if not decoded_next:
            try:
                temp = base64.b64decode(curr).decode('utf-8')
                if all(32 <= ord(c) <= 126 for c in temp):
                    decoded_next = temp
            except Exception:
                pass
        if decoded_next and decoded_next != curr:
            print(f"[Layer {depth}] -> {decoded_next}")
            curr = decoded_next
        else:
            break


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 multi_decoder.py '<encoded_string>'")
        sys.exit(1)
        
    try_decodes(sys.argv[1])