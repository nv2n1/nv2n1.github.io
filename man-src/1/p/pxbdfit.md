---
title: "pxbdfit(1)"
name: "pxbdfit"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pxbdfit/"
description: "pxbdfit – fit lineage diversification model to a tree"
---

<p>pxbdfit – fit lineage diversification model to a tree</p> <h2>SYNOPSIS</h2>
<pre><code>pxbdfit [OPTIONS]...</code></pre><h2>DESCRIPTION</h2>
<p>Fit a lineage diversification model to a tree. This will take a newick- or nexus-formatted tree from a file or STDIN.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b>, <b>--treef</b>=<i>FILE</i></dt> 
<dd>input treefile, STDIN otherwise</dd> 
<dt><b>-m</b>, <b>--model</b>=<i>STRING</i></dt> 
<dd>diversification model. either 'yule', 'bd' (default), or 'best'</dd> 
<dt><b>-o</b>, <b>--outf</b>=<i>FILE</i></dt> 
<dd>output file, STOUT otherwise</dd> 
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
<p>Copyright © 2016-2024 FePhyFoFum License GPLv3</p>
