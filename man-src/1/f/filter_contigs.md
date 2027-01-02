---
title: "filter_contigs(1)"
name: "filter_contigs"
section: "1"
letter: "f"
url: "/docs/linux/man/1-filter_contigs/"
description: "filter_contigs – Simulate sequencing reads from references."
---

<p>filter_contigs – Simulate sequencing reads from references.</p> <h2>SYNOPSIS</h2>
<pre><code>fq2fa tmp.fq tmp.fa [...]</code></pre><h2>DESCRIPTION</h2>
<p>filter_contigs - Convert Fastq sequences to Fasta sequences.</p>
<dl> 
 
<dd>fq2fa <b>--paired</b> tmp.fq tmp.fa fq2fa <b>--merge</b> tmp_1.fq tmp_2.fq tmp.fa</dd>
</dl> <h3>Allowed Options:</h3>
<dl> 
<dt><b>--min_contig</b> arg (=100)</dt> 
<dd>filter out reads containing 'N'</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Andreas Tille for the Debian distribution and <br/> can be used for any other usage of the program.</p>
