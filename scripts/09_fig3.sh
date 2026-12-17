#!/bin/bash

## Figure 3

## Set your master path
MASTER=<dir>/Euleptes-genome-synteny
cd $MASTER

perl NGenomeSyn -InConf scripts/fig3.conf -OutPut results/figure3.raw.svg
python3 scripts/fig3_labels.py
rsvg-convert -d 200 -p 200 -b white results/figure3.svg -o results/figure3.png
rsvg-convert -f pdf -b white results/figure3.svg -o results/figure3.pdf
