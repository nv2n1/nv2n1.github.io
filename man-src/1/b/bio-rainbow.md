---
title: "bio-rainbow(1)"
name: "bio-rainbow"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bio-rainbow/"
description: "bio-rainbow – clustering and assembling short reads for bioinformatics"
---

<p>bio-rainbow – clustering and assembling short reads for bioinformatics</p> <h2>SYNOPSIS</h2>
<pre><code>rainbow &lt;cmd&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p>rainbow 2.0.4 <b>--</b> &lt;ruanjue@gmail.com, chongzechen@gmail.com&gt;</p>
<dl> 
 
<dd>cluster</dd>
</dl>
<p>Input File Format: paired fasta/fastq file(s) Output File Format: &lt;seqid:int&gt;\t&lt;cluster_id:int&gt;\t&lt;read1:string&gt;\t&lt;read2:string&gt;</p>
<p><b>-1</b> &lt;string&gt; Input fasta/fastq file, supports multiple '-1'</p>
<p><b>-2</b> &lt;string&gt; Input fasta/fastq file, supports multiple '-2' [null]</p>
<dl> 
<dt><b>-l</b> &lt;int&gt;</dt> 
<dd>Read length, default: 0 variable</dd> 
<dt><b>-m</b> &lt;int&gt;</dt> 
<dd>Maximum mismatches [4]</dd> 
<dt><b>-e</b> &lt;int&gt;</dt> 
<dd>Exactly matching threshold [2000]</dd> 
<dt><b>-L</b></dt> 
<dd>Low level of polymorphism</dd>
<dd>div</dd></dl>
<p>Input File Format: &lt;seqid:int&gt;\t&lt;cluster_id:int&gt;\t&lt;read1:string&gt;\t&lt;read2:string&gt; Output File Format: &lt;seqid:int&gt;\t&lt;cluster_id:int&gt;\t&lt;read1:string&gt;\t&lt;read2:string&gt;[\t&lt;pre_cluster_id:int&gt;]</p>
<p><b>-i</b> &lt;string&gt; Input file [stdin]</p>
<p><b>-o</b> &lt;string&gt; Output file [stdout]</p>
<dl> 
<dt><b>-k</b> &lt;int&gt;</dt> 
<dd>K_allele, min variants to create a new group [2]</dd> 
<dt><b>-K</b> &lt;int&gt;</dt> 
<dd>K_allele, divide regardless of frequency when num of variants exceed this value [50]</dd> 
<dt><b>-f</b> &lt;float&gt;</dt> 
<dd>Frequency, min variant frequency to create a new group [0.2]</dd>
<dd>merge</dd></dl>
<p>Input File Format: &lt;seqid:int&gt;\t&lt;cluster_id:int&gt;\t&lt;read1:string&gt;\t&lt;read2:string&gt;[\t&lt;pre_cluster_id:int&gt;]</p>
<p><b>-i</b> &lt;string&gt; Input rbasm output file [stdin]</p>
<dl> 
<dt><b>-a</b></dt> 
<dd>output assembly</dd>
</dl>
<p><b>-o</b> &lt;string&gt; Output file for merged contigs, one line per cluster [stdout]</p>
<dl> 
<dt><b>-N</b> &lt;int&gt;</dt> 
<dd>Maximum number of divided clusters to merge [300]</dd> 
<dt><b>-l</b> &lt;int&gt;</dt> 
<dd>Minimum overlap when assemble two reads (valid only when '-a' is opened) [5]</dd> 
<dt><b>-f</b> &lt;float&gt;</dt> 
<dd>Minimum fraction of similarity when assembly (valid only when '-a' is opened) [0.90]</dd> 
<dt><b>-r</b> &lt;int&gt;</dt> 
<dd>Minimum number of reads to assemble (valid only when '-a' is opened) [5]</dd> 
<dt><b>-R</b> &lt;int&gt;</dt> 
<dd>Maximum number of reads to assemble (valid only when '-a' is opened) [300]</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
