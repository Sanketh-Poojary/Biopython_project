from Bio import SeqIO


kept=[]


for record in SeqIO.parse("sequence.fasta","fasta"):
    seq_text=str(record.seq).upper()
    is_long_enough=len(seq_text)<=300
    has_no_n="N" not in seq_text

    if is_long_enough and has_no_n:
        kept.append(record)

SeqIO.write(kept,"filtered.fasta","fasta")
print(len(kept))



