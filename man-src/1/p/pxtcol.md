---
title: "pxtcol(1)"
name: "pxtcol"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pxtcol/"
description: "pxtcol – add information to color edges of a tree"
---

<p>pxtcol – add information to color edges of a tree</p> <h2>SYNOPSIS</h2>
<pre><code>pxtcol [OPTIONS]...</code></pre><h2>DESCRIPTION</h2>
<p>Add information to a tree so that you can color the edges. This will take nexus and newick inputs from a file or STDIN. Results are written in nexus format so that it can be read by figtree.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b>, <b>--treef</b>=<i>FILE</i></dt> 
<dd>input tree file, STDIN otherwise</dd> 
<dt><b>-m</b>, <b>--mrcaf</b>=<i>FILE</i></dt> 
<dd>file with mrcas and annotations, tab separated</dd> 
<dt><b>-d</b>, <b>--nodeidf</b>=<i>FILE</i></dt> 
<dd>file with nodeids (labels) and annotations, tab separated</dd> 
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
<p>Written by Stephen A. Smith (blackrim)</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: &lt;https://github.com/FePhyFoFum/phyx/issues&gt; phyx home page: &lt;https://github.com/FePhyFoFum/phyx&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016-2024 FePhyFoFum License GPLv3</p>
