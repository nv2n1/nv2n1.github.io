---
title: "cd-hit(1)"
name: "cd-hit"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cd-hit/"
description: "cd-hit – quickly group sequences"
---

<p>cd-hit – quickly group sequences</p> <h2>SYNOPSIS</h2>
<pre><code>cd-hit [Options]</code></pre><h2>DESCRIPTION</h2>
<dl> 
 
<dd>====== CD-HIT version 4.8.1 (built on Nov 25 2025) ======</dd>
</dl>
<p>Options</p>
<dl> 
<dt><b>-i</b></dt> 
<dd>input filename in fasta format, required, can be in .gz format</dd> 
<dt><b>-o</b></dt> 
<dd>output filename, required</dd> 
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
<dd>word_length, default 5, see user's guide for choosing it</dd> 
<dt><b>-l</b></dt> 
<dd>length of throw_away_sequences, default 10</dd> 
<dt><b>-t</b></dt> 
<dd>tolerance for redundance, default 2</dd> 
<dt><b>-d</b></dt> 
<dd>length of description in .clstr file, default 20 if set to 0, it takes the fasta defline and stops at first space</dd> 
<dt><b>-s</b></dt> 
<dd>length difference cutoff, default 0.0 if set to 0.9, the shorter sequences need to be at least 90% length of the representative of the cluster</dd> 
<dt><b>-S</b></dt> 
<dd>length difference cutoff in amino acid, default 999999 if set to 60, the length difference between the shorter sequences and the representative of the cluster can not be bigger than 60</dd> 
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
<dt><b>-p</b></dt> 
<dd>1 or 0, default 0 if set to 1, print alignment overlap in .clstr file</dd> 
<dt><b>-g</b></dt> 
<dd>1 or 0, default 0 by cd-hit's default algorithm, a sequence is clustered to the first cluster that meet the threshold (fast cluster). If set to 1, the program will cluster it into the most similar cluster that meet the threshold (accurate but slow mode) but either 1 or 0 won't change the representatives of final clusters</dd> 
<dt><b>-sc</b></dt> 
<dd>sort clusters by size (number of sequences), default 0, output clusters by decreasing length if set to 1, output clusters by decreasing size</dd> 
<dt><b>-sf</b></dt> 
<dd>sort fasta/fastq by cluster size (number of sequences), default 0, no sorting if set to 1, output sequences by decreasing cluster size this can be very slow if the input is in .gz format</dd>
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
