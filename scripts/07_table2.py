#!/usr/bin/env python3
## Table 2: where the E. europaea chromosomes that are joined in T. roborowskii are found in H. binoei
## genes = reciprocal best hits from DIAMOND, span = sequence covered by the MCScanX blocks
## writes results/table2.tsv and results/rbh_per_chromosome.tsv (gene counts for all the chromosomes)

## run from the main folder

## gene positions
pos = {}
for line in open("work/mcscanx.gff"):
    f = line.split()
    pos[f[1]] = (f[0][:2], f[0][2:])     # species, chr

## best hit of each protein in the other species (highest bit score)
best = {}
score = {}
for line in open("work/mcscanx.blast"):
    f = line.split()
    query, hit, bits = f[0], f[1], float(f[11])
    if pos[query][0] == pos[hit][0]:
        continue
    if query not in best or bits > score[query]:
        best[query] = hit
        score[query] = bits

## count the reciprocal best hits per chromosome pair
genes = {}
n = 0
for gene in best:
    hit = best[gene]
    if pos[gene][0] == "ee" and hit in best and best[hit] == gene:
        n += 1
        eeur = pos[gene][1]
        hbin = pos[hit][1]
        if eeur not in genes:
            genes[eeur] = {}
        genes[eeur][hbin] = genes[eeur].get(hbin, 0) + 1
print(n, "reciprocal best hits")

out = open("results/rbh_per_chromosome.tsv", "w")
print("eeur_chr", "hbin_chr", "n_genes", sep="\t", file=out)
for eeur in sorted(genes, key=int):
    for hbin in sorted(genes[eeur], key=int):
        print(eeur, hbin, genes[eeur][hbin], sep="\t", file=out)
out.close()

## span of the blocks on E. europaea, without counting overlapping blocks twice
blocks = {}
for line in open("results/hbin_eeur.link"):
    f = line.split()
    start = min(int(f[4]), int(f[5]))
    end = max(int(f[4]), int(f[5]))
    if f[3] not in blocks:
        blocks[f[3]] = {}
    if f[0] not in blocks[f[3]]:
        blocks[f[3]][f[0]] = []
    blocks[f[3]][f[0]].append((start, end))

span = {}
for eeur in blocks:
    span[eeur] = {}
    for hbin in blocks[eeur]:
        covered = 0
        last_end = 0
        for start, end in sorted(blocks[eeur][hbin]):
            if end > last_end:
                covered += end - max(start, last_end)
                last_end = end
        span[eeur][hbin] = covered

## turn the counts into percentages, leave out anything below 3%
def percentages(counts):
    total = sum(counts.values())
    text = []
    for hbin in sorted(counts, key=counts.get, reverse=True):
        pc = 100 * counts[hbin] / total
        if pc >= 3:
            text.append(f"Hbi{hbin}: {pc:.1f}%")
    return "; ".join(text)

## the three pairs
out = open("results/table2.tsv", "w")
print("eeur_chr", "tror_chr", "n_genes", "genes_on_hbin", "span_on_hbin", sep="\t", file=out)
for eeur, tror in [("7", "1"), ("10", "1"), ("6", "2"), ("15", "2"), ("12", "4"), ("16", "4")]:
    print("Eeu" + eeur, "Tro" + tror, sum(genes[eeur].values()),
          percentages(genes[eeur]), percentages(span[eeur]), sep="\t", file=out)
out.close()
print(open("results/table2.tsv").read())
