#!/bin/bash

## align T. roborowskii to E. europaea with minimap2 (T. roborowskii has no annotation, so this one is DNA-based)

## Set your master path
MASTER=<dir>/Euleptes-genome-synteny
cd $MASTER
mkdir -p work

## keep the chromosomes only and rename them 1, 2, 3 ...
for i in GCF_029931775.1:Eeur GCA_051473905.1:Tror; do
ACC=${i%%:*}
NAME=${i##*:}
awk '/^>/{keep=0; if(match($0, /chromosome [0-9]+,/)){keep=1; split(substr($0, RSTART, RLENGTH), a, /[ ,]/); print ">"a[2]}; next} keep' data/$ACC/*_genomic.fna > work/$NAME.chr.fa
samtools faidx work/$NAME.chr.fa
done

## align
minimap2 -t 16 -cx asm20 work/Eeur.chr.fa work/Tror.chr.fa > work/tror_vs_eeur.paf
