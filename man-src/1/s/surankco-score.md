---
title: "surankco-score(1)"
name: "surankco-score"
section: "1"
letter: "s"
url: "/docs/linux/man/1-surankco-score/"
description: "surankco-score – alignment of contigs and reference genomes and score calculation"
---

<p>surankco-score – alignment of contigs and reference genomes and score calculation</p> <h2>SYNOPSIS</h2>
<pre><code>surankco-score [options]</code></pre><h2>DESCRIPTION</h2>
<p>Alignment of contigs (FASTA format) and reference genomes (FASTA format) and score calculation</p> <h2>OPTIONS</h2>
<p><b>-a</b> ASSEMBLIES, <b>--assemblies</b>=<i>ASSEMBLIES</i></p>
<dl> 
 
<dd>Indicate a list of assembly files (comma separated), correct suffixes are mandatory (default &quot;*.contigs.fasta&quot;)</dd>
</dl>
<p><b>-d</b> DIRECTORY, <b>--directory</b>=<i>DIRECTORY</i></p>
<dl> 
 
<dd>Indicate a directory containing assembly files with indicated format (e.g. &quot;*.contigs.fasta&quot;)</dd>
</dl>
<p><b>-f</b> ASSEMBLY.SUFFIX, <b>--assembly</b>.suffix=ASSEMBLY.SUFFIX</p>
<dl> 
 
<dd>Indicate assembly format/suffix, default=&quot;contigs.fasta&quot;</dd>
</dl>
<p><b>-r</b> REFERENCE.SUFFIX, <b>--reference</b>.suffix=REFERENCE.SUFFIX</p>
<dl> 
 
<dd>Indicate the reference format/suffix, default=&quot;ref.fasta&quot;</dd>
</dl>
<p><b>-p</b> PDF.HISTOGRAMS, <b>--pdf</b>.histograms=PDF.HISTOGRAMS</p>
<dl> 
 
<dd>Indicate a name for the score histogram pdf (default = &quot;surankco_score_histograms.pdf&quot;)</dd>
</dl>
<p><b>-m</b> MEMORY, <b>--memory</b>=<i>MEMORY</i></p>
<dl> 
 
<dd>Indicate the maximum memory usage (in Gb) of Javas virtual machine (default: 32). Try to increase if big data sets report heap space problems.</dd>
</dl>
<p><b>-h</b>, <b>--help</b></p>
<dl> 
 
<dd>Show this help message and exit</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
