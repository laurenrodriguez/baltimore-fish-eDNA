# Baltimore fish eDNA metabarcoding (12S and 16S)

Analysis code for:

> De Bonis, L.†, Rodriguez, L., et al. Fish communities around marine megafauna off Baltimore, southwest Ireland, from 12S and 16S eDNA metabarcoding. *bioRxiv* (preprint). † Deceased.

Surface seawater eDNA was collected at 103 marine megafauna encounters off Baltimore, County Cork, Ireland (April to November 2024) and sequenced with two mitochondrial markers: 12S rRNA (MiFish-U) and 16S rRNA (Fish16S) on an Illumina NovaSeq 6000 (2×250 bp; AllGenetics). The notebook reproduces all analyses, figures and supplementary tables.

## Repository layout

```
Baltimore_eDNA_analysis.Rmd   analysis notebook (run top to bottom)
input/                        provider tables, taxon maps, sample metadata, distance to shore, map layers
output/                       all results written by the notebook
  figures/final/              final figures (600 dpi, transparent PNG)
  combined/                   main analysis (combined model, n = 92)
  sensitivity/, checks/       robustness checks
  supplement/                 CSV tables behind the supplementary workbook
02_distance_to_shore.py       distance of each sample to the coastline (GSHHG full resolution)
02b_map_layers.py             land polygon and distance bands for Fig 1
```

## Inputs (`input/`)

| File | Content |
|---|---|
| `12S_table_before_filtering.csv`, `16S_table_before_filtering.csv` | ASV read tables from AllGenetics (this study's 103 samples and PCR negative controls) |
| `12S_table_blast_results.csv` | BLASTn assignments (12S) |
| `Table1_12S.xlsx`, `Table1_16S.xlsx` | per-sample read summaries from AllGenetics |
| `taxon_map_12S.csv`, `taxon_map_16S.csv` | manual taxonomic review: original assignment → accepted taxon |
| `mammal_map_12S.csv` | marine mammal ASV assignments (12S) |
| `sample_metadata_2024.xlsx` | field metadata for the 103 water samples: date, time, position, volume filtered, megafauna recorded, feeding |
| `distance_to_shore.csv`, `map_land.csv`, `map_dist_bands.csv`, `coastline_GSHHG_full_Baltimore.txt` | spatial inputs |

Raw reads are in the NCBI Sequence Read Archive under BioProject PRJNA[XXXXXX].

## Running

1. Open the folder as an RStudio project (or add an empty `.here` file in the root) so that `here::here()` finds the repository root.
2. Install the packages listed in the first chunk (R ≥ 4.3).
3. Knit `Baltimore_eDNA_analysis.Rmd`, or run the chunks in order. Each section runs in its own environment and reads the outputs of earlier sections from `output/`. The full run takes about 30-60 minutes, mostly in the permutation tests.

## Notebook sections

| Section | Content | Main outputs |
|---|---|---|
| 1 | Harmonize taxonomy, PCR-control subtraction, detection thresholds | `output/reads_*.csv`, `samples.csv` |
| 2 | Original all-sample analyses, marker comparison, mammal eDNA vs sightings | Fig 5, Fig 6, Supporting Figs 1 and 3 |
| 3 | Robustness checks (permutation schemes, subsets, depth matching) | `output/sensitivity/`, Supporting Figs 4 and 5 |
| 4-6 | Supplementary exports, GAM diagnostics, whole-day permutation of prey GAMs | `output/supplement/`, `output/checks/` |
| 7-9 | Supporting Figures 6, 2 and 7 | `output/figures/` |
| 10 | Whiting and *Trisopterus* added as prey groups (all samples) | `output/checks/C8_*` |
| 11-13 | **Main analysis**: combined model with day of year, day of year², distance to shore and encounter group (n = 92); prey GAMs and sprat eDNA index with encounter group; diagnostics | `output/combined/M1-M9` |
| 14 | Read-share correlation between markers | `output/checks/C7_*` |
| 15 | Marine mammal detections (≥10 reads and ≥0.1% of vertebrate reads) | `output/checks/C9_*` |
| 16 | Final main figures on the combined model | `output/figures/final/` |

Detection thresholds: a fish ASV was counted when it had ≥10 reads and ≥0.1% of the sample's fish reads, and a sample was retained for a marker with ≥500 fish reads. Random seeds are fixed, but permutation p-values can differ slightly between runs (e.g. in the third decimal place).

## Figures

| Manuscript | File (`output/figures/final/`) |
|---|---|
| Fig 1 | `Fig1_sampling_effort_map.png` |
| Fig 2 | `Fig2_prey_occurrence.png` |
| Fig 3 | `Fig3_sprat_eDNA_index.png` |
| Fig 4 | `Fig4_seasonal_indicators.png` |
| Fig 5 | `Fig5_marker_comparison.png` |
| Fig 6 | `Fig6_sightings_vs_eDNA.png` |
| Network, fish calendar | `Fig_encounter_fish_network.png`, `Fig_fish_calendar.png` |
| Supporting Figures 1-7 | `SupportingFig1_...` to `SupportingFig7_...` |

## Software

R (tidyverse, vegan, mgcv, patchwork, mapdata) and Python 3 (spatial pre-processing). Sequence processing (FastQC, MultiQC, Cutadapt, QIIME 2, DADA2, BLASTn, Mitohelper) is described in the manuscript and Supporting Information.

## AI assistance

Claude (Anthropic) assisted with writing and checking the R code. All analyses were reviewed and verified by the authors.

## Licence and citation

Code is released under the MIT License (see `LICENSE`). Data tables in `input/` and results in `output/` are released under CC BY 4.0. Please cite the preprint (DOI to be added) and the SRA BioProject when reusing the code or data; citation details are in `CITATION.cff`.
