🧬 Identificador Genômico — BLAST + SNP Finder

Este projeto é um software de identificação genômica interativa, desenvolvido em Python com auxílio do BioPython e das APIs do NCBI e Ensembl.
A ferramenta realiza o mapeamento de uma sequência nucleotídica, identifica sua localização genômica e lista SNPs conhecidos na região correspondente.

🔍 Uma ponte entre o NCBI e o Ensembl, unindo análise BLAST e variação genética em um só script.

🚀 Funcionalidades Principais

Busca automática no NCBI BLAST

Compara sua sequência com o banco nt (nucleotide).

Identifica o melhor alinhamento e extrai as coordenadas genômicas.

Detecção inteligente do cromossomo

Usa expressões regulares para localizar o número do cromossomo diretamente da descrição BLAST.

Consulta de SNPs via API do Ensembl

Busca todas as variações genéticas conhecidas dentro da faixa identificada.

Retorna ID dos SNPs, posição exata e alelos observados.

Saída limpa e detalhada

Resultados organizados no terminal.
