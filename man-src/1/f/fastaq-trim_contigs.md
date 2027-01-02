---
title: "fastaq-trim_contigs(1)"
name: "fastaq-trim_contigs"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fastaq-trim_contigs/"
description: "fastaq_trim_contigs – Trims a set number of bases off the end of every contig"
---

<p>fastaq_trim_contigs – Trims a set number of bases off the end of every contig</p> <h2>DESCRIPTION</h2>
<p>usage: fastaq_trim_contigs [options] &lt;infile&gt; &lt;outfile&gt;</p>
<p>Trims a set number of bases off the end of every contig, so gaps get bigger and contig ends are removed. Bases are replaced with Ns. Any sequence that ends up as all Ns is lost</p> <h3>positional arguments:</h3>
<dl> 
<dt>infile</dt> 
<dd>Name of input file</dd> 
<dt>outfile</dt> 
<dd>Name of output file</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--trim_number</b> TRIM_NUMBER</dt> 
<dd>Number of bases to trim around each gap, and off ends of each sequence [100]</dd>
</dl>
