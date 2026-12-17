#!/usr/bin/env python3
## order the H. binoei and T. roborowskii chromosomes to follow E. europaea, and flip them if they are mostly inverted
## also sets the chromosome colour (dark grey)
## writes results/{hbin,eeur,tror}.chr.len for NGenomeSyn (chr, start, end, colour)
import json

## run from the main folder
GREY = "fill=#3A3A3A\tstroke=#3A3A3A"

## chromosome lengths from the NCBI sequence reports
def get_lengths(acc):
    lengths = {}
    for line in open(f"data/{acc}/sequence_report.jsonl"):
        r = json.loads(line)
        if r["role"] == "assembled-molecule" and r["assignedMoleculeLocationType"] == "Chromosome":
            lengths[r["chrName"]] = r["length"]
    return lengths

## E. europaea stays in its own order
eeur_len = get_lengths("GCF_029931775.1")
eeur_order = list(eeur_len)
out = open("results/eeur.chr.len", "w")
for c in eeur_order:
    print(c, 1, eeur_len[c], GREY, sep="\t", file=out)
out.close()

## eeur_col is the column where the E. europaea chromosome is in the link file, other_col is the other species
for name, acc, link, eeur_col, other_col in [("hbin", "GCF_032191835.1", "hbin_eeur.link", 3, 0),
                                             ("tror", "GCA_051473905.1", "eeur_tror.link", 0, 3)]:
    lengths = get_lengths(acc)

    ## add up the synteny between each pair of chromosomes
    syn = {}
    for c in lengths:
        syn[c] = {}
    for line in open("results/" + link):
        f = line.split()
        eeur = f[eeur_col]
        other = f[other_col]
        e1, e2 = int(f[eeur_col + 1]), int(f[eeur_col + 2])
        o1, o2 = int(f[other_col + 1]), int(f[other_col + 2])
        size = abs(o2 - o1)
        if eeur not in syn[other]:
            syn[other][eeur] = {"total": 0, "inverted": 0, "mid": 0}
        syn[other][eeur]["total"] += size
        syn[other][eeur]["mid"] += size * (e1 + e2) / 2
        if e1 > e2 or o1 > o2:
            syn[other][eeur]["inverted"] += size

    ## best E. europaea match for each chromosome, and where on it
    rows = []
    for c in lengths:
        best = max(syn[c], key=lambda e: syn[c][e]["total"])
        total = syn[c][best]["total"]
        mid = syn[c][best]["mid"] / total
        flip = syn[c][best]["inverted"] > total / 2
        rows.append((eeur_order.index(best), mid, c, best, flip))
    rows.sort()

    ## write, start and end are swapped for flipped chromosomes
    out = open(f"results/{name}.chr.len", "w")
    for rank, mid, c, best, flip in rows:
        if flip:
            print(c, lengths[c], 1, GREY, sep="\t", file=out)
        else:
            print(c, 1, lengths[c], GREY, sep="\t", file=out)
        print(name, c, "-> Eeu" + best, "flipped" if flip else "")
    out.close()
