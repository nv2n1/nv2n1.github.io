---
title: "reconcile(1)"
name: "reconcile"
section: "1"
letter: "r"
url: "/docs/linux/man/1-reconcile/"
description: "reconcile – This program outputs the reconciliation that minimizes the number of duplications"
---

<p>reconcile – This program outputs the reconciliation that minimizes the number of duplications</p>
 <h2>SYNOPSIS</h2>
<pre><code>reconcile [OPTIONS] gene-tree species-tree [gene-species-map]</code></pre><h2>DESCRIPTION</h2>
<p>This program outputs the reconciliation that minimizes the number of duplications</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display help (this text).</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version and exit</dd> 
<dt><b>-r</b>, <b>--reroot</b> <b>any|random|no</b></dt> 
<dd>Reroot the tree to minimize the number of implied duplications/losses if the most parsimonious reconciliation is chosen. Default is &quot;no&quot;.</dd> 
<dt><b>-w</b> <b>--weights</b> <b><i>FLOAT</i></b> <b><i>FLOAT</i></b></dt> 
<dd>Determine the relative importance of duplications vs losses. First weight is for duplications and the second for losses. The default is 1.0,0.0 which counts duplications only. Weights are required to be positive.  </dd>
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
