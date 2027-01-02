---
title: "sam-stats(1)"
name: "sam-stats"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sam-stats/"
description: "sam-stats – ea-utils: produce digested statistics"
---

<p>sam-stats – ea-utils: produce digested statistics</p> <h2>SYNOPSIS</h2>
<pre><code>sam-stats [options] [file1] [file2...filen]</code></pre><h2>DESCRIPTION</h2>
<p>Version: 1.38.681</p>
<p>Produces lots of easily digested statistics for the files listed</p>
<p>Options (default in parens):</p>
<p><b>-D</b> Keep track of multiple alignments <b>-O</b> PREFIX Output prefix enabling extended output (see below) <b>-R</b> FIL Coverage/RNA output (coverage, 3' bias, etc, implies <b>-A</b>) <b>-A</b> Report all chr sigs, even if there are more than 1000 <b>-b</b> INT Number of reads to sample for per-base stats (1M) <b>-S</b> INT Size of ascii-signature (30) <b>-x</b> FIL File extension for handling multiple files (stats) <b>-M</b> Only overwrite if newer (requires <b>-x</b>, or multiple files) <b>-B</b> Input is bam, don't bother looking at magic <b>-z</b> Don't fail when zero entries in sam</p>
<p>OUTPUT:</p>
<p>If one file is specified, then the output is to standard out. If multiple files are specified, or if the <b>-x</b> option is supplied, the output file is &lt;filename&gt;.&lt;ext&gt;. Default extension is 'stats'.</p>
<p>Complete Stats:</p>
<dl> 
<dt>&lt;STATS&gt;</dt> 
<dd>: mean, max, stdev, median, Q1 (25 percentile), Q3</dd> 
<dt>reads</dt> 
<dd>: # of entries in the sam file, might not be # reads</dd> 
<dt>phred</dt> 
<dd>: phred scale used</dd> 
<dt>bsize</dt> 
<dd>: # reads used for qual stats</dd> 
<dt>mapped reads</dt> 
<dd>: number of aligned reads (unique probe id sequences)</dd> 
<dt>mapped bases</dt> 
<dd>: total of the lengths of the aligned reads</dd> 
<dt>forward</dt> 
<dd>: number of forward-aligned reads</dd> 
<dt>reverse</dt> 
<dd>: number of reverse-aligned reads</dd> 
<dt>snp rate</dt> 
<dd>: mismatched bases / total bases (snv rate)</dd> 
<dt>ins rate</dt> 
<dd>: insert bases / total bases</dd> 
<dt>del rate</dt> 
<dd>: deleted bases / total bases</dd> 
<dt>pct mismatch</dt> 
<dd>: percent of reads that have mismatches</dd> 
<dt>pct align</dt> 
<dd>: percent of reads that aligned</dd> 
<dt>len &lt;STATS&gt;</dt> 
<dd>: read length stats, ignored if fixed-length</dd> 
<dt>mapq &lt;STATS&gt;</dt> 
<dd>: stats for mapping qualities</dd> 
<dt>insert &lt;STATS&gt;</dt> 
<dd>: stats for insert sizes</dd> 
<dt>%&lt;CHR&gt;</dt> 
<dd>: percentage of mapped bases per chr, followed by a signature</dd>
</dl> <h3>Subsampled stats (1M reads max):</h3>
<dl> 
 
<dd>base qual &lt;STATS&gt; : stats for base qualities %A,%T,%C,%G : base percentages</dd>
</dl> <h3>Meaning of the per-chromosome signature:</h3>
<dl> 
 
<dd>A ascii-histogram of mapped reads by chromosome position. It is only output if the original SAM/BAM has a header. The values are the log2 of the # of mapped reads at each position + ascii '0'.</dd>
</dl> <h3>Extended output mode produces a set of files:</h3>
<dl> 
<dt>.stats</dt> 
<dd>: primary output</dd> 
<dt>.fastx</dt> 
<dd>: fastx-toolkit compatible output</dd> 
<dt>.rcov</dt> 
<dd>: per-reference counts &amp; coverage</dd> 
<dt>.xdist</dt> 
<dd>: mismatch distribution</dd> 
<dt>.ldist</dt> 
<dd>: length distribution (if applicable)</dd> 
<dt>.mqdist</dt> 
<dd>: mapping quality distribution</dd>
</dl>
