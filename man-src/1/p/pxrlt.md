---
title: "pxrlt(1)"
name: "pxrlt"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pxrlt/"
description: "pxrlt – taxon relabelling for trees"
---

<p>pxrlt – taxon relabelling for trees</p> <h2>SYNOPSIS</h2>
<pre><code>pxrlt [OPTIONS]...</code></pre><h2>DESCRIPTION</h2>
<p>Taxon relabelling for trees. Two ordered lists of taxa, <b>-c</b> (current) and <b>-n</b> (new) must be provided. Alternatively, a regex pattern (<b>-p</b>) and replacement (<b>-r</b>) text can be provided. This will take a newick- or nexus-formatted tree from a file or STDIN. Output is written in newick format.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b>, <b>--treef</b>=<i>FILE</i></dt> 
<dd>input tree file, STDIN otherwise</dd> 
<dt><b>-c</b>, <b>--cnames</b>=<i>FILE</i></dt> 
<dd>file containing current taxon labels (one per line)</dd> 
<dt><b>-n</b>, <b>--nnames</b>=<i>FILE</i></dt> 
<dd>file containing new taxon labels (one per line)</dd>
</dl>
<p><b>-p</b>, <b>--pattern</b>=<i>STRING</i> regex pattern to replace</p>
<p><b>-r</b>, <b>--replace</b>=<i>STRING</i> replacement pattern</p>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>make the output more verbose</dd> 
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
<p>Written by Joseph W. Brown, Stephen A. Smith (blackrim)</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: &lt;https://github.com/FePhyFoFum/phyx/issues&gt; phyx home page: &lt;https://github.com/FePhyFoFum/phyx&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2018-2024 FePhyFoFum License GPLv3</p>
