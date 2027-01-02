---
title: "fastaq-caf_to_fastq(1)"
name: "fastaq-caf_to_fastq"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fastaq-caf_to_fastq/"
description: "fastaq_caf_to_fastq – Converts a CAF file to FASTQ format"
---

<p>fastaq_caf_to_fastq – Converts a CAF file to FASTQ format</p> <h2>DESCRIPTION</h2>
<p>usage: fastaq_caf_to_fastq [options] &lt;infile&gt; &lt;outfile&gt;</p>
<p>Converts CAF file to FASTQ format</p> <h3>positional arguments:</h3>
<dl> 
<dt>infile</dt> 
<dd>Name of input CAF file.</dd> 
<dt>outfile</dt> 
<dd>Name of output FASTQ file</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-c</b>, <b>--clip</b></dt> 
<dd>Use clipping info to clip reads, if present in the input CAF file (as lines of the form &quot;Clipping QUAL start end&quot;). Default is to not clip</dd> 
<dt><b>-l</b>, <b>--min_length</b> INT</dt> 
<dd>Minimum length of sequence to output [1]</dd>
</dl>
