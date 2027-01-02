---
title: "pxlstr(1)"
name: "pxlstr"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pxlstr/"
description: "pxlstr – print tree summary"
---

<p>pxlstr – print tree summary</p> <h2>SYNOPSIS</h2>
<pre><code>pxlstr [OPTIONS]...</code></pre><h2>DESCRIPTION</h2>
<p>Print tree summary. By default returns all properties. Alternatively choose 1 property. This will take a newick- or nexus-formatted tree from a file or STDIN.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b>, <b>--treef</b>=<i>FILE</i></dt> 
<dd>input tree file, STDIN otherwise</dd> 
<dt><b>-r</b>, <b>--rooted</b></dt> 
<dd>return whether the tree is rooted</dd> 
<dt><b>-a</b>, <b>--age</b></dt> 
<dd>return the height of root (must be rooted and ultrametric)</dd> 
<dt><b>-n</b>, <b>--ntips</b></dt> 
<dd>return the number of terminals</dd> 
<dt><b>-u</b>, <b>--ultrametric</b></dt> 
<dd>return whether tree is ultrametric</dd> 
<dt><b>-b</b>, <b>--binary</b></dt> 
<dd>return whether tree is binary</dd> 
<dt><b>-l</b>, <b>--length</b></dt> 
<dd>return the length of the tree</dd> 
<dt><b>-i</b>, <b>--tiplabels</b></dt> 
<dd>return all tip labels (one per line)</dd> 
<dt><b>-v</b>, <b>--rtvar</b></dt> 
<dd>return root-to-tip variance</dd> 
<dt><b>-o</b>, <b>--outf</b>=<i>FILE</i></dt> 
<dd>output tree stats file, STOUT otherwise</dd> 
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
<p>Copyright © 2016-2024 FePhyFoFum License: GPLv3</p>
