#! /usr/bin/env python3

import sys 
import subprocess
import re
import base64

def run_cmd(cmd):
    try:
        return subprocess.check_output(cmd, shell=True, stdeer=subprocess.DEVNULL).decode('utf-8', errors='replace')
    except Exception:
        return ""

def analyze_pcap(pcap_file):
    print("=" * 65)
    print(f"[*] OLLCF AUTOMATED PCAP IOC & FLAG EXTRACTOR: {pcap_file}")
    print("=" * 65)

    # Raw Byte Regex Sweep for Flag Formats & Credentials
    with open(pcap_file, "rb") as f:
        raw_bytes = f.read()
    printable = "".join(chr(b) if 32 <= b <= 126 else "\n" for b in raw_bytes)

    print("\n[+] 1. DIRECT FLAG & CREDENTIAL STRING HITS:")
    matches = re.findall(r"(?HACK4GOV|FLAG|CTF|flag|hack4gov)\{[^\}]+\}", printable)
    for m in sorted(set(matches)):
        print(f"    [FLAG FOUND] -> {m}")

        auth_hits = re.findall(r"(?:USER|PASS|Authorization : Basic|password=|passwd=|login=)[^\n\r]{1, 80}", printable, re.IGNORECASE)

    for a in sorted(set(auth_hits)):
        print(f" [AUTH HIT] -> {a.strip()}")
        if "Basic " in a:
            b64_token = a.split("Basic ")[1].split()[0]
            try:
                dec = base64.ba64decode(b64_token).decode('utf-8', errors='replace')
                print(f"            [Decoded Basic Auth]: {dec}")
            except Exception:
                pass
            
    # 2. TShark Top IP Conversations
    print("\n[+] 2. IPv4 CONVERSATI0N SUMMARY (Top Talkers):")
    conv = run_cmd(f"tshark -r '{pcap_file}' -q -p conv, ip | head -n 15")
    print(conv if conv else "       (tshark not found or no IPv4 traffic)")

    # 3. Tshark HTTP requests
    print("[+] 3. HTTP REQUESTS & USER-AGENTS:")
    http_reqs = run_cmd(f"tshark -r '{pcap_file}' -Y 'http.request' -T fields -e ip.src e http.request.method -e http.host -e https.request.uri -e http.user_agent")
    print(http_reqs if http_reqs else "      None Detected.")
    
    # 4. TShark DNS Queries (Check for DNS Exfiltration)
    print("[+] 4. UNIQUE DNS QUERIES:")
    dns_q = run_cmd(f"tshark -r '{pcap_file}' -Y 'dns.flags.response == 0' -T fields -e dns.qry.name | uniq")
    print(dns_q if dns_q else "     None detected.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 pcap_ioc_extractor.py <capture_flag>")
        sys.exit(1)
    analyze_pcap(sys.argv[1])