---
title: "wgsim(1)"
name: "wgsim"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wgsim/"
description: "wgsim – short read simulator"
---

<p>wgsim – short read simulator</p> <h2>SYNOPSIS</h2>
<pre><code>wgsim [options] &lt;in.ref.fa&gt; &lt;out.read1.fq&gt; &lt;out.read2.fq&gt;</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-e</b> FLOAT</dt> 
<dd>base error rate [0.020]</dd> 
<dt><b>-d</b> INT</dt> 
<dd>outer distance between the two ends [500]</dd> 
<dt><b>-s</b> INT</dt> 
<dd>standard deviation [50]</dd> 
<dt><b>-N</b> INT</dt> 
<dd>number of read pairs [1000000]</dd> 
<dt><b>-1</b> INT</dt> 
<dd>length of the first read [70]</dd> 
<dt><b>-2</b> INT</dt> 
<dd>length of the second read [70]</dd> 
<dt><b>-r</b> FLOAT</dt> 
<dd>rate of mutations [0.0010]</dd> 
<dt><b>-R</b> FLOAT</dt> 
<dd>fraction of indels [0.15]</dd> 
<dt><b>-X</b> FLOAT</dt> 
<dd>probability an indel is extended [0.30]</dd> 
<dt><b>-S</b> INT</dt> 
<dd>seed for random generator [-1]</dd> 
<dt><b>-h</b></dt> 
<dd>haplotype mode</dd>
</dl> <h2>AUTHOR</h2>
<p>The software was written by Heng Li &lt;lh3@sanger.ac.uk&gt;</p>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
