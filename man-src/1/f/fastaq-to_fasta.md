---
title: "fastaq-to_fasta(1)"
name: "fastaq-to_fasta"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fastaq-to_fasta/"
description: "fastaq_to_fasta – Converts a variety of input formats to nicely formatted FASTA format"
---

<p>fastaq_to_fasta – Converts a variety of input formats to nicely formatted FASTA format</p> <h2>DESCRIPTION</h2>
<p>usage: fastaq_to_fasta [options] &lt;infile&gt; &lt;outfile&gt;</p>
<p>Converts a variety of input formats to nicely formatted FASTA format</p> <h3>positional arguments:</h3>
<dl> 
<dt>infile</dt> 
<dd>Name of input file. Can be any of FASTA, FASTQ, GFF3, EMBL, GBK, Phylip</dd> 
<dt>outfile</dt> 
<dd>Name of output file</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-l</b>, <b>--line_length</b> LINE_LENGTH</dt> 
<dd>Number of bases on each sequence line of output file. Set to zero for no linebreaks in sequences [60]</dd> 
<dt><b>-s</b>, <b>--strip_after_whitespace</b></dt> 
<dd>Remove everything after first whitespace in every sequence name</dd> 
<dt><b>-u</b>, <b>--check_unique</b></dt> 
<dd>Die if any of the output sequence names are not unique</dd>
</dl>
