---
title: "mapMers-depth(1)"
name: "mapmers-depth"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mapmers-depth/"
description: "mapMers-depth – report information about mapping kmers to sequences"
---

<p>mapMers-depth – report information about mapping kmers to sequences</p> <h2>SYNOPSIS</h2>
<pre><code>mapMers-depth {-count|-depth|-stats} -mers MERYL -m MERSIZE -seq IN.FASTA</code></pre><h2>OPTIONS</h2> <h3>Modes of operation</h3>
<p>For sequence ordinal 's' and position in that sequence 'p':</p>
<dl> 
<dt><b>-count</b></dt> 
<dd>reports the count (c) of the single kmer that starts at position (p).</dd>
<dd>Format: 's p c'</dd></dl>
<dl> 
<dt><b>-depth</b></dt> 
<dd>reports the number (n) of kmers that span position (p).</dd>
<dd>Format: 's p n'</dd></dl>
<dl> 
<dt><b>-stats</b></dt> 
<dd>reports the minimum (m), maximum (M), and average (a) count of all mers that span position (p). also reports total count (t) and number of kmers (n)</dd>
<dd>Format: 's p m M a t n'</dd></dl> <h3>General</h3>
<dl> 
<dt><b>-m</b><i> MERSIZE</i></dt> 
 
<dt><b>-mers</b><i> MERYL</i></dt> 
<dd><b>meryl</b>(1) database</dd> 
<dt><b>-seq</b><i> IN.FASTA</i></dt> 
<dd>fasta input sequence</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>meryl</b>(1), <b>mapMers</b>(1)</p>
