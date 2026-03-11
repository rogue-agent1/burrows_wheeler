#!/usr/bin/env python3
"""Burrows-Wheeler Transform — reversible string transform for compression.

One file. Zero deps. Does one thing well.

BWT groups similar characters together, making the output highly compressible.
Used in bzip2. Includes inverse transform.
"""
import sys

def bwt(s, sentinel='$'):
    """Forward BWT. Returns (transformed string, original index)."""
    s = s + sentinel
    n = len(s)
    rotations = sorted(range(n), key=lambda i: s[i:] + s[:i])
    transformed = ''.join(s[(r - 1) % n] for r in rotations)
    orig_idx = rotations.index(0)
    return transformed, orig_idx

def ibwt(transformed, orig_idx):
    """Inverse BWT."""
    n = len(transformed)
    table = [''] * n
    for _ in range(n):
        table = sorted(transformed[i] + table[i] for i in range(n))
    for row in table:
        if row.endswith('$'):
            return row[:-1]
    return table[orig_idx][:-1]

def bwt_sa(s, sentinel='$'):
    """BWT via suffix array (more efficient)."""
    s = s + sentinel
    n = len(s)
    sa = sorted(range(n), key=lambda i: s[i:])
    transformed = ''.join(s[(i - 1) % n] for i in sa)
    orig_idx = sa.index(0)
    return transformed, orig_idx

def move_to_front_encode(s):
    """MTF encoding — often applied after BWT."""
    alphabet = list(sorted(set(s)))
    result = []
    for c in s:
        idx = alphabet.index(c)
        result.append(idx)
        alphabet.insert(0, alphabet.pop(idx))
    return result

def move_to_front_decode(encoded, alphabet):
    alphabet = list(alphabet)
    result = []
    for idx in encoded:
        c = alphabet[idx]
        result.append(c)
        alphabet.insert(0, alphabet.pop(idx))
    return ''.join(result)

def main():
    text = "banana"
    print(f"Original: '{text}'")
    t, idx = bwt(text)
    print(f"BWT:      '{t}' (orig_idx={idx})")
    restored = ibwt(t, idx)
    print(f"Inverse:  '{restored}'")
    assert restored == text, "Round-trip failed!"
    print("✓ Round-trip verified")

    # MTF
    mtf = move_to_front_encode(t)
    print(f"\nMTF encode of '{t}': {mtf}")
    alphabet = sorted(set(t))
    decoded = move_to_front_decode(mtf, alphabet)
    print(f"MTF decode: '{decoded}'")
    assert decoded == t

    # Compression demo
    texts = ["abracadabra", "mississippi", "the quick brown fox"]
    print(f"\n{'Text':25s} {'BWT':25s} MTF zeros")
    for text in texts:
        t, _ = bwt(text)
        mtf = move_to_front_encode(t)
        zeros = sum(1 for x in mtf if x == 0)
        print(f"'{text:23s}' '{t:23s}' {zeros}/{len(mtf)}")

if __name__ == "__main__":
    main()
