---
title: "pxmrca(1)"
name: "pxmrca"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pxmrca/"
description: "pxmrca – get number of descendant tips of internal nodes by mrca statements"
---

<p>pxmrca – get number of descendant tips of internal nodes by mrca statements</p> <h2>SYNOPSIS</h2>
<pre><code>pxmrca [OPTIONS]...</code></pre><h2>DESCRIPTION</h2>
<p>Get the number of descendant tips of internal nodes specified by mrca statements. This will take a newick- or nexus-formatted tree from a file or STDIN, and an MRCA file with format: MRCANAME = tip1 tip2 ...</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b>, <b>--treef</b>=<i>FILE</i></dt> 
<dd>input newick tree file, STDIN otherwise</dd> 
<dt><b>-m</b>, <b>--mrca</b>=<i>FILE</i></dt> 
<dd>file containing MRCA declarations</dd> 
<dt><b>-o</b>, <b>--outf</b>=<i>FILE</i></dt> 
<dd>output newick file, STOUT otherwise</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>display version and exit</dd> 
<dt><b>-C</b>, <b>--citation</b></dt> 
<dd>display phyx citation and exit</dd>
</dl> <h2>CITATION</h2>
<p>Brown, Joseph W., Joseph F. Walker, and Stephen A. Smith. 2017. Phyx: phylogenetic tools for unix. Bioinformatics 33(12): 1886-1888. https://doi.org/10.1093/bioinformatics/btx063.</p> <h2>AUTHOR</h2>
<p>Written by Stephen A. Smith (blackrim)</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: &lt;https://github.com/FePhyFoFum/phyx/issues&gt; phyx home page: &lt;https://github.com/FePhyFoFum/phyx&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2013-2024 FePhyFoFum License GPLv3</p>
