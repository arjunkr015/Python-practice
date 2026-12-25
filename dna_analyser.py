BASES = "TCAG"
AMINO_ACIDS = "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"
CODONS = [a + b + c for a in BASES for b in BASES for c in BASES]
CODON_TABLE = dict(zip(CODONS, AMINO_ACIDS))


def clean_sequence(text: str) -> str:
    return "".join(text.split()).upper()


def is_valid_dna(dna: str) -> bool:
    return bool(dna) and set(dna) <= set(BASES)


def gc_content(dna: str) -> float:
    return (dna.count("G") + dna.count("C")) / len(dna) * 100

def complement(dna: str) -> float:
    return dna.translate(str.maketrans("ATGC" , "TACG"))
            

def transcribe(dna: str) -> str:
    return dna.replace("T", "U")

def translate(dna: str) -> str:
    start = dna.find("ATG")
    if start == -1:
        return ""

    protein = ""
    for i in range(start, len(dna) -2 ,3):
        amino_acid = CODON_TABLE[dna[i:i + 3]]
        if amino_acid == "*":
            break
        protein += amino_acid
    return protein


def show_report(dna: str) -> None:
    print(f"\nlength     : {len(dna)} bases")
    for base in "ATGC":
        print(f"Count of {base} : {dna.count(base)}")
    print(f"GC content : {gc_content(dna):.1f}%")  
    print(f"Complement. : 3'-{complement(dna)}-5'")
    print(f"Reverse comp : 5'-{complement(dna)[::-1]}-3'")
    print(f"mRNA    : 5'-{transcribe(dna)}-3'")
    print(f"Protein   : {translate(dna or 'No start codon (ATG) found')}")


def main() -> None:
    print("=== DNA Sequence Analyser ===")
    while True:
        text = input("\nEnter the coding strand, 5' to 3' (or q to quit): ")
        dna = clean_sequence(text)
        if dna =="Q":
          break
        if is_valid_dna(dna):
            show_report(dna)
        else:
            print("Invalid sequence. Use only A, T, G, C.")
    print("Goodbye !!")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\ngGoodBye !!")
    


