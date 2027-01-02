---
title: "sga-astat(1)"
name: "sga-astat"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sga-astat/"
description: "sga-astat – Compute Myers' a-statistic for a set of contigs using the read alignments in in.bam"
---

<p>sga-astat – Compute Myers' a-statistic for a set of contigs using the read alignments in in.bam</p> <h2>SYNOPSIS</h2>
<pre><code>sga-astat [options] &lt;in.bam&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The major goal of SGA is to be very memory efficient, which is achieved by using a compressed representation of DNA sequence reads.</p>
<p>SGA is a de novo assembler for DNA sequence reads. It is based on Gene Myers' string graph formulation of assembly and uses the FM-index/Burrows-Wheeler transform to efficiently find overlaps between sequence reads.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-m=INT</dt> 
<dd>only compute a-stat for contigs at least INT bases in length</dd> 
<dt>-b=INT</dt> 
<dd>use the longest INT contigs to perform the initial estimate of the arrival rate (default: 20)</dd> 
<dt>-n=INT</dt> 
<dd>perform INT bootstrap iterations of the estimate</dd> 
<dt>-g=INT</dt> 
<dd>use INT as the genome size instead of estimating it</dd> 
<dt>--no-duplicates</dt> 
<dd>do not use duplicate reads to calculate statistics</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
