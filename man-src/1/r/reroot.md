---
title: "reroot(1)"
name: "reroot"
section: "1"
letter: "r"
url: "/docs/linux/man/1-reroot/"
description: "reroot – Compute a (new) root for the tree."
---

<p>reroot – Compute a (new) root for the tree.</p>
 <h2>SYNOPSIS</h2>
<pre><code>reroot [OPTIONS] tree-file</code></pre><h2>DESCRIPTION</h2>
<p>This program reroots the trees in &lt;treefile&gt; on an selected edge.</p>
<p>The default is to output a random rerooting, but you can also choose to give the edge to put the root on, or an outgroup, or even all possible rootings.</p>
<p>Output is written to stdout unless the exhaustive rooting is chosen. Then -o is giving the prefix for filenames to use and the results are written to &lt;prefix&gt;_&lt;n&gt;.tree, where &lt;n&gt; is the node number of the head of the edge.</p>
<p>Warning! In the current implementation all time/length info is lost.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display help</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version and exit</dd> 
<dt><b>-S</b>, <b>--read-tree-from-stdin</b></dt> 
<dd>read tree from STDIN (no &lt;tree-file&gt;)</dd> 
<dt><b>-f</b>, <b>--input-format</b> <b>prime|inputxml</b></dt> 
<dd>The input format. Default is prime</dd> 
<dt><b>-e</b>, <b>--exhaustive</b></dt> 
<dd>Do all possible rootings</dd> 
<dt><b>-o</b>, <b>--output-file-prefix</b> <b>file-prefix</b></dt> 
<dd>The stem for filenames</dd> 
<dt><b>-n</b>, <b>--node-index</b> <b><i>INT</i></b></dt> 
<dd>Reroot tree at edge leading to node</dd> 
<dt><b>-g</b>, <b>--outgroup</b> <b><i>STRING</i></b></dt> 
<dd>Root tree at smallest subtree containing the leaves listed in a commaseparated arguments  </dd>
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
<p><b>primeDTLSR</b>(1), <b>primeDLRS</b>(1), <b>primeGEM</b>(1), <b><a href="/docs/linux/man/1-chainsaw/">chainsaw</a></b>(1), <b>reconcile</b>(1), <b>showtree</b>(1), <b>tree2leafnames</b>(1), <b>treesize</b>(1)</p>
