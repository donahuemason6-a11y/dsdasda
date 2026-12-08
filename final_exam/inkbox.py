import sys, subprocess
def bbox(pdf, page):
    data = subprocess.run(["pdftoppm","-r","100","-gray","-f",str(page),"-l",str(page),pdf], capture_output=True).stdout
    # parse P5
    parts = data.split(b'\n', 3); w,h = map(int, parts[1].split()); px = parts[3]
    l=w; t=h; r=0; b=0
    for y in range(h):
        row = px[y*w:(y+1)*w]
        xs = [x for x in range(w) if row[x] < 190]
        if xs:
            l=min(l,xs[0]); r=max(r,xs[-1]); t=min(t,y); b=max(b,y)
    return f"page {page}: ink starts left={l/100:.2f}in top={t/100:.2f}in; ends right={(w-1-r)/100:.2f}in bottom={(h-1-b)/100:.2f}in from the edges (page {w/100}x{h/100}in)"
for p in (1,2): print(bbox(sys.argv[1], p))
