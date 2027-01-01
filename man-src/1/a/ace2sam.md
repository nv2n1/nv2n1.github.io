---
title: "ace2sam(1)"
name: "ace2sam"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ace2sam/"
description: "ace2sam – ace to sam converter"
---

<p>ace2sam – ace to sam converter</p> <h2>SYNOPSIS</h2>
<pre><code>ace2sam [-pc] &lt;in.ace&gt;</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-p</b></dt> 
<dd>output padded SAM</dd> 
<dt><b>-c</b></dt> 
<dd>write the contig sequence in SAM</dd> 
<dt>Notes:</dt> 
<dd>1. Fields must appear in the following order: (CO-&gt;[BQ]-&gt;(AF)-&gt;(RD-&gt;QA))</dd>
<dd>2. The order of reads in AF and in RD must be identical</dd> 
 
<dd>3. Except in BQ, words and numbers must be separated by a single SPACE or TAB</dd> 
 
<dd>4. This program writes the headerless SAM to stdout and header to stderr</dd></dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
