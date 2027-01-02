---
title: "fastaq-to_tiling_bam(1)"
name: "fastaq-to_tiling_bam"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fastaq-to_tiling_bam/"
description: "fastaq_to_tiling_bam – Make a BAM file of reads uniformly spread across the input reference"
---

<p>fastaq_to_tiling_bam – Make a BAM file of reads uniformly spread across the input reference</p> <h2>DESCRIPTION</h2>
<p>usage: fastaq_to_tiling_bam [options] &lt;infile&gt; &lt;read_length&gt; &lt;read_step&gt; &lt;read_prefix&gt; &lt;outfile&gt;</p>
<p>Takes a sequence file. Makes a BAM file containing perfect (unpaired) reads tiling the whole genome</p> <h3>positional arguments:</h3>
<dl> 
<dt>infile</dt> 
<dd>Name of input fasta/q file</dd> 
<dt>read_length</dt> 
<dd>Length of reads</dd> 
<dt>read_step</dt> 
<dd>Distance between start of each read</dd> 
<dt>read_prefix</dt> 
<dd>Prefix of read names</dd> 
<dt>outfile</dt> 
<dd>Name of output BAM file</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--qual_char</b> QUAL_CHAR</dt> 
<dd>Character to use for quality score [I]</dd> 
<dt><b>--read_group</b> READ_GROUP</dt> 
<dd>Add the given read group ID to all reads [42]</dd>
</dl>
<p>Important: assumes that samtools is in your path</p>
