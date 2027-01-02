---
title: "pxaa2cdn(1)"
name: "pxaa2cdn"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pxaa2cdn/"
description: "pxaa2cdn – generate codon alignment from aligned amino acids and unaligned nucleotides"
---

<p>pxaa2cdn – generate codon alignment from aligned amino acids and unaligned nucleotides</p> <h2>SYNOPSIS</h2>
<pre><code>pxaa2cdn [OPTIONS]...</code></pre><h2>DESCRIPTION</h2>
<p>Generate a codon alignment from aligned amino acids and unaligned nucleotides. Taxa found in only 1 input file will be removed. This will take fasta, fastq, phylip, and nexus inputs.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--aaseqf</b>=<i>FILE</i></dt> 
<dd>input sequence file, STDIN otherwise</dd> 
<dt><b>-n</b>, <b>--nucseqf</b>=<i>FILE</i></dt> 
<dd>input sequence file, STDIN otherwise</dd> 
<dt><b>-r</b>, <b>--rmlastcdn</b></dt> 
<dd>remove last codon from *all* nuc sequences (default: false)</dd> 
<dt><b>-s</b>, <b>--stopremove</b></dt> 
<dd>remove stop codon from nuc sequences if present (default: false)</dd> 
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
