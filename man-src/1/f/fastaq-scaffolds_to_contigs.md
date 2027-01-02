---
title: "fastaq-scaffolds_to_contigs(1)"
name: "fastaq-scaffolds_to_contigs"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fastaq-scaffolds_to_contigs/"
description: "fastaq_scaffolds_to_contigs – Creates a file of contigs from a file of scaffolds"
---

<p>fastaq_scaffolds_to_contigs – Creates a file of contigs from a file of scaffolds</p> <h2>DESCRIPTION</h2>
<p>usage: fastaq_scaffolds_to_contigs [options] &lt;infile&gt; &lt;outfile&gt;</p>
<p>Creates a file of contigs from a file of scaffolds - i.e. breaks at every gap in the input</p> <h3>positional arguments:</h3>
<dl> 
<dt>infile</dt> 
<dd>Name of input file</dd> 
<dt>outfile</dt> 
<dd>Name of output contigs file</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--number_contigs</b></dt> 
<dd>Use this to enumerate contig names 1,2,3,... within each scaffold</dd>
</dl>
