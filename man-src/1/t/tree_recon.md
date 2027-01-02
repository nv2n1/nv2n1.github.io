---
title: "tree_recon(1)"
name: "tree_recon"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tree_recon/"
description: "tree_recon – Tree reconstruction"
---

<p>tree_recon – Tree reconstruction</p> <h2>SYNOPSIS</h2>
<pre><code>tree_recon [OPTIONS] -m IN.DIST</code></pre><h2>DESCRIPTION</h2>
<p>Reconstruct phylogenetic tree from Phylip matrix <i>IN.DIST</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display the help message.</dd> 
<dt><b>--version</b></dt> 
<dd>Display version information.</dd>
</dl> <h3>Input / Output:</h3>
<dl> 
<dt><b>-m</b>, <b>--matrix</b> <i>INPUT_FILE</i></dt> 
<dd>Name Phylip distance matrix file. Must contain at least three species. Valid filetype is: <i>.dist</i>.</dd> 
<dt><b>-o</b>, <b>--out-file</b> <i>OUTPUT_FILE</i></dt> 
<dd>Path to write output to. Valid filetypes are: <i>.newick</i> and <i>.dot</i>. Default: <i>tree.dot</i>.</dd>
</dl> <h3>Algorithm Options:</h3>
<dl> 
<dt><b>-b</b>, <b>--build</b> <i>STRING</i></dt> 
<dd>Tree building method. <i>nj</i>: neighbour-joining, <i>min</i>: UPGMA single linkage, <i>max</i>: UPGMA complete linkage, <i>avg</i>: UPGMA average linkage, <i>wavg</i>: UPGMA weighted average linkage. Neighbour-joining creates an unrooted tree. We root that tree at the least joined pair. One of <i>nj</i>, <i>min</i>, <i>max</i>, <i>avg</i>, and <i>wavg</i>. Default: <i>nj</i>.</dd>
</dl> <h2>CONTACT AND REFERENCES</h2>
<dl> 
<dt>For questions or comments, contact:</dt> 
<dd>Tobias Rausch &lt;rausch@embl.de&gt;</dd> 
<dt>SeqAn Homepage:</dt> 
<dd>https://www.seqan.de</dd>
</dl>
