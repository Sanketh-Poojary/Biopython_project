# FASTA Filter

A Python and Biopython script that filters FASTA sequences by length and removes sequences containing ambiguous `N` bases.

## What It Does
- Reads sequences from `sequence.fasta` using `Bio.SeqIO`.
- Keeps sequences with length `<= 300` bp.
- Removes any sequence containing `N`.
- Writes the passing sequences to `filtered.fasta` and prints the total counts.

## Requirements
- Python 3
- Biopython (`pip install biopython`)

## How to Run
```bash
python fasta_filter.py
