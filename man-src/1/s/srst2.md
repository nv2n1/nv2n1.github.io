---
title: "srst2(1)"
name: "srst2"
section: "1"
letter: "s"
url: "/docs/linux/man/1-srst2/"
description: "srst2 – Short Read Sequence Typer"
---

<p>srst2 – Short Read Sequence Typer</p> <h2>SYNOPSIS</h2>
<pre><code>srst2 [-h] [--version] [--input_se INPUT_SE [INPUT_SE ...]] [--input_pe INPUT_PE [INPUT_PE ...]] [--merge_paired] [--forward FORWARD] [--reverse REVERSE] [--read_type {q,qseq,f}] [--mlst_db MLST_DB] [--mlst_delimiter MLST_DELIMITER] [--mlst_definitions MLST_DEFINITIONS] [--mlst_max_mismatch MLST_MAX_MISMATCH] [--gene_db GENE_DB [GENE_DB ...]] [--no_gene_details] [--gene_max_mismatch GENE_MAX_MISMATCH] [--min_coverage MIN_COVERAGE] [--max_divergence MAX_DIVERGENCE] [--min_depth MIN_DEPTH] [--min_edge_depth MIN_EDGE_DEPTH] [--prob_err PROB_ERR] [--stop_after STOP_AFTER] [--other OTHER] [--mapq MAPQ] [--baseq BASEQ] [--samtools_args SAMTOOLS_ARGS] --output OUTPUT [--log] [--save_scores] [--report_new_consensus] [--report_all_consensus] [--use_existing_pileup] [--use_existing_scores] [--keep_interim_alignment] [--prev_output PREV_OUTPUT [PREV_OUTPUT ...]]</code></pre><h2>DESCRIPTION</h2>
<p>SRST2 - Short Read Sequence Typer (v2)</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>--input_se</b> INPUT_SE [INPUT_SE ...]</dt> 
<dd>Single end read file(s) for analysing (may be gzipped)</dd> 
<dt><b>--input_pe</b> INPUT_PE [INPUT_PE ...]</dt> 
<dd>Paired end read files for analysing (may be gzipped)</dd> 
<dt><b>--merge_paired</b></dt> 
<dd>Switch on if all the input read sets belong to a single sample, and you want to merge their data to get a single result</dd> 
<dt><b>--forward</b> FORWARD</dt> 
<dd>Designator for forward reads (only used if NOT in MiSeq format sample_S1_L001_R1_001.fastq.gz; otherwise default is _1, i.e. expect forward reads as sample_1.fastq.gz)</dd> 
<dt><b>--reverse</b> REVERSE</dt> 
<dd>Designator for reverse reads (only used if NOT in MiSeq format sample_S1_L001_R2_001.fastq.gz; otherwise default is _2, i.e. expect forward reads as sample_2.fastq.gz</dd> 
<dt><b>--read_type</b> {q,qseq,f}</dt> 
<dd>Read file type (for bowtie2; default is q=fastq; other options: qseq=solexa, f=fasta).</dd> 
<dt><b>--mlst_db</b> MLST_DB</dt> 
<dd>Fasta file of MLST alleles (optional)</dd> 
<dt><b>--mlst_delimiter</b> MLST_DELIMITER</dt> 
<dd>Character(s) separating gene name from allele number in MLST database (default &quot;-&quot;, as in arcc-1)</dd> 
<dt><b>--mlst_definitions</b> MLST_DEFINITIONS</dt> 
<dd>ST definitions for MLST scheme (required if mlst_db supplied and you want to calculate STs)</dd> 
<dt><b>--mlst_max_mismatch</b> MLST_MAX_MISMATCH</dt> 
<dd>Maximum number of mismatches per read for MLST allele calling (default 10)</dd> 
<dt><b>--gene_db</b> GENE_DB [GENE_DB ...]</dt> 
<dd>Fasta file/s for gene databases (optional)</dd> 
<dt><b>--no_gene_details</b></dt> 
<dd>Switch OFF verbose reporting of gene typing</dd> 
<dt><b>--gene_max_mismatch</b> GENE_MAX_MISMATCH</dt> 
<dd>Maximum number of mismatches per read for gene detection and allele calling (default 10)</dd> 
<dt><b>--min_coverage</b> MIN_COVERAGE</dt> 
<dd>Minimum %coverage cutoff for gene reporting (default 90)</dd> 
<dt><b>--max_divergence</b> MAX_DIVERGENCE</dt> 
<dd>Maximum %divergence cutoff for gene reporting (default 10)</dd> 
<dt><b>--min_depth</b> MIN_DEPTH</dt> 
<dd>Minimum mean depth to flag as dubious allele call (default 5)</dd> 
<dt><b>--min_edge_depth</b> MIN_EDGE_DEPTH</dt> 
<dd>Minimum edge depth to flag as dubious allele call (default 2)</dd> 
<dt><b>--prob_err</b> PROB_ERR</dt> 
<dd>Probability of sequencing error (default 0.01)</dd> 
<dt><b>--stop_after</b> STOP_AFTER</dt> 
<dd>Stop mapping after this number of reads have been mapped (otherwise map all)</dd> 
<dt><b>--other</b> OTHER</dt> 
<dd>Other arguments to pass to bowtie2 (must be escaped, e.g. &quot;\--no-mixed&quot;.</dd> 
<dt><b>--mapq</b> MAPQ</dt> 
<dd>Samtools <b>-q</b> parameter (default 1)</dd> 
<dt><b>--baseq</b> BASEQ</dt> 
<dd>Samtools <b>-Q</b> parameter (default 20)</dd> 
<dt><b>--samtools_args</b> SAMTOOLS_ARGS</dt> 
<dd>Other arguments to pass to samtools mpileup (must be escaped, e.g. &quot;\-A&quot;).</dd> 
<dt><b>--output</b> OUTPUT</dt> 
<dd>Prefix for srst2 output files</dd> 
<dt><b>--log</b></dt> 
<dd>Switch ON logging to file (otherwise log to stdout)</dd> 
<dt><b>--save_scores</b></dt> 
<dd>Switch ON verbose reporting of all scores</dd> 
<dt><b>--report_new_consensus</b></dt> 
<dd>If a matching alleles is not found, report the consensus allele. Note, only SNP differences are considered, not indels.</dd> 
<dt><b>--report_all_consensus</b></dt> 
<dd>Report the consensus allele for the most likely allele. Note, only SNP differences are considered, not indels.</dd> 
<dt><b>--use_existing_pileup</b></dt> 
<dd>Use existing pileups if available, otherwise they will be generated</dd> 
<dt><b>--use_existing_scores</b></dt> 
<dd>Use existing scores files if available, otherwise they will be generated</dd> 
<dt><b>--keep_interim_alignment</b></dt> 
<dd>Keep interim files (sam &amp; unsorted bam), otherwise they will be deleted after sorted bam is created</dd> 
<dt><b>--prev_output</b> PREV_OUTPUT [PREV_OUTPUT ...]</dt> 
<dd>SRST2 results files to compile (any new results from this run will also be incorporated)</dd>
</dl> <h2>EXAMPLE</h2>
<p>Assume you have a database downloaded by getmlst(1) by using</p>
<dl> 
 
<dd>getmlst --species &quot;Escherichia coli#1&quot;</dd>
</dl>
<p>For SRST2, remember to check what separator is being used in this allele database</p>
<p>Looks like --mlst_delimiter '-'</p>
<dl> 
 
<dd>&gt;adk-1 --&gt; --&gt; ('adk', '-', '1')</dd>
</dl>
<p>Suggested srst2 command for use with this MLST database:</p>
<dl> 
 
<dd>srst2 --output test --input_pe *.fastq.gz --mlst_db Escherichia_coli#1.fasta --mlst_definitions ecoli.txt --mlst_delimiter '-'</dd>
</dl>
<p>Note, this is correctly guessing that we should use the default --mlst_delimiter '-' with this database. The log file will tell you exactly what files were downloaded.</p>
<p>More verbose example usage is described in /usr/share/doc/srst2/example.txt.gz</p> <h2>AUTHOR</h2>
<p>Michael Inouye (minouye@unimelb.edu.au), Harriet Dashnow (h.dashnow@gmail.com), Kathryn Holt (kholt@unimelb.edu.au), Bernie Pope (bjpope@unimelb.edu.au)</p>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
