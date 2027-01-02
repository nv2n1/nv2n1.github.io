---
title: "cd-hit-est-2d(1)"
name: "cd-hit-est-2d"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cd-hit-est-2d/"
description: "cd-hit-est-2d – run CD-HIT algorithm on RNA/DNA sequences in db1 or db2 format"
---

<p>cd-hit-est-2d – run CD-HIT algorithm on RNA/DNA sequences in db1 or db2 format</p> <h2>SYNOPSIS</h2>
<pre><code>cd-hit-est-2d [Options]</code></pre><h2>DESCRIPTION</h2>
<dl> 
 
<dd>====== CD-HIT version 4.8.1 (built on Nov 25 2025) ======</dd>
</dl>
<p>Options</p>
<dl> 
<dt><b>-i</b></dt> 
<dd>input filename for db1 in fasta format, required, can be in .gz format</dd> 
<dt><b>-i2</b></dt> 
<dd>input filename for db2 in fasta format, required, can be in .gz format</dd> 
<dt><b>-j</b>, <b>-j2</b></dt> 
<dd>input filename in fasta/fastq format for R2 reads if input are paired end (PE) files</dd>
</dl>
<p><b>-i</b> db1-R1.fq <b>-j</b> db1-R2.fq <b>-i2</b> db2-R1.fq <b>-j2</b> db2-R2.fq <b>-o</b> output_R1 <b>-op</b> output_R2 or</p>
<p><b>-i</b> db1-R1.fa <b>-j</b> db1-R2.fa <b>-i2</b> db2-R1.fq <b>-j2</b> db2-R2.fq <b>-o</b> output_R1 <b>-op</b> output_R2</p>
<dl> 
<dt><b>-o</b></dt> 
<dd>output filename, required</dd> 
<dt><b>-op</b></dt> 
<dd>output filename for R2 reads if input are paired end (PE) files</dd> 
<dt><b>-c</b></dt> 
<dd>sequence identity threshold, default 0.9 this is the default cd-hit's &quot;global sequence identity&quot; calculated as: number of identical amino acids or bases in alignment divided by the full length of the shorter sequence</dd> 
<dt><b>-G</b></dt> 
<dd>use global sequence identity, default 1 if set to 0, then use local sequence identity, calculated as : number of identical amino acids or bases in alignment divided by the length of the alignment NOTE!!! don't use <b>-G</b> 0 unless you use alignment coverage controls see options <b>-aL</b>, <b>-AL</b>, <b>-aS</b>, <b>-AS</b></dd> 
<dt><b>-b</b></dt> 
<dd>band_width of alignment, default 20</dd> 
<dt><b>-M</b></dt> 
<dd>memory limit (in MB) for the program, default 800; 0 for unlimitted;</dd> 
<dt><b>-T</b></dt> 
<dd>number of threads, default 1; with 0, all CPUs will be used</dd> 
<dt><b>-n</b></dt> 
<dd>word_length, default 10, see user's guide for choosing it</dd> 
<dt><b>-l</b></dt> 
<dd>length of throw_away_sequences, default 10</dd> 
<dt><b>-d</b></dt> 
<dd>length of description in .clstr file, default 20 if set to 0, it takes the fasta defline and stops at first space</dd> 
<dt><b>-s</b></dt> 
<dd>length difference cutoff, default 0.0 if set to 0.9, the shorter sequences need to be at least 90% length of the representative of the cluster</dd> 
<dt><b>-S</b></dt> 
<dd>length difference cutoff in amino acid, default 999999 if set to 60, the length difference between the shorter sequences and the representative of the cluster can not be bigger than 60</dd> 
<dt><b>-s2</b></dt> 
<dd>length difference cutoff for db1, default 1.0 by default, seqs in db1 &gt;= seqs in db2 in a same cluster if set to 0.9, seqs in db1 may just &gt;= 90% seqs in db2</dd> 
<dt><b>-S2</b></dt> 
<dd>length difference cutoff, default 0 by default, seqs in db1 &gt;= seqs in db2 in a same cluster if set to 60, seqs in db2 may 60aa longer than seqs in db1</dd> 
<dt><b>-aL</b></dt> 
<dd>alignment coverage for the longer sequence, default 0.0 if set to 0.9, the alignment must covers 90% of the sequence</dd> 
<dt><b>-AL</b></dt> 
<dd>alignment coverage control for the longer sequence, default 99999999 if set to 60, and the length of the sequence is 400, then the alignment must be &gt;= 340 (400-60) residues</dd> 
<dt><b>-aS</b></dt> 
<dd>alignment coverage for the shorter sequence, default 0.0 if set to 0.9, the alignment must covers 90% of the sequence</dd> 
<dt><b>-AS</b></dt> 
<dd>alignment coverage control for the shorter sequence, default 99999999 if set to 60, and the length of the sequence is 400, then the alignment must be &gt;= 340 (400-60) residues</dd> 
<dt><b>-A</b></dt> 
<dd>minimal alignment coverage control for the both sequences, default 0 alignment must cover &gt;= this value for both sequences</dd> 
<dt><b>-uL</b></dt> 
<dd>maximum unmatched percentage for the longer sequence, default 1.0 if set to 0.1, the unmatched region (excluding leading and tailing gaps) must not be more than 10% of the sequence</dd> 
<dt><b>-uS</b></dt> 
<dd>maximum unmatched percentage for the shorter sequence, default 1.0 if set to 0.1, the unmatched region (excluding leading and tailing gaps) must not be more than 10% of the sequence</dd> 
<dt><b>-U</b></dt> 
<dd>maximum unmatched length, default 99999999 if set to 10, the unmatched region (excluding leading and tailing gaps) must not be more than 10 bases</dd> 
<dt><b>-B</b></dt> 
<dd>1 or 0, default 0, by default, sequences are stored in RAM if set to 1, sequence are stored on hard drive !! No longer supported !!</dd> 
<dt><b>-P</b></dt> 
<dd>input paired end (PE) reads, default 0, single file if set to 1, please use <b>-i</b> R1 <b>-j</b> R2 to input both PE files</dd> 
<dt><b>-cx</b></dt> 
<dd>length to keep after trimming the tail of sequence, default 0, not trimming if set to 50, the program only uses the first 50 letters of input sequence</dd> 
<dt><b>-cy</b></dt> 
<dd>length to keep after trimming the tail of R2 sequence, default 0, not trimming if set to 50, the program only uses the first 50 letters of input R2 sequence e.g. <b>-cx</b> 100 <b>-cy</b> 80 for paired end reads</dd> 
<dt><b>-p</b></dt> 
<dd>1 or 0, default 0 if set to 1, print alignment overlap in .clstr file</dd> 
<dt><b>-g</b></dt> 
<dd>1 or 0, default 0 by cd-hit's default algorithm, a sequence is clustered to the first cluster that meet the threshold (fast cluster). If set to 1, the program will cluster it into the most similar cluster that meet the threshold (accurate but slow mode) but either 1 or 0 won't change the representatives of final clusters</dd> 
<dt><b>-r</b></dt> 
<dd>1 or 0, default 1, by default do both +/+ &amp; +/- alignments if set to 0, only +/+ strand alignment</dd> 
<dt><b>-mask</b></dt> 
<dd>masking letters (e.g. <b>-mask</b> NX, to mask out both 'N' and 'X')</dd> 
<dt><b>-match</b></dt> 
<dd>matching score, default 2 (1 for T-U and N-N)</dd> 
<dt><b>-mismatch</b></dt> 
<dd>mismatching score, default <b>-2</b></dd>
</dl>
<p><b>-gap</b> gap opening score, default <b>-6</b></p>
<dl> 
<dt><b>-gap-ext</b></dt> 
<dd>gap extension score, default <b>-1</b></dd>
</dl>
<p><b>-bak</b> write backup cluster file (1 or 0, default 0)</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>print this help</dd>
<dd>Questions, bugs, contact Weizhong Li at liwz@sdsc.edu For updated versions and information, please visit: http://cd-hit.org</dd> 
 
<dd>or https://github.com/weizhongli/cdhit</dd> 
 
<dd>cd-hit web server is also available from http://cd-hit.org</dd> 
 
<dd>If you find cd-hit useful, please kindly cite:</dd> 
 
<dd>&quot;CD-HIT: a fast program for clustering and comparing large sets of protein or nucleotide sequences&quot;, Weizhong Li &amp; Adam Godzik. Bioinformatics, (2006) 22:1658-1659 &quot;CD-HIT: accelerated for clustering the next generation sequencing data&quot;, Limin Fu, Beifang Niu, Zhengwei Zhu, Sitao Wu &amp; Weizhong Li. Bioinformatics, (2012) 28:3150-3152</dd></dl>
