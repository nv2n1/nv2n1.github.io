---
title: "bowtie2-inspect-l(1)"
name: "bowtie2-inspect-l"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bowtie2-inspect-l/"
description: "bowtie2-inspect-l – extracts information from a bowtie2 index"
---

<p>bowtie2-inspect-l – extracts information from a bowtie2 index</p> <h2>SYNOPSIS</h2>
<pre><code>bowtie2-inspect [options]* &lt;bt2_base&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Bowtie 2 version 2.5.5 by Ben Langmead (langmea@cs.jhu.edu, www.cs.jhu.edu/~langmea)</p>
<dl> 
<dt>&lt;bt2_base&gt;</dt> 
<dd>bt2 filename minus trailing .1.bt2l/.2.bt2l</dd>
<dd>By default, prints FASTA records of the indexed nucleotide sequences to standard out. With <b>-n</b>, just prints names. With <b>-s</b>, just prints a summary of the index parameters and sequences.</dd></dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>/--across &lt;int&gt;</dt> 
<dd>Number of characters across in FASTA output (default: 60)</dd> 
<dt><b>-n</b>/--names</dt> 
<dd>Print reference sequence names only</dd> 
<dt><b>-s</b>/--summary</dt> 
<dd>Print summary incl. ref names, lengths, index properties</dd> 
<dt><b>-o</b>/--output</dt> 
<dd>Save output to filename (default stdout)</dd> 
<dt><b>-v</b>/--verbose</dt> 
<dd>Verbose output (for debugging)</dd> 
<dt><b>-h</b>/--help</dt> 
<dd>print this and message quit</dd>
</dl>
