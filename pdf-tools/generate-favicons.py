#!/usr/bin/env python3
"""Generate favicon PNGs from the SVG using only stdlib (no Pillow needed).
We embed a minimal PNG pixel-art icon as base64 fallback if cairosvg isn't available."""

import os, struct, zlib, base64

# Minimal 32x32 purple lightning bolt favicon as raw PNG
# We'll generate a proper purple square with lightning bolt using pure Python PNG

def make_png(size):
    """Create a simple purple gradient PNG with a white lightning bolt."""
    # Create pixel data
    pixels = []
    cx, cy = size // 2, size // 2
    r = size // 2

    for y in range(size):
        row = []
        for x in range(size):
            # Rounded square check
            mx = max(abs(x - cx) - (r - r//5), 0)
            my = max(abs(y - cy) - (r - r//5), 0)
            dist = mx*mx + my*my
            corner_r = (r//5)*(r//5)

            if dist > corner_r:
                row.extend([0, 0, 0, 0])  # transparent outside rounded corners
                continue

            # Gradient purple background
            t = (x + y) / (size * 2)
            pr = int(129 + (109 - 129) * t)   # 818CF8 → 6D28D9
            pg = int(140 + (40 - 140) * t)
            pb = int(248 + (217 - 248) * t)

            # Lightning bolt (scaled to size)
            s = size / 34.0
            # Points of the bolt path: M20 6L12 18h7l-4 10 13-14h-8l4-8z
            # Simplified: check if pixel is in the bolt shape
            xn = x / s  # normalized to 34x34 space
            yn = y / s

            in_bolt = False
            # Top triangle: roughly x in [12,20], y in [6,18], x > 20 - (yn-6)*8/12
            # Bottom triangle: roughly x in [8,21], y in [18,28]
            # Simplified approximation
            if 11 < xn < 21 and 5 < yn < 13:
                # upper part - slant right
                if xn > 20 - (yn - 5) * 0.7:
                    in_bolt = True
            if 7 < xn < 22 and 13 < yn < 29:
                # lower part
                if xn < 22 - (yn - 13) * 0.6:
                    in_bolt = True

            if in_bolt:
                row.extend([255, 255, 255, 242])  # white with slight alpha
            else:
                row.extend([pr, pg, pb, 255])

        pixels.append(bytes(row))

    return encode_png(size, size, pixels)


def encode_png(width, height, rows):
    def chunk(tag, data):
        c = struct.pack('>I', len(data)) + tag + data
        return c + struct.pack('>I', zlib.crc32(tag + data) & 0xffffffff)

    raw = b''
    for row in rows:
        raw += b'\x00' + row  # filter byte = None

    sig = b'\x89PNG\r\n\x1a\n'
    ihdr = chunk(b'IHDR', struct.pack('>IIBBBBB', width, height, 8, 6, 0, 0, 0))
    idat = chunk(b'IDAT', zlib.compress(raw, 9))
    iend = chunk(b'IEND', b'')
    return sig + ihdr + idat + iend


out_dir = os.path.dirname(__file__)

# Generate 32x32
png32 = make_png(32)
with open(os.path.join(out_dir, 'favicon-32x32.png'), 'wb') as f:
    f.write(png32)
print('favicon-32x32.png written')

# Generate 16x16
png16 = make_png(16)
with open(os.path.join(out_dir, 'favicon-16x16.png'), 'wb') as f:
    f.write(png16)
print('favicon-16x16.png written')

# Generate 180x180 apple touch icon
png180 = make_png(180)
with open(os.path.join(out_dir, 'apple-touch-icon.png'), 'wb') as f:
    f.write(png180)
print('apple-touch-icon.png written')

print('Done.')
