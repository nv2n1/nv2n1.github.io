---
title: "pxtlate(1)"
name: "pxtlate"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pxtlate/"
description: "pxtlate – translate DNA alignment to amino acids"
---

<p>pxtlate – translate DNA alignment to amino acids</p> <h2>SYNOPSIS</h2>
<pre><code>pxtlate [OPTIONS]...</code></pre><h2>DESCRIPTION</h2>
<p>Translate DNA alignment to amino acids. This will take fasta, fastq, phylip, and nexus formats from a file or STDIN. NOTE: assumes sequences are in frame.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b>, <b>--seqf</b>=<i>FILE</i></dt> 
<dd>input nucleotide sequence file, STDIN otherwise</dd> 
<dt><b>-t</b>, <b>--table</b>=<i>STRING</i></dt> 
<dd>which translation table to use. currently available: 'std' (standard, default) 'vmt' (vertebrate mtDNA) 'ivmt' (invertebrate mtDNA) 'ymt' (yeast mtDNA)</dd> 
<dt><b>-o</b>, <b>--outf</b>=<i>FILE</i></dt> 
<dd>output aa sequence file, STOUT otherwise</dd> 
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
