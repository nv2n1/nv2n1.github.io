---
title: "simple(1)"
name: "simple"
section: "1"
letter: "s"
url: "/docs/linux/man/1-simple/"
description: "simple – the obvious array-based kmer counter"
---

<p>simple – the obvious array-based kmer counter</p> <h2>SYNOPSIS</h2>
<pre><code>simple [-f|-r|-C] [-c compression] [-m mersize] -i input -o output</code></pre><h2>DESCRIPTION</h2>
<p><b>simple</b> is a very simple mer counter. It allocates a gigantic 32-bit array, populates the array with mers, sorts, and writes the output. It will allocate 4 bytes per kmer. k=16 will require 16 GB to run.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b><i> input</i></dt> 
 
<dt><b>-o</b><i> output</i></dt> 
 
<dt><b>-m</b><i> mersize</i></dt> 
<dd>the mer size. Default is 22</dd> 
<dt><b>-f</b></dt> 
<dd>forward kmer (this is the default)</dd> 
<dt><b>-r</b></dt> 
<dd>reverse kmer</dd> 
<dt><b>-C</b></dt> 
<dd>canonical kmer (lexicographically smaller of the forward and reverse kmer at each location)</dd> 
<dt><b>-c</b><i> #</i></dt> 
<dd>mer compression</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>meryl</b>(1)</p>
