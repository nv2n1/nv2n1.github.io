---
title: "kraken(1)"
name: "kraken"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kraken/"
description: "kraken – assigning taxonomic labels to short DNA sequences"
---

<p>kraken – assigning taxonomic labels to short DNA sequences</p> <h2>SYNOPSIS</h2>
<pre><code>kraken [options] &lt;filename(s)&gt;</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--db</b> NAME</dt> 
<dd>Name for Kraken DB (default: none)</dd> 
<dt><b>--threads</b> NUM</dt> 
<dd>Number of threads (default: 1)</dd> 
<dt><b>--fasta-input</b></dt> 
<dd>Input is FASTA format</dd> 
<dt><b>--fastq-input</b></dt> 
<dd>Input is FASTQ format</dd> 
<dt><b>--gzip-compressed</b></dt> 
<dd>Input is gzip compressed</dd> 
<dt><b>--bzip2-compressed</b></dt> 
<dd>Input is bzip2 compressed</dd> 
<dt><b>--quick</b></dt> 
<dd>Quick operation (use first hit or hits)</dd> 
<dt><b>--min-hits</b> NUM</dt> 
<dd>In quick op., number of hits req'd for classification NOTE: this is ignored if <b>--quick</b> is not specified</dd> 
<dt><b>--unclassified-out</b> FILENAME</dt> 
<dd>Print unclassified sequences to filename</dd> 
<dt><b>--classified-out</b> FILENAME</dt> 
<dd>Print classified sequences to filename</dd> 
<dt><b>--output</b> FILENAME</dt> 
<dd>Print output to filename (default: stdout); &quot;-&quot; will suppress normal output</dd> 
<dt><b>--only-classified-output</b></dt> 
<dd>Print no Kraken output for unclassified sequences</dd> 
<dt><b>--preload</b></dt> 
<dd>Loads DB into memory before classification</dd> 
<dt><b>--paired</b></dt> 
<dd>The two filenames provided are paired-end reads</dd> 
<dt><b>--check-names</b></dt> 
<dd>Ensure each pair of reads have names that agree with each other; ignored if <b>--paired</b> is not specified</dd> 
<dt><b>--help</b></dt> 
<dd>Print this message</dd> 
<dt><b>--version</b></dt> 
<dd>Print version information</dd>
</dl>
<p>If none of the *-input or *-compressed flags are specified, and the file is a regular file, automatic format detection is attempted.</p>
