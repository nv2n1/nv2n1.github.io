---
title: "pxpoly(1)"
name: "pxpoly"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pxpoly/"
description: "pxpoly – randomly sample polytomies to generate a binary tree"
---

<p>pxpoly – randomly sample polytomies to generate a binary tree</p> <h2>SYNOPSIS</h2>
<pre><code>pxpoly [OPTIONS]...</code></pre><h2>DESCRIPTION</h2>
<p>Randomly sample polytomies to generate a binary tree. Currently only works with rooted trees (checked) Output is written in newick format.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b>, <b>--treef</b>=<i>FILE</i></dt> 
<dd>input tree file, STDIN otherwise</dd> 
<dt><b>-x</b>, <b>--seed</b>=<i>INT</i></dt> 
<dd>random number seed, clock otherwise</dd> 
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
<p>Copyright © 2021-2024 FePhyFoFum License GPLv3</p>
