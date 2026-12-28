#!/usr/bin/env python3

"""
mkcover form the PSBBN Definitive Project
Copyright (C) 2024-2026 CosmicScale

<https://github.com/CosmicScale/PSBBN-Definitive-Project>

SPDX-License-Identifier: GPL-3.0-or-later

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.

This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
GNU General Public License for more details.

You should have received a copy of the GNU General Public License
along with this program.  If not, see <https://www.gnu.org/licenses/>.
"""

import sys
import struct
from pathlib import Path
from PIL import Image

BINS = 32768
LEVELS = 8
CLEAR = 4
OPAQUE = 124

HEADER_SIZE = 64
CLUT_SIZE = 1024
MAX_COLORS = 256

# Histogram binning

def bin_channel(bin_value, axis):
    return (bin_value >> (10 - 5 * axis)) & 31


def bin_of(pixel):
    r, g, b, a = pixel

    return (
        (r >> 3) << 10 |
        (g >> 3) << 5 |
        (b >> 3)
    )

# Colour distance

def color_distance(c, r, g, b):
    dr = r - c[0]
    dg = g - c[1]
    db = b - c[2]

    return dr * dr + dg * dg + db * db

# Median cut box measurement

class CutBox:

    def __init__(self, start, count, pixels):
        self.start = start
        self.count = count
        self.pixels = pixels
        self.axis = 0
        self.range = 0

def measure_box(box, bins):

    lo = [31, 31, 31]
    hi = [0, 0, 0]

    for i in range(box.start, box.start + box.count):

        b = bins[i]

        for c in range(3):

            v = bin_channel(b, c)

            if v < lo[c]:
                lo[c] = v

            if v > hi[c]:
                hi[c] = v

    box.axis = 0

    for c in range(1, 3):

        if hi[c] - lo[c] > hi[box.axis] - lo[box.axis]:
            box.axis = c

    box.range = hi[box.axis] - lo[box.axis]

# Stable counting sort

def sort_box(box, bins):

    start = [0] * 32

    for i in range(box.count):

        b = bins[box.start + i]
        start[bin_channel(b, box.axis)] += 1

    n = 0

    for v in range(32):

        c = start[v]
        start[v] = n
        n += c

    tmp = [0] * box.count

    for i in range(box.count):

        b = bins[box.start + i]
        axis_value = bin_channel(b, box.axis)

        tmp[start[axis_value]] = b
        start[axis_value] += 1

    bins[box.start:box.start + box.count] = tmp

# Median-cut

def cut_boxes(hist, bins, max_boxes):

    nbins = len(bins)

    if nbins == 0 or max_boxes <= 0:
        return []

    total_pixels = sum(hist[b] for b in bins)

    boxes = [
        CutBox(0, nbins, total_pixels)
    ]

    measure_box(boxes[0], bins)

    while len(boxes) < max_boxes:

        box = None
        best = 0

        for candidate in boxes:

            score = candidate.pixels * candidate.range

            if (
                candidate.count > 1
                and candidate.range > 0
                and score >= best
            ):
                best = score
                box = candidate

        if box is None:
            break

        sort_box(box, bins)

        half = box.pixels // 2
        pixel_sum = 0
        cut = 0

        while cut < box.count - 1:
            pixel_sum += hist[bins[box.start + cut]]

            if pixel_sum >= half:
                break

            cut += 1

        if pixel_sum >= half:
            cut += 1

        new_box = CutBox(
            box.start + cut,
            box.count - cut,
            box.pixels - pixel_sum
        )

        box.count = cut
        box.pixels = pixel_sum

        measure_box(box, bins)
        measure_box(new_box, bins)

        boxes.append(new_box)

    return boxes

# Nearest-colour reassignment

def move_bins(clut, sums, bins, mapping):

    n = len(clut)

    lo = [255, 255, 255]
    hi = [0, 0, 0]

    for k in range(n):

        if sums[k][3] == 0:
            continue

        for c in range(3):

            if clut[k][c] < lo[c]:
                lo[c] = clut[k][c]

            if clut[k][c] > hi[c]:
                hi[c] = clut[k][c]

    axis = 0

    for c in range(1, 3):

        if hi[c] - lo[c] > hi[axis] - lo[axis]:
            axis = c

    order = []

    for k in range(n):

        if sums[k][3] == 0:
            continue

        j = len(order)

        while j > 0 and clut[order[j - 1]][axis] > clut[k][axis]:
            j -= 1

        order.insert(j, k)

    m = len(order)

    positions = [0] * 256
    j = 0

    for i in range(256):

        while j < m and clut[order[j]][axis] < i:
            j += 1

        positions[i] = j

    for b in bins:

        r = bin_channel(b, 0) * 8 + 4
        g = bin_channel(b, 1) * 8 + 4
        bl = bin_channel(b, 2) * 8 + 4

        x = bin_channel(b, axis) * 8 + 4

        own = mapping[b]
        best_k = own

        best_d = color_distance(
            clut[own], r, g, bl
        )

        for j in range(positions[x], m):

            k = order[j]

            dx = clut[k][axis] - x

            if dx * dx > best_d:
                break

            d = color_distance(
                clut[k], r, g, bl
            )

            if (
                d < best_d
                or (d == best_d and best_k != own and k < best_k)
            ):
                best_d = d
                best_k = k

        for j in range(positions[x] - 1, -1, -1):

            k = order[j]

            dx = x - clut[k][axis]

            if dx * dx > best_d:
                break

            d = color_distance(
                clut[k], r, g, bl
            )

            if (
                d < best_d
                or (d == best_d and best_k != own and k < best_k)
            ):
                best_d = d
                best_k = k

        mapping[b] = best_k

# TIM2 encoder

def encode_tim2(rgba, width, height, ctime):

    if not isinstance(ctime, bytes) or len(ctime) != 8:
        raise ValueError("ctime must contain exactly 8 bytes.")

    if (
        width <= 0 or height <= 0
        or width > 256 or height > 256
    ):
        raise ValueError(
            "Sony encoder supports dimensions from 1x1 to 256x256."
        )

    npix = width * height

    if len(rgba) != npix:
        raise ValueError("Incorrect pixel count.")

    hist = [0] * BINS
    level = [[0] * 5 for _ in range(LEVELS)]

    has_clear = False

    for p in rgba:

        r, g, b, a = p

        if a < CLEAR:

            has_clear = True

        elif a < OPAQUE:

            l = level[a >> 4]

            l[0] += r
            l[1] += g
            l[2] += b
            l[3] += a
            l[4] += 1

        else:

            index = bin_of(p)

            if hist[index] != 0xFFFF:
                hist[index] += 1

    clut = [[0, 0, 0, 0] for _ in range(MAX_COLORS)]

    level_entry = [-1] * LEVELS

    first = 1 if has_clear else 0

    for k in range(LEVELS):

        if level[k][4] != 0:

            n = level[k][4]

            level_entry[k] = first

            clut[first][0] = (level[k][0] + n // 2) // n
            clut[first][1] = (level[k][1] + n // 2) // n
            clut[first][2] = (level[k][2] + n // 2) // n
            clut[first][3] = (level[k][3] + n // 2) // n

            first += 1

    bins = [
        i for i in range(BINS)
        if hist[i] != 0
    ]

    boxes = cut_boxes(
        hist,
        bins,
        MAX_COLORS - first
    )

    nboxes = len(boxes)

    mapping = [0] * BINS

    for k, box in enumerate(boxes):

        for i in range(box.start, box.start + box.count):

            mapping[bins[i]] = k

    pixels = bytearray(npix)

    sums = [[0, 0, 0, 0] for _ in range(MAX_COLORS)]

    for pass_number in range(2):

        sums = [[0, 0, 0, 0] for _ in range(MAX_COLORS)]

        for i, p in enumerate(rgba):

            r, g, b, a = p

            if a < CLEAR:

                pixels[i] = 0

            elif a < OPAQUE:

                pixels[i] = level_entry[a >> 4]

            else:

                box = mapping[bin_of(p)]

                s = sums[box]

                s[0] += r
                s[1] += g
                s[2] += b
                s[3] += 1

                pixels[i] = first + box

        for k in range(nboxes):

            n = sums[k][3]
            c = clut[first + k]

            if n != 0:

                c[0] = (sums[k][0] + n // 2) // n
                c[1] = (sums[k][1] + n // 2) // n
                c[2] = (sums[k][2] + n // 2) // n

            c[3] = 0x80

        if pass_number == 0 and nboxes:

            move_bins(
                clut[first:first + nboxes],
                sums[:nboxes],
                bins,
                mapping
            )

    palette_bytes = bytearray()

    for color in clut:

        palette_bytes.extend(bytes(color))

    assert len(palette_bytes) == CLUT_SIZE

    output = bytearray(HEADER_SIZE + npix + CLUT_SIZE)

    output[8:16] = ctime
    output[0:4] = b"TIM2"
    output[4] = 4
    output[6:8] = struct.pack("<H", 1)

    h = 16

    total_size = 48 + npix + CLUT_SIZE

    struct.pack_into("<I", output, h + 0, total_size)
    struct.pack_into("<I", output, h + 4, CLUT_SIZE)
    struct.pack_into("<I", output, h + 8, npix)
    struct.pack_into("<H", output, h + 12, 48)
    struct.pack_into("<H", output, h + 14, 256)

    output[h + 16] = 0
    output[h + 17] = 1
    output[h + 18] = 0x83
    output[h + 19] = 5

    struct.pack_into("<H", output, h + 20, width)
    struct.pack_into("<H", output, h + 22, height)

    output[HEADER_SIZE:HEADER_SIZE + npix] = pixels

    output[HEADER_SIZE + npix:] = palette_bytes

    return bytes(output)

# PNG loader and alpha conversion

def png_to_tim2(input_path, ctime):

    input_path = Path(input_path)

    if not input_path.is_file():
        raise FileNotFoundError(
            f"Input file does not exist: {input_path}"
        )

    with Image.open(input_path) as img:

        img = img.convert("RGBA")
        width, height = img.size

        rgba = [
            (r, g, b, (a + 1) >> 1)
            for r, g, b, a in img.getdata()
        ]

    tim2_data = encode_tim2(
        rgba,
        width,
        height,
        ctime
    )

    output_path = input_path.parent / "cover.tm2"

    try:
            with open(output_path, "wb") as f:
                f.write(tim2_data)

    except OSError:
        raise OSError(f"failed to write {output_path}")

    print(
        f"[+] Created TIM2: {output_path}"
    )

# ctime validation and hexadecimal conversion

def parse_ctime(value):

    if (
        len(value) != 16
        or any(c not in "0123456789abcdefABCDEF" for c in value)
    ):
        raise ValueError(f"bad ctime: {value}")

    ctime = bytes.fromhex(value)

    return ctime

# Main

if __name__ == "__main__":

    if len(sys.argv) != 3:

        print(
            f"Usage: python {sys.argv[0]} <ctime_hex> <input.png>"
        )

        sys.exit(1)

    try:

        ctime = parse_ctime(sys.argv[1])
        input_path = sys.argv[2]

        png_to_tim2(input_path, ctime)

    except Exception as e:

        print(f"Error: {e}")
        sys.exit(1)
