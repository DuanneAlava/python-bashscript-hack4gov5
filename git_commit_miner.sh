REPO_DIR=${1:-.}
cd "$REPO_DIR" || exit 1

echo "=========================================================="
echo "[*] OLLCF GIT COMMIT & DANGLING BLOB MINER:${pwd}"
echo "=========================================================="

echo -e "\n[+] 1. COMMIT LOG SUMMARY (ALL BRANCHES):"
git log --all --oneline --graph --decorate

echo -e "\n[+] 2. SEARCHING ALL COMMITS FOR FLAGS, KEYS & PASSWORDS:"
git rev-list --all | while read -r rev; do
git grep -niE "hack4gov {|flag{|ctf|{|password|secret|api_key|private_key" "$rev" 2>/dev/null
done

echo -e "\n[+] 3. CHECKING DANGLING / UNREFERENCED BLOBS {git fsck}:"
for blob in $(git fsck --lost-found 2>/dev/null | awk '/dangling blob {print $3}'); do
echo "--- Dangling Blob: $blob ---"
git show "$blob" | grep -Ei "hack4gov|flag|pass|secret|key"
done

echo -e "\n[+] 4. FULL DIFF HISTORY OF COMMITS:"
git log --all -p