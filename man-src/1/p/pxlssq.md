---
title: "pxlssq(1)"
name: "pxlssq"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pxlssq/"
description: "pxlssq – print sequence file summary"
---

<p>pxlssq – print sequence file summary</p> <h2>SYNOPSIS</h2>
<pre><code>pxlssq [OPTIONS]...</code></pre><h2>DESCRIPTION</h2>
<p>Print sequence file summary. By default returns all properties. Alternatively choose 1 property. This will take fasta, phylip, and nexus formats from a file or STDIN.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b>, <b>--seqf</b>=<i>FILE</i></dt> 
<dd>input seq file, STDIN otherwise</dd> 
<dt><b>-i</b>, <b>--indiv</b></dt> 
<dd>output stats for individual sequences</dd> 
<dt><b>-n</b>, <b>--nseq</b></dt> 
<dd>return the number of sequences</dd> 
<dt><b>-c</b>, <b>--nchar</b></dt> 
<dd>return the number of characters (only if aligned) - for unaligned seqs, use with <b>-i</b> flag</dd> 
<dt><b>-l</b>, <b>--labels</b></dt> 
<dd>return all taxon labels (one per line)</dd> 
<dt><b>-p</b>, <b>--prot</b></dt> 
<dd>force interpret as protein (if inference fails)</dd> 
<dt><b>-a</b>, <b>--aligned</b></dt> 
<dd>return whether sequences are aligned (same length)</dd> 
<dt><b>-f</b>, <b>--freqs</b></dt> 
<dd>return character state frequencies</dd> 
<dt><b>-m</b>, <b>--missing</b></dt> 
<dd>return the proportion of missing (-,?) characters</dd> 
<dt><b>-o</b>, <b>--outf</b>=<i>FILE</i></dt> 
<dd>output stats file, STOUT otherwise</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>display version and exit</dd> 
<dt><b>-C</b>, <b>--citation</b></dt> 
<dd>display phyx citation and exit</dd>
</dl> <h2>CITATION</h2>
<p>Brown, Joseph W., Joseph F. Walker, and Stephen A. Smith. 2017. Phyx: phylogenetic tools for unix. Bioinformatics 33(12): 1886-1888. https://doi.org/10.1093/bioinformatics/btx063.</p> <h2>AUTHOR</h2>
<p>Written by Joseph F. Walker, Joseph W. Brown</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: &lt;https://github.com/FePhyFoFum/phyx/issues&gt; phyx home page: &lt;https://github.com/FePhyFoFum/phyx&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016-2024 FePhyFoFum License GPLv3</p>
