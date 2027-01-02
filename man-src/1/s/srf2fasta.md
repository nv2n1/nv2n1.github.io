---
title: "srf2fasta(1)"
name: "srf2fasta"
section: "1"
letter: "s"
url: "/docs/linux/man/1-srf2fasta/"
description: "srf2fasta – Converts SRF files to fasta format"
---

<p><b>srf2fasta</b> - Converts SRF files to fasta format</p>
 <h2>SYNOPSIS</h2>
<pre><code>srf2fasta [-C] srf_archive</code></pre><h2>DESCRIPTION</h2>
<p><b>srf2fasta</b> extracts sequences from an SRF archive and writes them in fasta format to stdout.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-C</b></dt> 
<dd>Masks out sequences tagged as bad quality.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>To extract only the good quality sequences from runX.srf into runX.fasta.</p>

<pre>    srf2fasta -C runX.srf &gt; runX.fasta</pre>
 <h2>AUTHOR</h2>
<p>James Bonfield, Wellcome Trust Sanger Institute</p>
