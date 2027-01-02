---
title: "gustaf(1)"
name: "gustaf"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gustaf/"
description: "gustaf – Gustaf - Generic mUlti-SpliT Alignment Finder: Tool for split-read mapping allowing multiple splits."
---

<p>gustaf – Gustaf - Generic mUlti-SpliT Alignment Finder: Tool for split-read mapping allowing multiple splits.</p> <h2>SYNOPSIS</h2>
<p>gustaf [OPTIONS] &lt;GENOME FASTA FILE&gt; &lt;READ FASTA FILE&gt;</p><p>gustaf [OPTIONS] &lt;GENOME FASTA FILE&gt; &lt;READ FASTA FILE&gt; &lt;READ FASTA FILE 2&gt;</p><h2>DESCRIPTION</h2>
<p>GUSTAF uses SeqAns STELLAR to find splits as local matches on different strands or chromosomes. Criteria and penalties to chain these matches can be specified. Output file contains the breakpoints along the best chain.</p>
<p>The genome file is used as database input, the read file as query input.</p>
<p>All STELLAR options are supported. See STELLAR documentation for STELLAR parameters and options.</p>
<p>(c) 2011-2026 by Kathrin Trappe</p> <h2>REQUIRED ARGUMENTS</h2>
<dl> 
<dt><b>FASTA_FILE_1</b> <i>INPUT_FILE</i></dt> 
<dd>Valid filetypes are: <i>.fq</i>, <i>.fastq</i>, <i>.fasta</i>, and <i>.fa</i>.</dd> 
<dt><b>FASTA_FILE_2</b> List of <i>INPUT_FILE</i>'s</dt> 
<dd>Either one (single-end) or two (paired-end) read files. Valid filetypes are: <i>.fq</i>, <i>.fastq</i>, <i>.fasta</i>, and <i>.fa</i>.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display the help message.</dd> 
<dt><b>--version</b></dt> 
<dd>Display version information.</dd>
</dl> <h3>Main Options:</h3>
<dl> 
<dt><b>-tp</b>, <b>--transPen</b> <i>INTEGER</i></dt> 
<dd>Interchromosomal translocation penalty Default: <i>5</i>.</dd> 
<dt><b>-ip</b>, <b>--invPen</b> <i>INTEGER</i></dt> 
<dd>Inversion penalty Default: <i>5</i>.</dd> 
<dt><b>-op</b>, <b>--orderPen</b> <i>INTEGER</i></dt> 
<dd>Intrachromosomal order change penalty Default: <i>0</i>.</dd> 
<dt><b>-oth</b>, <b>--overlapThresh</b> <i>DOUBLE</i></dt> 
<dd>Allowed overlap between matches Default: <i>0.5</i>.</dd> 
<dt><b>-gth</b>, <b>--gapThresh</b> <i>INTEGER</i></dt> 
<dd>Allowed gap length between matches, default value corresponse to expected size of microindels (5 bp) Default: <i>5</i>.</dd> 
<dt><b>-ith</b>, <b>--initGapThresh</b> <i>INTEGER</i></dt> 
<dd>Allowed initial or ending gap length at begin and end of read with no breakpoint (e.g. due to sequencing errors at the end) Default: <i>15</i>.</dd> 
<dt><b>-bth</b>, <b>--breakendThresh</b> <i>INTEGER</i></dt> 
<dd>Allowed initial or ending gap length at begin and end of read that creates a breakend/breakpoint (e.g. for reads extending into insertions) Default: <i>30</i>.</dd> 
<dt><b>-tth</b>, <b>--tandemThresh</b> <i>INTEGER</i></dt> 
<dd>Minimal length of (small) insertion/duplication with double overlap to be considered tandem repeat Default: <i>50</i>.</dd> 
<dt><b>-pth</b>, <b>--breakpoint-pos-range</b> <i>INTEGER</i></dt> 
<dd>Allowed difference in breakpoint position Default: <i>5</i>.</dd> 
<dt><b>-cbp</b>, <b>--complex-breakpoints</b></dt> 
<dd>Disable inferring complex SVs</dd> 
<dt><b>-st</b>, <b>--support</b> <i>INTEGER</i></dt> 
<dd>Number of supporting reads Default: <i>2</i>.</dd> 
<dt><b>-mst</b>, <b>--mate-support</b> <i>INTEGER</i></dt> 
<dd>Number of supporting concordant mates Default: <i>2</i>.</dd> 
<dt><b>-ll</b>, <b>--library-size</b> <i>INTEGER</i></dt> 
<dd>Library size of paired-end reads</dd> 
<dt><b>-le</b>, <b>--library-error</b> <i>INTEGER</i></dt> 
<dd>Library error (sd) of paired-end reads</dd> 
<dt><b>-rc</b>, <b>--revcompl</b></dt> 
<dd>Disable reverse complementing second mate pair input file.</dd>
</dl> <h3>Input Options:</h3>
<dl> 
<dt><b>-m</b>, <b>--matchfile</b> <i>INPUT_FILE</i></dt> 
<dd>File of (stellar) matches Valid filetypes are: <i>.gff</i> and <i>.GFF</i>.</dd>
</dl> <h3>Output Options:</h3>
<dl> 
<dt><b>-gff</b>, <b>--gffOut</b> <i>OUTPUT_FILE</i></dt> 
<dd>Name of gff breakpoint output file. Valid filetypes are: <i>.txt</i> and <i>.gff</i>. Default: <i>breakpoints.gff</i>.</dd> 
<dt><b>-vcf</b>, <b>--vcfOut</b> <i>OUTPUT_FILE</i></dt> 
<dd>Name of vcf breakpoint output file. Valid filetypes are: <i>.vcf</i> and <i>.txt</i>. Default: <i>breakpoints.vcf</i>.</dd> 
<dt><b>-j</b>, <b>--jobName</b> <i>STRING</i></dt> 
<dd>Job/Queue name Default: <i></i>.</dd> 
<dt><b>-do</b>, <b>--dots</b></dt> 
<dd>Enable graph output in dot format</dd>
</dl> <h3>Parallelization Options:</h3>
<dl> 
<dt><b>-nth</b>, <b>--numThreads</b> <i>INTEGER</i></dt> 
<dd>Number of threads for parallelization of I/O. Default: <i>1</i>.</dd>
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
</dl>
