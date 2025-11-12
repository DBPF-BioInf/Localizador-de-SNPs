from Bio import Entrez
from Bio.Blast import NCBIWWW, NCBIXML
import requests
import re

Entrez.email = "email@teste.com"

# 1. Sequência de entrada
sequence = input ("Qual sequência gostaria que seja identificada?")

# 2. Rodar BLAST contra o banco nt
print(">> Rodando BLAST no NCBI...")
blast_result = NCBIWWW.qblast("blastn", "nt", sequence)

# Salvar resultado em XML
with open("blast_result.xml", "w") as f:
    f.write(blast_result.read())
blast_result.close()

# 3. Ler resultados BLAST
blast_record = NCBIXML.read(open("blast_result.xml"))

# Melhor alinhamento
hit = blast_record.alignments[0]
hsp = hit.hsps[0]

print("\n=== Resultado BLAST ===")
print("Descrição:", hit.title)
print("Accession:", hit.accession)
print(f"Sua sequência mapeia na posição: {hsp.sbjct_start} - {hsp.sbjct_end}")

# 4. Detectar cromossomo
chrom = None
match = re.search(r"from (\d+|X|Y|MT)", hit.title)
if not match:
    match = re.search(r"chromosome (\d+|X|Y|MT)", hit.title)
chrom = match.group(1) if match else "?"
print(f"Cromossomo detectado: chr{chrom}")
print(f"Coordenada estimada: chr{chrom}:{hsp.sbjct_start}-{hsp.sbjct_end}")

# 5. Consultar SNPs no Ensembl
snps_info = {}
if chrom != "?":
    server = "https://rest.ensembl.org"
    ext = f"/overlap/region/human/{chrom}:{hsp.sbjct_start}-{hsp.sbjct_end}?feature=variation"

    print("\n>> Consultando SNPs no Ensembl...")
    r = requests.get(server + ext, headers={"Content-Type": "application/json"})
    if not r.ok:
        print("Nenhum SNP encontrado ou erro na consulta.")
    else:
        snps = r.json()
        if not snps:
            print("Nenhum SNP conhecido nessa região.")
        else:
            print(f"\n=== SNPs encontrados em chr{chrom}:{hsp.sbjct_start}-{hsp.sbjct_end} ===")
            for snp in snps:
                snp_id = snp["id"]
                snp_pos = snp["start"]

                # Garante que sempre vira uma lista
                alleles = snp.get("alleles")
                if isinstance(alleles, list):
                    snp_bases = alleles
                elif isinstance(alleles, str):
                    snp_bases = alleles.split("/")
                else:
                    snp_bases = []

                # Armazena os dados num dicionário
                snps_info[snp_id] = {
                    "posicao": snp_pos,
                    "bases": snp_bases
                }

                print(f"ID: {snp_id} | Posição: {snp_pos} | Alelos: {snp_bases}")