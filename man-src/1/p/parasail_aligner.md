---
title: "parasail_aligner(1)"
name: "parasail_aligner"
section: "1"
letter: "p"
url: "/docs/linux/man/1-parasail_aligner/"
description: "parasail_aligner – Development heaaders and static libraries for parasail"
---

<p>parasail_aligner – Development heaaders and static libraries for parasail</p> <h2>DESCRIPTION</h2>
<p>usage: parasail_aligner [-a funcname] [-c cutoff] [-x] [-e gap_extend] [-o gap_open] [-m matrix] [-t threads] [-d] [-M match] [-X mismatch] [-k band size (for nw_banded)] [-l AOL] [-s SIM] [-i OS] [-v] [-V] <b>-f</b> file [-q query_file] [-g output_file] [-O output_format {EMBOSS,SAM,SAMH,SSW}] [-b batch_size] [-r memory_budget] [-C] [-A alphabet_aliases]</p> <h3>Defaults:</h3>
<dl> 
 
<dd>funcname: sw_stats_striped_16</dd> 
 
<dd>cutoff: 7, must be &gt;= 1, exact match length cutoff</dd> 
 
<dd><b>-x</b>: if present, don't use suffix array filter</dd> 
 
<dd>gap_extend: 1, must be &gt;= 0</dd> 
 
<dd>gap_open: 10, must be &gt;= 0</dd> 
 
<dd>matrix: blosum62</dd> 
 
<dd><b>-d</b>: if present, assume DNA alphabet ACGT</dd> 
 
<dd>match: 1, must be &gt;= 0</dd> 
 
<dd>mismatch: 0, must be &gt;= 0</dd> 
 
<dd>threads: system-specific default, must be &gt;= 1</dd> 
 
<dd>AOL: 80, must be 0 &lt;= AOL &lt;= 100, percent alignment length SIM: 40, must be 0 &lt;= SIM &lt;= 100, percent exact matches</dd>
</dl>
<dl> 
<dt>OS: 30, must be 0 &lt;= OS &lt;= 100, percent optimal score</dt> 
<dd>over self score</dd>
<dd><b>-v</b>: verbose output, report input parameters and timing <b>-V</b>: verbose memory output, report memory use</dd> 
 
<dd>file: no default, must be in FASTA format</dd> 
 
<dd>query_file: no default, must be in FASTA format</dd> 
 
<dd>output_file: parasail.csv</dd> 
 
<dd>output_format: no default, must be one of {EMBOSS,SAM,SAMH,SSW}</dd> 
 
<dd>batch_size: 0 (calculate based on memory budget),</dd> 
 
<dd>how many alignments before writing output</dd> 
 
<dd>memory_budget: 2GB or half available from system query (4.046 GB)</dd> 
 
<dd><b>-C</b>: if present, use case sensitive alignments, matrices, etc.</dd></dl>
<p>alphabet_aliases: traceback will treat these pairs of characters as matches,</p>
<dl> 
 
<dd>for example, 'TU' for one pair, or multiple pairs as 'XYab'</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Nilesh Patra for the Debian distribution and <br/> can be used for any other usage of the program.</p>
