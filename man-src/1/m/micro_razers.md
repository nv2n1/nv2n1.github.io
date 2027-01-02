---
title: "micro_razers(1)"
name: "micro_razers"
section: "1"
letter: "m"
url: "/docs/linux/man/1-micro_razers/"
description: "micro_razers – Map small RNA reads possibly containing 3' adapter sequence"
---

<p>micro_razers – Map small RNA reads possibly containing 3' adapter sequence</p> <h2>SYNOPSIS</h2>
<pre><code>micro_razers [OPTIONS] &lt;GENOME FILE&gt; &lt;READS FILE&gt;</code></pre><h2>DESCRIPTION</h2>
<p>MicroRazerS uses a prefix-based mapping strategy to map small RNA reads possibly containing 3' adapter sequence.</p>
<p>Input to MicroRazerS is a reference genome file and a file with single-end reads. Use - to read the reads from stdin.</p>
<p>(c) Copyright 2009 by Anne-Katrin Emde.</p> <h2>REQUIRED ARGUMENTS</h2>
<dl> 
<dt><b>ARGUMENT 0</b> <i>INPUT_FILE</i></dt> 
<dd>A reference genome file. Valid filetypes are: <i>.sam[.*]</i>, <i>.raw[.*]</i>, <i>.gbk[.*]</i>, <i>.frn[.*]</i>, <i>.fq[.*]</i>, <i>.fna[.*]</i>, <i>.ffn[.*]</i>, <i>.fastq[.*]</i>, <i>.fasta[.*]</i>, <i>.fas[.*]</i>, <i>.faa[.*]</i>, <i>.fa[.*]</i>, <i>.embl[.*]</i>, and <i>.bam</i>, where * is any of the following extensions: <i>gz</i>, <i>bz2</i>, and <i>bgzf</i> for transparent (de)compression.</dd> 
<dt><b>READS</b> List of <i>INPUT_FILE</i>'s</dt> 
<dd>Either one (single-end) or two (paired-end) read files. Valid filetypes are: <i>.sam[.*]</i>, <i>.raw[.*]</i>, <i>.gbk[.*]</i>, <i>.frn[.*]</i>, <i>.fq[.*]</i>, <i>.fna[.*]</i>, <i>.ffn[.*]</i>, <i>.fastq[.*]</i>, <i>.fasta[.*]</i>, <i>.fas[.*]</i>, <i>.faa[.*]</i>, <i>.fa[.*]</i>, <i>.embl[.*]</i>, and <i>.bam</i>, where * is any of the following extensions: <i>gz</i>, <i>bz2</i>, and <i>bgzf</i> for transparent (de)compression.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display the help message.</dd> 
<dt><b>--version</b></dt> 
<dd>Display version information.</dd>
</dl> <h3>Main Options::</h3>
<dl> 
<dt><b>-o</b>, <b>--output</b> <i>OUTPUT_FILE</i></dt> 
<dd>Change output filename. (use - to dump to stdout in razers format) Default: &lt;<i>READS FILE</i>&gt;.razers. Valid filetypes are: <i>.sam</i> and <i>.razers</i>.</dd> 
<dt><b>-rr</b>, <b>--recognition-rate</b> <i>DOUBLE</i></dt> 
<dd>set the percent recognition rate In range [80..100]. Default: <i>100</i>.</dd> 
<dt><b>-sL</b>, <b>--seed-length</b> <i>INTEGER</i></dt> 
<dd>seed length In range [10..inf]. Default: <i>16</i>.</dd> 
<dt><b>-sE</b>, <b>--seed-error</b></dt> 
<dd>allow for one error in the seed</dd> 
<dt><b>-f</b>, <b>--forward</b></dt> 
<dd>map reads only to forward strands.</dd> 
<dt><b>-r</b>, <b>--reverse</b></dt> 
<dd>map reads only to reverse strands.</dd> 
<dt><b>-mN</b>, <b>--match-N</b></dt> 
<dd>'N' matches with all other characters</dd> 
<dt><b>-m</b>, <b>--max-hits</b> <i>INTEGER</i></dt> 
<dd>output only NUM of the best hits In range [1..inf]. Default: <i>100</i>.</dd> 
<dt><b>-pa</b>, <b>--purge-ambiguous</b></dt> 
<dd>purge reads with more than max-hits best matches</dd> 
<dt><b>-lm</b>, <b>--low-memory</b></dt> 
<dd>decrease memory usage at the expense of runtime</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>verbose mode</dd> 
<dt><b>-vv</b>, <b>--vverbose</b></dt> 
<dd>very verbose mode</dd>
</dl> <h3>Output Options::</h3>
<dl> 
<dt><b>-a</b>, <b>--alignment</b></dt> 
<dd>dump the alignment for each match</dd> 
<dt><b>-gn</b>, <b>--genome-naming</b> <i>INTEGER</i></dt> 
<dd>Select how genomes are named. 0 = use Fasta id, 1 = enumerate beginning with 1. In range [0..1]. Default: <i>0</i>.</dd> 
<dt><b>-rn</b>, <b>--read-naming</b> <i>INTEGER</i></dt> 
<dd>Select how reads are named. 0 = use Fasta id, 1 = enumerate beginning with 1. In range [0..1]. Default: <i>0</i>.</dd> 
<dt><b>-so</b>, <b>--sort-order</b> <i>INTEGER</i></dt> 
<dd>Select how matches are sorted. 0 = read number, 1 = genome position. In range [0..1]. Default: <i>0</i>.</dd> 
<dt><b>-pf</b>, <b>--position-format</b> <i>INTEGER</i></dt> 
<dd>Select begin/end position numbering (see Coordinate section below). 0 = gap space, 1 = position space. In range [0..1]. Default: <i>0</i>.</dd>
</dl>
