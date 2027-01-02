---
title: "gaeval(1)"
name: "gaeval"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gaeval/"
description: "gaeval – calculate coverage and intergrity scores for gene models based on transcript alignments"
---

<p>gaeval – calculate coverage and intergrity scores for gene models based on transcript alignments</p> <h2>SYNOPSIS</h2>
<pre><code>gaeval [options] alignments.gff3 genes.gff3 [moregenes.gff3 ...]</code></pre><h2>DESCRIPTION</h2>
<p>Basic options:</p>
<dl> 
<dt><b>-h</b>|--help</dt> 
<dd>print this help message and exit</dd> 
<dt><b>-v</b>|--version</dt> 
<dd>print version number and exit</dd>
<dd>Weights for calculating integrity score (must add up to 1.0):</dd></dl>
<dl> 
<dt><b>-a</b>|--alpha: DOUBLE</dt> 
<dd>introns confirmed, or % expected CDS length for single-exon genes; default is 0.6</dd> 
<dt><b>-b</b>|--beta: DOUBLE</dt> 
<dd>exon coverage; default is 0.3</dd> 
<dt><b>-g</b>|--gamma: DOUBLE</dt> 
<dd>% expected 5' UTR length; default is 0.05</dd> 
<dt><b>-e</b>|--epsilon: DOUBLE</dt> 
<dd>% expected 3' UTR length; default is 0.05</dd>
<dd>Expected feature lengths for calculating integrity score:</dd></dl>
<dl> 
<dt><b>-c</b>|--exp-cds: INT</dt> 
<dd>expected CDS length (in bp); default is 400</dd> 
<dt><b>-5</b>|--exp-5putr: INT</dt> 
<dd>expected 5' UTR length; default is 200</dd> 
<dt><b>-3</b>|--exp-3putr: INT</dt> 
<dd>expected 3' UTR length; default is 100</dd>
</dl>
