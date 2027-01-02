---
title: "fastaq-capillary_to_pairs(1)"
name: "fastaq-capillary_to_pairs"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fastaq-capillary_to_pairs/"
description: "fastaq_capillary_to_pairs – Converts file of capillary reads to paired and unpaired files"
---

<p>fastaq_capillary_to_pairs – Converts file of capillary reads to paired and unpaired files</p> <h2>DESCRIPTION</h2>
<p>usage: fastaq_capillary_to_pairs &lt;infile&gt; &lt;outfiles prefix&gt;</p>
<p>Given a file of capillary reads, makes an interleaved file of read pairs (where more than read from same ligation, takes the longest read) and a file of unpaired reads. Replaces the .p1k/.q1k part of read names to denote fwd/rev reads with <i>/1</i> and <i>/2</i></p> <h3>positional arguments:</h3>
<dl> 
<dt>infile</dt> 
<dd>Name of input fasta/q file</dd> 
<dt>outfiles prefix</dt> 
<dd>Prefix of output files</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd>
</dl>
