---
title: "TransDecoder.LongOrfs(1)"
name: "transdecoder-longorfs"
section: "1"
letter: "t"
url: "/docs/linux/man/1-transdecoder-longorfs/"
description: "TransDecoder.LongOrfs – extract long ORFs"
---

<p>TransDecoder.LongOrfs – extract long ORFs</p> <h2>DESCRIPTION</h2>
<p>######################################################################################## # ______ ___ __ # <i>/_</i> __/______ ____ ___ / _ \___ _______ ___/ <i>/__</i> ____ # / / / __/ _ `/ _\(_-&lt;/ // / <b>-_</b>) __/ _ \/ _ / <b>-_</b>) __/ # /_/ /_/ \_,_/_//_/___/____/\__/\__/\___/\_,_/\__/_/ .LongOrfs # ######################################################################################## # # Transdecoder.LongOrfs|http://transdecoder.github.io&gt; - Transcriptome Protein Prediction # # # Required: # # <b>-t</b> &lt;string&gt; transcripts.fasta # # Optional: # # <b>--gene_trans_map</b> &lt;string&gt; gene-to-transcript identifier mapping file (tab-delimited, gene_id&lt;tab&gt;trans_id&lt;return&gt; ) # # <b>-m</b> &lt;int&gt; minimum protein length (default: 100) # # <b>-S</b> strand-specific (only analyzes top strand) # # <b>--output_dir</b> | <b>-O</b> &lt;string&gt; path to intended output directory # # <b>--genetic_code</b> | <b>-G</b> &lt;string&gt; genetic code (default: universal; see PerlDoc; options: Euplotes, Tetrahymena, Candida, Acetabularia) # Genetic Codes (derived from: https://www.ncbi.nlm.nih.gov/Taxonomy/Utils/wprintgc.cgi)# Acetabularia Candida Ciliate Dasycladacean Euplotid Hexamita Mesodinium Mitochondrial-Ascidian Mitochondrial-Chlorophycean Mitochondrial-Echinoderm Mitochondrial-Flatworm Mitochondrial-Invertebrates Mitochondrial-Protozoan Mitochondrial-Pterobranchia Mitochondrial-Scenedesmus_obliquus Mitochondrial-Thraustochytrium Mitochondrial-Trematode Mitochondrial-Vertebrates Mitochondrial-Yeast Pachysolen_tannophilus Peritrich SR1_Gracilibacteria Tetrahymena Universal # # <b>--complete_orfs_only</b> yields only complete ORFs (peps start with Met (M), end with stop (*)) # #########################################################################################</p>
