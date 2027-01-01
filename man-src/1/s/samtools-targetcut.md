---
title: "samtools-targetcut(1)"
name: "samtools-targetcut"
section: "1"
letter: "s"
url: "/docs/linux/man/1-samtools-targetcut/"
description: "samtools-targetcut – cut fosmid regions (for fosmid pool only)"
---

<p>samtools-targetcut – cut fosmid regions (for fosmid pool only)</p> <h2>SYNOPSIS</h2>
<pre><code>samtools targetcut [-Q minBaseQ] [-i inPenalty] [-0 em0] [-1 em1] [-2 em2] [-f ref] in.bam</code></pre><h2>DESCRIPTION</h2>
<p>This command identifies target regions by examining the continuity of read depth, computes haploid consensus sequences of targets and outputs a SAM with each sequence corresponding to a target. When option <b>-f</b> is in use, BAQ will be applied. This command is <b>only</b> designed for cutting fosmid clones from fosmid pool sequencing [Ref. Kitzman et al. (2010)].</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-Q</b><i> minBaseQ</i></dt> 
<dd>Ignore bases with quality less than <i>minBaseQ</i>.  </dd> 
<dt><b>-i</b><i> inPenalty</i></dt> 
<dd>Penalty for in state transition.</dd> 
<dt><b>-0</b><i> em0</i></dt> 
<dd>Emission score 0.</dd> 
<dt><b>-1</b><i> em1</i></dt> 
<dd>Emission score 1.</dd> 
<dt><b>-2</b><i> em2</i></dt> 
<dd>Emission score 2.</dd> 
<dt><b>-f </b><i>ref</i></dt> 
<dd>Reference FASTA file.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Heng Li from the Sanger Institute.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-samtools/">samtools</a></i>(1)</p>
<p>Samtools website: &lt;http://www.htslib.org/&gt;</p>
