---
title: "treesize(1)"
name: "treesize"
section: "1"
letter: "t"
url: "/docs/linux/man/1-treesize/"
description: "treesize – Count the leaves of trees."
---

<p>treesize – Count the leaves of trees.</p> <h2>SYNOPSIS</h2>
<pre><code>treesize [OPTIONS] [treefile]</code></pre><h2>DESCRIPTION</h2>
<p>Count the leaves of trees. Output is a list of leaf names, one leaf per row. If there are multiple trees in the input file, there will be an empty line separating the leaves.</p>
<p><i>treefile</i> is the filename of the file containing trees in PRIME format.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display help (this text).</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version and exit</dd> 
<dt><b>-S</b>, <b>--read-tree-from-stdin</b></dt> 
<dd>read tree from STDIN (no &lt;treefile&gt;)</dd> 
<dt><b>-f</b>, <b>--input-format</b> <b>beepOrHybrid|inputxml</b></dt> 
<dd>The input format. Default is beepOrHybrid  </dd>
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
<p><b>primeDTLSR</b>(1), <b>primeDLRS</b>(1), <b>primeGEM</b>(1), <b><a href="/docs/linux/man/1-chainsaw/">chainsaw</a></b>(1), <b>reconcile</b>(1), <b>reroot</b>(1), <b>tree2leafnames</b>(1), <b>showtree</b>(1)</p>
