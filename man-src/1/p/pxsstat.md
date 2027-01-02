---
title: "pxsstat(1)"
name: "pxsstat"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pxsstat/"
description: "pxsstat – calculate multinomial alignment test statistics"
---

<p>pxsstat – calculate multinomial alignment test statistics</p> <h2>SYNOPSIS</h2>
<pre><code>pxsstat [OPTIONS]...</code></pre><h2>DESCRIPTION</h2>
<p>Calculates multinomial alignment test statistics. Currently only calculates the test statistic from Bollback (2002) MBE. This will take fasta, fastq, phylip, and nexus formats from a file or STDIN.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b>, <b>--seqf</b>=<i>FILE</i></dt> 
<dd>input seq file, STDIN otherwise</dd> 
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
<p>Copyright © 2017-2024 FePhyFoFum License GPLv3</p>
