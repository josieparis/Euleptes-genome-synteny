#### GitHub repo containing scripts pertaining to the article:

## Chromosome-level genome assembly of the European leaf-toed gecko, *Euleptes europaea*

#### Josephine R. Paris, Linelle Abueg, Sarah Pelan, Ying Sims, Tatiana Tilley, Jacquelyn Mountcastle, Jennifer Balacco, Brian O'Toole, Olivier Fedrigo, Giulio Formenti, Erich D. Jarvis, Daniele Canestrelli, Daniele Salvi

----------------------------------------------------------

These are the scripts for the synteny analysis (Figure 3 and Table 2). Everything else in the paper was run with published software, see the Methods.

We compared *E. europaea* with two other geckos:

| Species | Assembly | Chromosomes | Compared using |
| ------------- | ------------- | ------------- | ------------- |
| *Euleptes europaea* | GCF_029931775.1 | 21 | |
| *Teratoscincus roborowskii* | GCA_051473905.1 | 18 | whole genome alignment (minimap2) |
| *Heteronotia binoei* | GCF_032191835.1 | 21 | gene order (DIAMOND and MCScanX) |

*T. roborowskii* doesn't have an annotation, so it was aligned at the DNA level. *H. binoei* is more distantly related, so we used the proteins.

### Data

Download the three assemblies from [NCBI Datasets](https://www.ncbi.nlm.nih.gov/datasets/genome/) and put each one in `data/<accession>`:

| Folder | Files needed |
| ------------- | ------------- |
| `data/GCF_029931775.1` | genome (`*_genomic.fna`), `genomic.gff`, `protein.faa`, `sequence_report.jsonl` |
| `data/GCF_032191835.1` | `genomic.gff`, `protein.faa`, `sequence_report.jsonl` |
| `data/GCA_051473905.1` | genome (`*_genomic.fna`), `sequence_report.jsonl` |

### Scripts

Run them in order. The shell scripts use `MASTER=<dir>/Euleptes-genome-synteny`, and the python scripts are run from the main folder (e.g. `python3 scripts/02_paf_to_links.py`). Big files go in `work`.

| Script | What it does |
| ------------- | ------------- |
| `01_minimap2_tror.sh` | gets the chromosomes and aligns *T. roborowskii* to *E. europaea* |
| `02_paf_to_links.py` | joins the alignments into synteny blocks (293 blocks) |
| `03_prep_mcscanx.py` | longest protein per gene for *E. europaea* (18,461) and *H. binoei* (20,224) |
| `04_diamond_mcscanx.sh` | all vs all DIAMOND, then MCScanX |
| `05_mcscanx_to_links.py` | converts the MCScanX blocks into links (233 blocks) |
| `06_order_chroms.py` | orders and flips the chromosomes to follow *E. europaea* |
| `07_table2.py` | Table 2, including the reciprocal best hits (16,355 gene pairs) |
| `08_colour_links.py` | colours the links by *E. europaea* chromosome |
| `09_fig3.sh` | Figure 3 (uses `fig3.conf` and `fig3_labels.py`) |

The scripts were tidied up for this repo, and checked to give the same blocks, table and figure as in the paper.

### Results

| File | Contents |
| ------------- | ------------- |
| `results/eeur_tror.link` | synteny blocks between *E. europaea* and *T. roborowskii* |
| `results/hbin_eeur.link` | synteny blocks between *H. binoei* and *E. europaea* |
| `results/*.chr.len` | chromosome lengths and order in Figure 3 |
| `results/table2.tsv` | Table 2 |
| `results/rbh_per_chromosome.tsv` | reciprocal best hits for all the chromosomes |

In the link files, the start and end are swapped if the block is inverted.

### Software

minimap2 2.17, samtools 1.22, DIAMOND 2.0.5, [MCScanX](https://github.com/wyp1125/MCScanX) (default parameters), [NGenomeSyn](https://github.com/hewm2008/NGenomeSyn) 1.43, rsvg-convert, Python 3.9 (no extra packages needed).
