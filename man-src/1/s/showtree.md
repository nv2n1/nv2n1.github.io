---
title: "showtree(1)"
name: "showtree"
section: "1"
letter: "s"
url: "/docs/linux/man/1-showtree/"
description: "showtree – View and/or convert phylogenetic trees in the terminal."
---

<p>showtree – View and/or convert phylogenetic trees in the terminal.</p> <h2>SYNOPSIS</h2>
<pre><code>showtree [OPTIONS] [treefile]</code></pre><h2>DESCRIPTION</h2>
<p>View and/or convert phylogenetic trees in the terminal.</p>
<p><i>treefile</i> is the filename of the for the file containing trees in PRIME format.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display help (this text).</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version and exit</dd> 
<dt><b>-e</b>, <b>--show-edgetimes</b></dt> 
<dd>Show edge times</dd> 
<dt><b>-n</b>, <b>-show-nodetimes</b></dt> 
<dd>Show node times</dd> 
<dt><b>-b</b>, <b>--show-edgeweights</b></dt> 
<dd>Show edge weights (i.e. branch lengths)</dd> 
<dt><b>-x</b>, <b>--show-tot-edgetime</b></dt> 
<dd>Show total edge time instead of tree</dd> 
<dt><b>-y</b>, <b>--show-tot-edgeweight</b></dt> 
<dd>Show total edge weight instead of tree</dd> 
<dt><b>-c</b>, <b>--read-edge-times-after-colon</b></dt> 
<dd>Read edge times after colon</dd> 
<dt><b>-p</b>, <b>--convert-and-output-tree-in-prime-format</b></dt> 
<dd>Convert and output tree in PRIME format</dd> 
<dt><b>-i</b>, <b>--show-id</b></dt> 
<dd>Show ID (only valid together with -p)</dd> 
<dt><b>-S</b>, <b>--read-tree-from-stdin</b></dt> 
<dd>Read tree from STDIN (no &lt;treefile&gt; nor &lt;tree&gt; needed)</dd> 
<dt><b>-f</b>, <b>--format</b> <b>asciidrawing|prime|newick|simplenewick</b></dt> 
<dd>The output format. Default is asciidrawing. Output formats: <p>newick - convert and output tree in NEWICK format</p> <p>simplenewick - Simple newick format, no branch lengths. This also enables reading of unbalanced trees.</p> <p>prime - prime format</p> <p>asciidrawing - an ascii drawing</p>  </dd> 
<dt><b>-t</b>, <b>--tree-number</b></dt> 
<dd>Use the tree with this number. If not set all trees will be printed out.</dd> 
<dt><b>-t</b>, <b>--tree-number</b></dt> 
<dd>Use the tree with this number. If not set all trees will be printed out.   </dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Successful program execution.</dd> 
<dt><b>1</b></dt> 
<dd>Some error occurred  </dd>
</dl> <h2>URL</h2>
<dl> 
<dt>The prime-phylo home page: http://prime.sbc.su.se</dt> 

</dl> <h2>SEE ALSO</h2>
<p><b>primeDTLSR</b>(1), <b>primeDLRS</b>(1), <b>primeGEM</b>(1), <b><a href="/docs/linux/man/1-chainsaw/">chainsaw</a></b>(1), <b>reconcile</b>(1), <b>reroot</b>(1), <b>tree2leafnames</b>(1), <b>treesize</b>(1)</p>
