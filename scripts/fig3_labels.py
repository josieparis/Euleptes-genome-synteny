#!/usr/bin/env python3
## tidy the labels in the NGenomeSyn svg: moves the chromosome numbers onto the middle of the chromosomes
## (on a white background so you can read them) and lines the species names up with their chromosomes
## writes results/figure3.svg
import re

## run from the main folder
ROWS = [96, 302, 508]     # middle of the three rows of chromosomes (from up, ChrWidth and the link height in fig3.conf)
CHR_WIDTH = 26

svg = open("results/figure3.raw.svg").read()

## get all the labels, then take them out of the svg
labels = re.findall(r'<text[^>]*>[^<]*</text>', svg)
svg = re.sub(r'<text[^>]*>[^<]*</text>', '', svg)

boxes = []
names = []
last_right = {96: 0, 302: 0, 508: 0}     # right edge of the last number in each row

for label in labels:
    x = float(re.search(r' x="([^"]*)"', label).group(1))
    y = float(re.search(r' y="([^"]*)"', label).group(1))
    size = float(re.search(r'font-size="([^"]*)"', label).group(1))
    text = re.search(r'>([^<]*)<', label).group(1)
    row = min(ROWS, key=lambda r: abs(r - y))
    new_y = row

    ## chromosome numbers (the species names are in italics)
    if "italic" not in label:
        height = 1.24 * size
        width = max(height, (0.556 * len(text) + 0.3) * size)

        ## if it would overlap the number before it, move it off the chromosome and draw a small line to it
        if x - width / 2 < last_right[row] + 3:
            side = 1 if row == 508 else -1     # below for the bottom row, above for the others
            edge = row + side * CHR_WIDTH / 2
            new_y = edge + side * (5 + height / 2)
            boxes.append(f'<line x1="{x}" y1="{edge}" x2="{x}" y2="{edge + side * 5}" stroke="#8A8A8A" stroke-width="1"/>')
        else:
            last_right[row] = x + width / 2

        boxes.append(f'<rect x="{x - width / 2}" y="{new_y - height / 2}" width="{width}" height="{height}" rx="{height / 2}" '
                     'fill="#FFFFFF" fill-opacity="0.82" stroke="#9A9A9A" stroke-opacity="0.55"/>')

    names.append(re.sub(r' y="[^"]*"', f' y="{new_y + 0.355 * size}"', label))

## put the labels back on top
svg = svg.replace("</svg>", "\n".join(boxes + names) + "\n</svg>")
open("results/figure3.svg", "w").write(svg)
