#!/usr/bin/env python3
"""burrows_wheeler - Burrows-Wheeler Transform for compression."""
import sys
def bwt_encode(text):
    text+="$"; n=len(text)
    rotations=sorted(text[i:]+text[:i] for i in range(n))
    last="".join(r[-1] for r in rotations)
    idx=rotations.index(text)
    return last, idx
def bwt_decode(bwt, idx):
    n=len(bwt); table=[""]*n
    for _ in range(n):
        table=[bwt[i]+table[i] for i in range(n)]
        table.sort()
    return table[idx].rstrip("$")
if __name__=="__main__":
    text=sys.argv[1] if len(sys.argv)>1 else "banana"
    encoded,idx=bwt_encode(text); decoded=bwt_decode(encoded,idx)
    print(f"Original: {text}"); print(f"BWT: {encoded} (idx={idx})")
    print(f"Decoded: {decoded} (match: {decoded==text})")
    # Show how BWT groups similar chars
    from collections import Counter
    runs=1
    for i in range(1,len(encoded)):
        if encoded[i]!=encoded[i-1]: runs+=1
    print(f"Runs in BWT: {runs} vs original: {sum(1 for i in range(1,len(text)) if text[i]!=text[i-1])+1}")
