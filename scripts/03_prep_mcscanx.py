#!/usr/bin/env python3
## get the E. europaea and H. binoei proteins ready for DIAMOND and MCScanX
## keeps the longest protein for each gene, and only genes on chromosomes
## writes work/mcscanx.gff (chr, protein, start, end) and work/all.pep
import json, os

## run from the main folder
os.makedirs("work", exist_ok=True)
gff_out = open("work/mcscanx.gff", "w")
pep_out = open("work/all.pep", "w")

for sp, acc in [("ee", "GCF_029931775.1"), ("hb", "GCF_032191835.1")]:

    ## chromosome names
    chrom = {}
    for line in open(f"data/{acc}/sequence_report.jsonl"):
        r = json.loads(line)
        if r["role"] == "assembled-molecule" and r["assignedMoleculeLocationType"] == "Chromosome":
            chrom[r["refseqAccession"]] = r["chrName"]

    ## start, end and CDS length of every protein
    prot = {}
    for line in open(f"data/{acc}/genomic.gff"):
        f = line.rstrip("\n").split("\t")
        if len(f) < 9 or f[2] != "CDS" or f[0] not in chrom or "protein_id=" not in f[8]:
            continue
        pid = f[8].split("protein_id=")[1].split(";")[0]
        gene = f[8].split("GeneID:")[1].split(",")[0].split(";")[0]
        start = int(f[3])
        end = int(f[4])
        if pid not in prot:
            prot[pid] = {"gene": gene, "chr": chrom[f[0]], "start": start, "end": end, "len": 0}
        prot[pid]["start"] = min(prot[pid]["start"], start)
        prot[pid]["end"] = max(prot[pid]["end"], end)
        prot[pid]["len"] += end - start + 1

    ## longest protein per gene
    longest = {}
    for pid in prot:
        gene = prot[pid]["gene"]
        if gene not in longest or prot[pid]["len"] > prot[longest[gene]]["len"]:
            longest[gene] = pid
    keep = set(longest.values())

    ## write the MCScanX gff (chromosomes are named ee1, hb1 etc)
    for pid in longest.values():
        p = prot[pid]
        print(sp + p["chr"], pid, p["start"], p["end"], sep="\t", file=gff_out)

    ## write the proteins
    write = False
    for line in open(f"data/{acc}/protein.faa"):
        if line.startswith(">"):
            pid = line[1:].split()[0]
            write = pid in keep
            if write:
                print(">" + pid, file=pep_out)
        elif write:
            pep_out.write(line)

    print(acc, len(chrom), "chromosomes,", len(keep), "genes")

gff_out.close()
pep_out.close()
