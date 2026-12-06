#!/bin/bash
cd /tmp/claude-0/s/622945319682/scratchpad/final
DEBUG=1 python3 build_final_sheet.py "$1" "$2" file:///tmp/claude-0/s/622945319682/scratchpad/final/katex/node_modules/katex/dist /tmp/claude-0/s/622945319682/scratchpad/final/dbg.html >/dev/null || { echo build-failed; exit 9; }
/opt/pw-browsers/chromium-1243/chrome-linux64/chrome --headless=new --disable-gpu --no-sandbox --allow-file-access-from-files --virtual-time-budget=12000 --window-size=1200,1000 --dump-dom "file:///tmp/claude-0/s/622945319682/scratchpad/final/dbg.html" 2>/dev/null > dbg_dom.html
python3 -c "
import re,html
d=open('dbg_dom.html').read()
m=re.search(r'<pre id=\"dbg\">(.*?)</pre>',d,re.S); print(html.unescape(m.group(1)) if m else 'NO DBG')
print('katex errors:', d.count('katex-error'))"
