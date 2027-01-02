---
title: "blast_top_hits(1)"
name: "blast_top_hits"
section: "1"
letter: "b"
url: "/docs/linux/man/1-blast_top_hits/"
description: "blast_top_hits – reduces a blast or blat output file to the top hit for each query sequence only"
---

<p>blast_top_hits – reduces a blast or blat output file to the top hit for each query sequence only</p> <h2>SYNOPSIS</h2>
<pre><code>blast_top_hits --input blast_out --mode blast &lt;options&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Reduces a blast or blat output file to the top hit for each query sequence only.</p>
<p>This program belongs to seer(1) (Sequence Element (kmer) Enrichment Analysis).</p> <h2>OPTIONS</h2> <h3>Required</h3>
<dl> 
<dt><b>--input</b></dt> 
<dd>BLAST output file in <b>-m</b> 6/-outfmt 6 or BLAT .psl file</dd> 
<dt><b>--mode</b></dt> 
<dd>Either blast or blat</dd>
</dl> <h3>Optional</h3>
<dl> 
<dt><b>--full_query</b></dt> 
<dd>The entire query must be reported as a match to appear in the output</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Shows this help.</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
