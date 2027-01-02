---
title: "mapMers(1)"
name: "mapmers"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mapmers/"
description: "mapMers – report statistics of mapping kmers to sequences"
---

<p>mapMers – report statistics of mapping kmers to sequences</p> <h2>SYNOPSIS</h2>
<pre><code>mapMers {-stats|-regions|-details} -m mersize -mers mers -seq fasta</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-stats</b></dt> 
<dd>reports the mean, minimum, and maximum for each sequence, along with a log2 histogram of the counts</dd> 
<dt><b>-regions</b></dt> 
<dd>reports regions with kmer coverage</dd> 
<dt><b>-details</b></dt> 
<dd>reports the forward and reverse count in the database for each kmer in the sequence</dd> 
<dt><b>-m</b><i> mersize</i></dt> 
 
<dt><b>-mers</b><i> mers</i></dt> 
<dd>the <b>meryl</b>(1) database</dd> 
<dt><b>-seq</b><i> fasta</i></dt> 
<dd>input sequence file</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>meryl</b>(1), <b>mapMers-depth</b>(1)</p>
