---
title: "pxclsq(1)"
name: "pxclsq"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pxclsq/"
description: "pxclsq – clean positions or taxa with too much ambiguous data"
---

<p>pxclsq – clean positions or taxa with too much ambiguous data</p> <h2>SYNOPSIS</h2>
<pre><code>pxclsq [OPTIONS]...</code></pre><h2>DESCRIPTION</h2>
<p>Clean alignments by removing positions/taxa with too much ambiguous data. This will take fasta, fastq, phylip, and nexus formats from a file or STDIN. Results are written in fasta format.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b>, <b>--seqf</b>=<i>FILE</i></dt> 
<dd>input sequence file, STDIN otherwise</dd> 
<dt><b>-p</b>, <b>--prop</b>=<i>DOUBLE</i></dt> 
<dd>proportion required to be present, default=0.5</dd> 
<dt><b>-e</b>, <b>--empty</b></dt> 
<dd>remove columns that are completely empty (- or ?)</dd> 
<dt><b>-m</b>, <b>--min</b>=<i>INT</i></dt> 
<dd>the minimum number of good characters required per site - a min of 1 is equivalent to <b>-e</b> above</dd> 
<dt><b>-t</b>, <b>--taxa</b></dt> 
<dd>consider missing data per taxon (default: per site)</dd> 
<dt><b>-c</b>, <b>--codon</b></dt> 
<dd>examine sequences by codon rather than site - requires all sequences be in frame and of correct length</dd> 
<dt><b>-i</b>, <b>--info</b></dt> 
<dd>report counts of missing data and exit - combine with <b>-t</b> to get report by taxon (rather than site) - combine with <b>-c</b> to use codons as units</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>more verbose output (i.e. if entire seqs are removed)</dd> 
<dt><b>-o</b>, <b>--outf</b>=<i>FILE</i></dt> 
<dd>output fasta file, STOUT otherwise</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>display version and exit</dd> 
<dt><b>-C</b>, <b>--citation</b></dt> 
<dd>display phyx citation and exit</dd>
</dl> <h2>CITATION</h2>
<p>Brown, Joseph W., Joseph F. Walker, and Stephen A. Smith. 2017. Phyx: phylogenetic tools for unix. Bioinformatics 33(12): 1886-1888. https://doi.org/10.1093/bioinformatics/btx063.</p> <h2>AUTHOR</h2>
<p>Written by Joseph F. Walker, Joseph W. Brown, Stephen A. Smith (blackrim)</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: &lt;https://github.com/FePhyFoFum/phyx/issues&gt; phyx home page: &lt;https://github.com/FePhyFoFum/phyx&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2015-2024 FePhyFoFum License GPLv3</p>
