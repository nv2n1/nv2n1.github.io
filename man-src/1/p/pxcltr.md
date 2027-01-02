---
title: "pxcltr(1)"
name: "pxcltr"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pxcltr/"
description: "pxcltr – general tree cleaner"
---

<p>pxcltr – general tree cleaner</p> <h2>SYNOPSIS</h2>
<pre><code>pxcltr [OPTIONS]...</code></pre><h2>DESCRIPTION</h2>
<p>General tree cleaner. Removes annotations (node labels), 'knuckles' (2-degree nodes), and root edges to generate a 'vanilla' newick representation. By default removes all properties. Alternatively choose 1 property. This will take a newick- or nexus-formatted tree from a file or STDIN. Output is written in newick format.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b>, <b>--treef</b>=<i>FILE</i></dt> 
<dd>input treefile, STDIN otherwise</dd> 
<dt><b>-r</b>, <b>--root</b></dt> 
<dd>remove root edge (if present)</dd> 
<dt><b>-l</b>, <b>--labels</b></dt> 
<dd>remove internal node labels</dd> 
<dt><b>-k</b>, <b>--knuckles</b></dt> 
<dd>remove 2-degree internal nodes</dd> 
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
<p>Copyright © 2017-2024 FePhyFoFum License GPLv3</p>
