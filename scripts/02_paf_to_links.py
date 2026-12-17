#!/usr/bin/env python3
## join up the minimap2 alignments into synteny blocks between E. europaea and T. roborowskii
## writes results/eeur_tror.link (eeur chr, start, end, tror chr, start, end)

## run from the main folder
MIN_ALN = 2000        # shortest alignment to keep (bp)
MIN_MAPQ = 5          # lowest mapping quality to keep
MAX_GAP = 500000      # biggest gap to join across, in both genomes
MIN_BLOCK = 150000    # shortest block to keep

## read in the paf, primary alignments only, grouped by chromosome pair and strand
alns = {}
for line in open("work/tror_vs_eeur.paf"):
    f = line.split()
    if "tp:A:P" not in line:
        continue
    if int(f[10]) < MIN_ALN or int(f[11]) < MIN_MAPQ:
        continue
    key = (f[5], f[0], f[4])     # eeur chr, tror chr, strand
    if key not in alns:
        alns[key] = []
    alns[key].append([int(f[7]), int(f[8]), int(f[2]), int(f[3])])

## join neighbouring alignments into blocks
out = open("results/eeur_tror.link", "w")
n = 0
total = 0
for eeur, tror, strand in alns:
    hits = alns[(eeur, tror, strand)]
    hits.sort(key=lambda x: x[0])     # sort by position in E. europaea

    blocks = [hits[0]]
    for hit in hits[1:]:
        last = blocks[-1]
        eeur_gap = hit[0] - last[1]
        if strand == "+":
            tror_gap = hit[2] - last[3]
        else:
            tror_gap = last[2] - hit[3]
        if eeur_gap <= MAX_GAP and abs(tror_gap) <= MAX_GAP:
            last[1] = max(last[1], hit[1])
            last[2] = min(last[2], hit[2])
            last[3] = max(last[3], hit[3])
        else:
            blocks.append(hit)

    ## write the big blocks, swap the T. roborowskii start and end if inverted
    for b in blocks:
        if b[1] - b[0] < MIN_BLOCK:
            continue
        n += 1
        total += b[1] - b[0]
        if strand == "+":
            print(eeur, b[0], b[1], tror, b[2], b[3], sep="\t", file=out)
        else:
            print(eeur, b[0], b[1], tror, b[3], b[2], sep="\t", file=out)
out.close()

print(n, "blocks,", round(total / 1e9, 2), "Gb of E. europaea")
