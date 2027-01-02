---
title: "fastq-mcf(1)"
name: "fastq-mcf"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fastq-mcf/"
description: "fastq-mcf – ea-utils: detect levels of adapter presence, compute likelihoods and locations of the adapters"
---

<p>fastq-mcf – ea-utils: detect levels of adapter presence, compute likelihoods and locations of the adapters</p> <h2>SYNOPSIS</h2>
<pre><code>fastq-mcf [options] &lt;adapters.fa&gt; &lt;reads.fq&gt; [mates1.fq ...]</code></pre><h2>DESCRIPTION</h2>
<p>Version: 1.04.676</p>
<p>Detects levels of adapter presence, computes likelihoods and locations (start, end) of the adapters. Removes the adapter sequences from the fastq file(s).</p>
<p>Stats go to stderr, unless <b>-o</b> is specified.</p>
<p>Specify <b>-0</b> to turn off all default settings</p>
<p>If you specify multiple 'paired-end' inputs, then a <b>-o</b> option is required for each. IE: <b>-o</b> read1.clip.q <b>-o</b> read2.clip.fq</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>This help</dd> 
<dt><b>-o</b> FIL</dt> 
<dd>Output file (stats to stdout)</dd> 
<dt><b>-s</b> N.N</dt> 
<dd>Log scale for adapter minimum-length-match (2.2)</dd> 
<dt><b>-t</b> N</dt> 
<dd>% occurance threshold before adapter clipping (0.25)</dd> 
<dt><b>-m</b> N</dt> 
<dd>Minimum clip length, overrides scaled auto (1)</dd> 
<dt><b>-p</b> N</dt> 
<dd>Maximum adapter difference percentage (10)</dd> 
<dt><b>-l</b> N</dt> 
<dd>Minimum remaining sequence length (19)</dd> 
<dt><b>-L</b> N</dt> 
<dd>Maximum remaining sequence length (none)</dd> 
<dt><b>-D</b> N</dt> 
<dd>Remove duplicate reads : Read_1 has an identical N bases (0)</dd> 
<dt><b>-k</b> N</dt> 
<dd>sKew percentage-less-than causing cycle removal (2)</dd> 
<dt><b>-x</b> N</dt> 
<dd>'N' (Bad read) percentage causing cycle removal (20)</dd> 
<dt><b>-q</b> N</dt> 
<dd>quality threshold causing base removal (10)</dd> 
<dt><b>-w</b> N</dt> 
<dd>window-size for quality trimming (1)</dd> 
<dt><b>-H</b></dt> 
<dd>remove &gt;95% homopolymer reads (no)</dd> 
<dt><b>-X</b></dt> 
<dd>remove low complexity reads (no)</dd> 
<dt><b>-0</b></dt> 
<dd>Set all default parameters to zero/do nothing</dd> 
<dt><b>-U</b>|u</dt> 
<dd>Force disable/enable Illumina PF filtering (auto)</dd> 
<dt><b>-P</b> N</dt> 
<dd>Phred-scale (auto)</dd> 
<dt><b>-R</b></dt> 
<dd>Don't remove N's from the fronts/ends of reads</dd> 
<dt><b>-n</b></dt> 
<dd>Don't clip, just output what would be done</dd> 
<dt><b>-C</b> N</dt> 
<dd>Number of reads to use for subsampling (300k)</dd> 
<dt><b>-S</b></dt> 
<dd>Save all discarded reads to '.skip' files</dd> 
<dt><b>-d</b></dt> 
<dd>Output lots of random debugging stuff</dd>
</dl> <h3>Quality adjustment options:</h3>
<dl> 
<dt><b>--cycle-adjust</b></dt> 
<dd>CYC,AMT Adjust cycle CYC (negative = offset from end) by amount AMT</dd> 
<dt><b>--phred-adjust</b></dt> 
<dd>SCORE,AMT Adjust score SCORE by amount AMT</dd> 
<dt><b>--phred-adjust-max</b></dt> 
<dd>SCORE Adjust scores &gt; SCORE to SCOTE</dd>
</dl> <h3>Filtering options*:</h3>
<dl> 
<dt><b>--[mate-]qual-mean</b></dt> 
<dd>NUM Minimum mean quality score</dd> 
<dt><b>--[mate-]qual-gt</b></dt> 
<dd>NUM,THR At least NUM quals &gt; THR</dd> 
<dt><b>--[mate-]max-ns</b></dt> 
<dd>NUM Maxmium N-calls in a read (can be a %)</dd> 
<dt><b>--[mate-]min-len</b></dt> 
<dd>NUM Minimum remaining length (same as <b>-l</b>)</dd> 
<dt><b>--homopolymer-pct</b></dt> 
<dd>PCT Homopolymer filter percent (95)</dd> 
<dt><b>--lowcomplex-pct</b></dt> 
<dd>PCT Complexity filter percent (95)</dd>
</dl>
<p>If mate- prefix is used, then applies to second non-barcode read only</p>
<p>Adapter files are 'fasta' formatted:</p>
<p>Specify n/a to turn off adapter clipping, and just use filters</p>
<p>Increasing the scale makes recognition-lengths longer, a scale of 100 will force full-length recognition of adapters.</p>
<p>Adapter sequences with _5p in their label will match 'end's, and sequences with _3p in their label will match 'start's, otherwise the 'end' is auto-determined.</p>
<p>Skew is when one cycle is poor, 'skewed' toward a particular base. If any nucleotide is less than the skew percentage, then the whole cycle is removed. Disable for methyl-seq, etc.</p>
<p>Set the skew (<b>-k</b>) or N-pct (<b>-x</b>) to 0 to turn it off (should be done for miRNA, amplicon and other low-complexity situations!)</p>
<p>Duplicate read filtering is appropriate for assembly tasks, and never when read length &lt; expected coverage. <b>-D</b> 50 will use 4.5GB RAM on 100m DNA reads - be careful. Great for RNA assembly.</p>
<p>*Quality filters are evaluated after clipping/trimming</p>
<p>Homopolymer filtering is a subset of low-complexity, but will not be separately tracked unless both are turned on.</p>
