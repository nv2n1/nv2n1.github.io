---
title: "pxbp(1)"
name: "pxbp"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pxbp/"
description: "pxbp – print out bipartitions found in treefiles"
---

<p>pxbp – print out bipartitions found in treefiles</p> <h2>SYNOPSIS</h2>
<pre><code>pxbp [OPTIONS]...</code></pre><h2>DESCRIPTION</h2>
<p>This will print out bipartitions found in treefile. Trees are assumed rooted unless the <b>-e</b> argument is provided. This will take a newick- or nexus-formatted tree from a file or STDIN.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b>, <b>--treef</b>=<i>FILE</i></dt> 
<dd>input treefile, STDIN otherwise</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>give more output</dd> 
<dt><b>-e</b>, <b>--edgeall</b></dt> 
<dd>force edgewise (not node - so when things are unrooted) and assume all taxa are present in all trees</dd> 
<dt><b>-u</b>, <b>--uniquetree</b></dt> 
<dd>output unique trees and *no* other output</dd> 
<dt><b>-m</b>, <b>--maptree</b>=<i>FILE</i></dt> 
<dd>put the bipart freq on the edges of this tree. This will create a *.pxbpmapped.tre file.</dd> 
<dt><b>-c</b>, <b>--cutoff</b></dt> 
<dd>skip biparts that have support lower than this.</dd> 
<dt><b>-s</b>, <b>--suppress</b></dt> 
<dd>don't print all the output (maybe you use this with the maptree feature</dd> 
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
<p>Copyright © 2017-2024 FePhyFoFum License GPLv3</p>
