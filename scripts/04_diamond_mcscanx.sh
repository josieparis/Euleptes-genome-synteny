#!/bin/bash

## all vs all DIAMOND blastp, then MCScanX (default parameters)

## Set your master path
MASTER=<dir>/Euleptes-genome-synteny
cd $MASTER/work

diamond makedb --in all.pep -d allpep
diamond blastp -d allpep -q all.pep -o mcscanx.blast --evalue 1e-10 --max-target-seqs 5 --outfmt 6

## MCScanX reads mcscanx.gff and mcscanx.blast, and writes mcscanx.collinearity
MCScanX mcscanx
