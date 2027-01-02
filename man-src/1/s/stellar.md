---
title: "stellar(1)"
name: "stellar"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stellar/"
description: "stellar – the SwifT Exact LocaL AligneR"
---

<p>stellar – the SwifT Exact LocaL AligneR</p> <h2>SYNOPSIS</h2>
<pre><code>stellar [OPTIONS] &lt;FASTA FILE 1&gt; &lt;FASTA FILE 2&gt;</code></pre><h2>DESCRIPTION</h2>
<p>STELLAR implements the SWIFT filter algorithm (Rasmussen et al., 2006) and a verification step for the SWIFT hits that applies local alignment, gapped X-drop extension, and extraction of the longest epsilon-match.</p>
<p>Input to STELLAR are two files, each containing one or more sequences in FASTA format. Each sequence from file 1 will be compared to each sequence in file 2. The sequences from file 1 are used as database, the sequences from file 2 as queries.</p>
<p>(c) 2010-2026 by Birte Kehr</p> <h2>REQUIRED ARGUMENTS</h2>
<dl> 
<dt><b>FASTA_FILE_1</b> <i>INPUT_FILE</i></dt> 
<dd>Valid filetypes are: <i>.fasta</i> and <i>.fa</i>.</dd> 
<dt><b>FASTA_FILE_2</b> <i>INPUT_FILE</i></dt> 
<dd>Valid filetypes are: <i>.fasta</i> and <i>.fa</i>.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display the help message.</dd> 
<dt><b>--version</b></dt> 
<dd>Display version information.</dd>
</dl> <h3>Main Options:</h3>
<dl> 
<dt><b>-e</b>, <b>--epsilon</b> <i>DOUBLE</i></dt> 
<dd>Maximal error rate (max 0.25). In range [0.0000001..0.25]. Default: <i>0.05</i>.</dd> 
<dt><b>-l</b>, <b>--minLength</b> <i>INTEGER</i></dt> 
<dd>Minimal length of epsilon-matches. In range [0..inf]. Default: <i>100</i>.</dd> 
<dt><b>-f</b>, <b>--forward</b></dt> 
<dd>Search only in forward strand of database.</dd> 
<dt><b>-r</b>, <b>--reverse</b></dt> 
<dd>Search only in reverse complement of database.</dd> 
<dt><b>-a</b>, <b>--alphabet</b> <i>STRING</i></dt> 
<dd>Alphabet type of input sequences (dna, rna, dna5, rna5, protein, char). One of <i>dna</i>, <i>dna5</i>, <i>rna</i>, <i>rna5</i>, <i>protein</i>, and <i>char</i>.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Set verbosity mode.</dd>
</dl> <h3>Filtering Options:</h3>
<dl> 
<dt><b>-k</b>, <b>--kmer</b> <i>INTEGER</i></dt> 
<dd>Length of the q-grams (max 32). In range [1..32].</dd> 
<dt><b>-rp</b>, <b>--repeatPeriod</b> <i>INTEGER</i></dt> 
<dd>Maximal period of low complexity repeats to be filtered. Default: <i>1</i>.</dd> 
<dt><b>-rl</b>, <b>--repeatLength</b> <i>INTEGER</i></dt> 
<dd>Minimal length of low complexity repeats to be filtered. Default: <i>1000</i>.</dd> 
<dt><b>-c</b>, <b>--abundanceCut</b> <i>DOUBLE</i></dt> 
<dd>k-mer overabundance cut ratio. In range [0..1]. Default: <i>1</i>.</dd>
</dl> <h3>Verification Options:</h3>
<dl> 
<dt><b>-x</b>, <b>--xDrop</b> <i>DOUBLE</i></dt> 
<dd>Maximal x-drop for extension. Default: <i>5</i>.</dd> 
<dt><b>-vs</b>, <b>--verification</b> <i>STRING</i></dt> 
<dd>Verification strategy: exact or bestLocal or bandedGlobal One of <i>exact</i>, <i>bestLocal</i>, and <i>bandedGlobal</i>. Default: <i>exact</i>.</dd> 
<dt><b>-dt</b>, <b>--disableThresh</b> <i>INTEGER</i></dt> 
<dd>Maximal number of verified matches before disabling verification for one query sequence (default infinity). In range [0..inf].</dd> 
<dt><b>-n</b>, <b>--numMatches</b> <i>INTEGER</i></dt> 
<dd>Maximal number of kept matches per query and database. If STELLAR finds more matches, only the longest ones are kept. Default: <i>50</i>.</dd> 
<dt><b>-s</b>, <b>--sortThresh</b> <i>INTEGER</i></dt> 
<dd>Number of matches triggering removal of duplicates. Choose a smaller value for saving space. Default: <i>500</i>.</dd>
</dl> <h3>Output Options:</h3>
<dl> 
<dt><b>-o</b>, <b>--out</b> <i>OUTPUT_FILE</i></dt> 
<dd>Name of output file. Valid filetypes are: <i>.txt</i> and <i>.gff</i>. Default: <i>stellar.gff</i>.</dd> 
<dt><b>-od</b>, <b>--outDisabled</b> <i>OUTPUT_FILE</i></dt> 
<dd>Name of output file for disabled query sequences. Valid filetypes are: <i>.sam[.*]</i>, <i>.raw[.*]</i>, <i>.frn[.*]</i>, <i>.fq[.*]</i>, <i>.fna[.*]</i>, <i>.ffn[.*]</i>, <i>.fastq[.*]</i>, <i>.fasta[.*]</i>, <i>.fas[.*]</i>, <i>.faa[.*]</i>, <i>.fa[.*]</i>, and <i>.bam</i>, where * is any of the following extensions: <i>gz</i>, <i>bz2</i>, and <i>bgzf</i> for transparent (de)compression. Default: <i>stellar.disabled.fasta</i>.</dd>
</dl> <h2>REFERENCES</h2>
<p>Kehr, B., Weese, D., Reinert, K.: STELLAR: fast and exact local alignments. BMC Bioinformatics, 12(Suppl 9):S15, 2011.</p>
