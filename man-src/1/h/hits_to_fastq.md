---
title: "hits_to_fastq(1)"
name: "hits_to_fastq"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hits_to_fastq/"
description: "hits_to_fastq – create a fastq for mapping from significant kmers"
---

<p>hits_to_fastq – create a fastq for mapping from significant kmers</p> <h2>SYNOPSIS</h2>
<pre><code>hits_to_fastq -k &lt;significant_kmers.txt&gt; -b &lt;bonferroni_correction&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Creates a fastq for mapping from significant kmers</p> <h2>OPTIONS</h2> <h3>Required</h3>
<dl> 
<dt><b>-k</b>, <b>--kmers</b></dt> 
<dd>Significant kmers, as output by seer</dd> 
<dt><b>-b</b>, <b>--bonf</b></dt> 
<dd>Bonferroni correction to use (try 10e-8)</dd>
</dl> <h3>Optional</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Displays this message</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
