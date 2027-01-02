---
title: "lastdb(1)"
name: "lastdb"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lastdb/"
description: "lastdb – genome-scale comparison of biological sequences"
---

<p>lastdb – genome-scale comparison of biological sequences</p> <h2>SYNOPSIS</h2>
<pre><code>lastdb [options] output-name fasta-sequence-file(s)</code></pre><h2>DESCRIPTION</h2>
<p>Prepare sequences for subsequent alignment with lastal.</p> <h2>OPTIONS</h2> <h3>Main Options</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show all options and their default settings, and exit</dd> 
<dt><b>-p</b></dt> 
<dd>interpret the sequences as proteins</dd> 
<dt><b>-R</b></dt> 
<dd>repeat-marking options (default=10)</dd> 
<dt><b>-c</b></dt> 
<dd>soft-mask lowercase letters</dd>
</dl> <h3>Advanced Options (default settings)</h3>
<dl> 
<dt><b>-Q</b></dt> 
<dd>input format: 0=fasta, 1=fastq-sanger, 2=fastq-solexa, 3=fastq-illumina (0)</dd> 
<dt><b>-s</b></dt> 
<dd>volume size (unlimited)</dd> 
<dt><b>-m</b></dt> 
<dd>seed pattern (non-DNA: 1)</dd> 
<dt><b>-u</b></dt> 
<dd>seeding scheme (DNA: YASS)</dd> 
<dt><b>-w</b></dt> 
<dd>index step (1)</dd> 
<dt><b>-a</b></dt> 
<dd>user-defined alphabet</dd> 
<dt><b>-i</b></dt> 
<dd>minimum limit on initial matches per query position (0)</dd> 
<dt><b>-b</b></dt> 
<dd>bucket depth</dd> 
<dt><b>-C</b></dt> 
<dd>child table type: 0=none, 1=byte-size, 2=short-size, 3=full (0)</dd> 
<dt><b>-x</b></dt> 
<dd>just count sequences and letters</dd> 
<dt><b>-v</b></dt> 
<dd>be verbose: write messages about what lastdb is doing</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>show version information, and exit</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to: last-align@googlegroups.com <br/> LAST home page: http://last.cbrc.jp/</p>
