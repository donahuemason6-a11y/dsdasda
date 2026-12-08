#!/bin/bash
set -e
cd /tmp/claude-0/s/622945319682/scratchpad/final
FS1=${1:-6.4}; FS2=${2:-6.4}
python3 build_final_sheet.py "$FS1" "$FS2" >/dev/null
/opt/pw-browsers/chromium-1243/chrome-linux64/chrome --headless=new --disable-gpu --no-sandbox --allow-file-access-from-files --virtual-time-budget=12000 --no-pdf-header-footer --print-to-pdf=/home/user/dsdasda/STA2023_FINAL_CHEAT_SHEET.pdf "file:///home/user/dsdasda/STA2023_FINAL_CHEAT_SHEET.html" >/dev/null 2>&1
PAGES=$(python3 -c "import re;d=open('/home/user/dsdasda/STA2023_FINAL_CHEAT_SHEET.pdf','rb').read();print(len(re.findall(rb'/Type\s*/Page[^s]',d)))")
sed -i "s#file:///tmp/claude-0/s/622945319682/scratchpad/final/katex/node_modules/katex/dist#https://cdn.jsdelivr.net/npm/katex@0.16.11/dist#g" /home/user/dsdasda/STA2023_FINAL_CHEAT_SHEET.html
pdftotext -layout /home/user/dsdasda/STA2023_FINAL_CHEAT_SHEET.pdf final.txt
echo "pages=$PAGES endA=$(pdftotext -f 1 -l 1 /home/user/dsdasda/STA2023_FINAL_CHEAT_SHEET.pdf - | grep -c 'twins = dependent') endB=$(pdftotext -f 2 -l 2 /home/user/dsdasda/STA2023_FINAL_CHEAT_SHEET.pdf - | grep -c 'no evidence the group differs')"
