---
title: "pxboot(1)"
name: "pxboot"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pxboot/"
description: "pxboot – sequence alignment bootstrap or jackknife resampling"
---

<p>pxboot – sequence alignment bootstrap or jackknife resampling</p> <h2>SYNOPSIS</h2>
<pre><code>pxboot [OPTIONS]...</code></pre><h2>DESCRIPTION</h2>
<p>Sequence alignment bootstrap or jackknife resampling. This will take fasta, fastq, phylip, and nexus formats from a file or STDIN. Results are written in fasta format.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b>, <b>--seqf</b>=<i>FILE</i></dt> 
<dd>input sequence file, STDIN otherwise</dd> 
<dt><b>-p</b>, <b>--partf</b>=<i>FILE</i></dt> 
<dd>file listing empirical partitions: NAME = START-STOP[\INTERVAL]</dd> 
<dt><b>-f</b>, <b>--frac</b>=<i>DOUBLE</i></dt> 
<dd>jackknife percentage, default bootstrap (i.e. <b>-f</b> 1.0)</dd> 
<dt><b>-x</b>, <b>--seed</b>=<i>INT</i></dt> 
<dd>random number seed, clock otherwise</dd> 
<dt><b>-o</b>, <b>--outf</b>=<i>FILE</i></dt> 
<dd>output sequence file, STOUT otherwise</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>display version and exit</dd> 
<dt><b>-C</b>, <b>--citation</b></dt> 
<dd>display phyx citation and exit</dd>
</dl> <h2>CITATION</h2>
<p>Brown, Joseph W., Joseph F. Walker, and Stephen A. Smith. 2017. Phyx: phylogenetic tools for unix. Bioinformatics 33(12): 1886-1888. https://doi.org/10.1093/bioinformatics/btx063.</p> <h2>AUTHOR</h2>
<p>Written by Joseph W. Brown</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: &lt;https://github.com/FePhyFoFum/phyx/issues&gt; phyx home page: &lt;https://github.com/FePhyFoFum/phyx&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2013-2024 FePhyFoFum License GPLv3</p>
