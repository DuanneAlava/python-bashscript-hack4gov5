#!/bin/bash
# Usage: ./ioc_log_hunter.sh <logfile>

LOG=$1
if [ -z "$LOG" ]; then
    echo "Usage: ./ioc_log_hunter.sh <path_to_logfile>"
    exit 1
fi

echo "=============================================================="
echo "[*] OLLCF INCIDENT RESPONSE LOG HUNTER: $LOG"
echo "=============================================================="

echo -e "\n[+] 1. TOP 10 SOURCE IP ADDRESSES:"
awk '{print $1}' "$LOG" | sort | uniq -c | sort -nr | head -n 10

echo -e "\n[+] 2. SUSPICIOUS WEB ATTACK PAYLOADS (SQLi / XSS / LFI / RCE):"
grep -nEi "union|select|1=1|%27|\\.\\./|/etc/passwd|<script>|alert\\(|cmd=|exec|whoami|base64" "$LOG" | head -n 25

echo -e "\n[+] 3. DIRECT FLAG PATTERN MATCHES:"
grep -nEi "hack4gov\\{|flag\\{|ctf\\{" "$LOG"

echo -e "\n[+] 4. BASE64-LIKE TOKENS IN LOG:"
grep -oE "[A-Za-z0-9+/]{20,}={1,2}" "$LOG" | sort -u
