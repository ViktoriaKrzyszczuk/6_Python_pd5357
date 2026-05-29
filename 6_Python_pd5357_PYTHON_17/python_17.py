#17

# Import modułu Entrez do pobierania danych z NCBI
from Bio import Entrez

# Import modułu SeqIO do zapisu i odczytu plików FASTA
from Bio import SeqIO

# Import klasy PairwiseAligner do dopasowania sekwencji
from Bio.Align import PairwiseAligner

# Ustawienie adresu e-mail wymaganego przez NCBI
Entrez.email = "przyklad@example.com"

# Lista identyfikatorów sekwencji z GenBank
identyfikatory = ["JX669568", "JX669571"]

# Lista na pobrane rekordy
rekordy = []

# Pobranie sekwencji z GenBank
for identyfikator in identyfikatory:
    handle = Entrez.efetch(db="nucleotide", id=identyfikator, rettype="fasta", retmode="text")
    rekord = SeqIO.read(handle, "fasta")
    handle.close()
    rekordy.append(rekord)

# Zapis obu sekwencji do pliku FASTA
SeqIO.write(rekordy, "sekwencje.fasta", "fasta")

print("Sekwencje zapisano do pliku sekwencje.fasta.")

# Wczytanie zapisanego pliku FASTA
wczytane_rekordy = list(SeqIO.parse("sekwencje.fasta", "fasta"))

# Pobranie samych sekwencji do porównania
seq1 = wczytane_rekordy[0].seq
seq2 = wczytane_rekordy[1].seq

# Utworzenie alignera do dopasowania globalnego
aligner = PairwiseAligner()
aligner.mode = "global"

# Dopasowanie sekwencji
alignments = aligner.align(seq1, seq2)

# Pobranie najlepszego dopasowania
najlepsze_dopasowanie = alignments[0]

# Wyświetlenie punktacji
print("Punktacja najlepszego dopasowania:")
print(najlepsze_dopasowanie.score)

# Wyświetlenie najlepszego dopasowania
print("Najlepsze dopasowanie:")
print(najlepsze_dopasowanie)
