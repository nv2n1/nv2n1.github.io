---
title: "pmrna(1)"
name: "pmrna"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmrna/"
description: "pmrna – filter out all but the primary isoform from each gene of the input"
---

<p>pmrna – filter out all but the primary isoform from each gene of the input</p> <h2>SYNOPSIS</h2>
<pre><code>pmrna [options] &lt; annot.gff3 &gt; new.gff3</code></pre><h2>DESCRIPTION</h2>
<p>Options:</p>
<dl> 
<dt><b>-h</b>|--help</dt> 
<dd>print this help message and exit</dd> 
<dt><b>-i</b>|--introns</dt> 
<dd>flag indicating that introns are declared explicitly and do not need to be inferred from exon features; default is to infer introns</dd> 
<dt><b>-l</b>|--locus</dt> 
<dd>report a single representative mRNA for each locus instead of each gene</dd> 
<dt><b>-m</b>|--map: FILE</dt> 
<dd>write each gene/mRNA mapping to the specified file</dd> 
<dt><b>-p</b>|--pseudogenes</dt> 
<dd>disable pseudogene detection and correction</dd>
</dl>
