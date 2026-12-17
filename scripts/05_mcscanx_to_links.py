#!/usr/bin/env python3
## convert the MCScanX blocks between H. binoei and E. europaea into links for NGenomeSyn
## writes results/hbin_eeur.link (hbin chr, start, end, eeur chr, start, end)

## run from the main folder

## gene positions
pos = {}
for line in open("work/mcscanx.gff"):
    f = line.split()
    pos[f[1]] = (f[0][:2], f[0][2:], int(f[2]), int(f[3]))     # species, chr, start, end

## read in the blocks, only keep gene pairs between the two species
blocks = []
for line in open("work/mcscanx.collinearity"):
    if line.startswith("## Alignment"):
        blocks.append([])
        continue
    if line.startswith("#"):
        continue
    f = line.split()
    gene1 = pos[f[-3]]
    gene2 = pos[f[-2]]
    if gene1[0] == "hb" and gene2[0] == "ee":
        blocks[-1].append((gene1, gene2))
    if gene1[0] == "ee" and gene2[0] == "hb":
        blocks[-1].append((gene2, gene1))

out = open("results/hbin_eeur.link", "w")
n = 0
for block in blocks:
    if len(block) == 0:
        continue
    n += 1
    hbin = [pair[0] for pair in block]
    eeur = [pair[1] for pair in block]
    hbin_start = min([g[2] for g in hbin])
    hbin_end = max([g[3] for g in hbin])
    eeur_start = min([g[2] for g in eeur])
    eeur_end = max([g[3] for g in eeur])

    ## does the gene order go the same way in both species? (covariance of the gene midpoints)
    hbin_mid = [(g[2] + g[3]) / 2 for g in hbin]
    eeur_mid = [(g[2] + g[3]) / 2 for g in eeur]
    hbin_mean = sum(hbin_mid) / len(block)
    eeur_mean = sum(eeur_mid) / len(block)
    cov = 0
    for i in range(len(block)):
        cov += (hbin_mid[i] - hbin_mean) * (eeur_mid[i] - eeur_mean)

    ## swap the E. europaea start and end if inverted
    if cov < 0:
        eeur_start, eeur_end = eeur_end, eeur_start
    print(hbin[0][1], hbin_start, hbin_end, eeur[0][1], eeur_start, eeur_end, sep="\t", file=out)
out.close()

print(n, "blocks between H. binoei and E. europaea")
