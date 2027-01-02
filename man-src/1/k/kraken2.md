---
title: "kraken2(1)"
name: "kraken2"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kraken2/"
description: "kraken2 – assigning taxonomic labels to short DNA sequences"
---

<p>kraken2 – assigning taxonomic labels to short DNA sequences</p> <h2>SYNOPSIS</h2>
<pre><code>kraken2 [options] &lt;filename(s)&gt;</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--db</b> NAME</dt> 
<dd>Name for Kraken 2 DB (default: none)</dd> 
<dt><b>--threads</b> NUM</dt> 
<dd>Number of threads (default: 1)</dd> 
<dt><b>--quick</b></dt> 
<dd>Quick operation (use first hit or hits)</dd> 
<dt><b>--unclassified-out</b> FILENAME</dt> 
<dd>Print unclassified sequences to filename</dd> 
<dt><b>--classified-out</b> FILENAME</dt> 
<dd>Print classified sequences to filename</dd> 
<dt><b>--output</b> FILENAME</dt> 
<dd>Print output to filename (default: stdout); &quot;-&quot; will suppress normal output</dd> 
<dt><b>--confidence</b> FLOAT</dt> 
<dd>Confidence score threshold (default: 0.0); must be in [0, 1].</dd> 
<dt><b>--minimum-base-quality</b> NUM</dt> 
<dd>Minimum base quality used in classification (def: 0, only effective with FASTQ input).</dd> 
<dt><b>--report</b> FILENAME</dt> 
<dd>Print a report with aggregrate counts/clade to file</dd> 
<dt><b>--use-mpa-style</b></dt> 
<dd>With <b>--report</b>, format report output like Kraken 1's kraken-mpa-report</dd> 
<dt><b>--report-zero-counts</b></dt> 
<dd>With <b>--report</b>, report counts for ALL taxa, even if counts are zero</dd> 
<dt><b>--memory-mapping</b></dt> 
<dd>Avoids loading database into RAM</dd> 
<dt><b>--paired</b></dt> 
<dd>The filenames provided have paired-end reads</dd> 
<dt><b>--use-names</b></dt> 
<dd>Print scientific names instead of just taxids</dd> 
<dt><b>--gzip-compressed</b></dt> 
<dd>Input files are compressed with gzip</dd> 
<dt><b>--bzip2-compressed</b></dt> 
<dd>Input files are compressed with bzip2</dd> 
<dt><b>--help</b></dt> 
<dd>Print this message</dd> 
<dt><b>--version</b></dt> 
<dd>Print version information</dd>
</dl>
<p>If none of the *-compressed flags are specified, and the filename provided is a regular file, automatic format detection is attempted.</p> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
