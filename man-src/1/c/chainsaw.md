---

title: "chainsaw(1)"
name: "chainsaw"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chainsaw/"
description: "chainsaw – Cut a gene tree based on a reconciliation"
---

<p>chainsaw – Cut a gene tree based on a reconciliation</p> <h2>SYNOPSIS</h2>
<pre><code>chainsaw [OPTIONS] reconciled-gene-tree species-tree</code></pre><h2>DESCRIPTION</h2>
<p><i>reconciled-gene-tree is the filename of the file containing trees in PRIME</i> format. Notice that the node id is optional and if left out all species nodeswill be used recursively.</p>
<p><i>species-tree is the species tree</i></p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display help (this text).</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version and exit</dd> 
<dt><b>-g</b>, <b>--guest-tree-format</b> <b>primeOrHybrid|inputxml</b></dt> 
<dd>The input format. Default is primeOrHybrid</dd> 
<dt><b>-h</b>, <b>--host-tree-format</b> <b>primeOrHybrid|inputxml</b></dt> 
<dd>The input format of the host tree. Default is primeOrHybrid</dd> 
<dt><b>-x</b>, <b>--node-name=STRING</b></dt> 
<dd>A named species node to cut at</dd> 
<dt><b>-i</b>, <b>--node-id=INT</b></dt> 
<dd>The numerical id of a species node to cut at  </dd>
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
<p><b>primeDTLSR</b>(1), <b>primeDLRS</b>(1), <b>primeGEM</b>(1), <b>showtree</b>(1), <b>reconcile</b>(1), <b>reroot</b>(1), <b>tree2leafnames</b>(1), <b>treesize</b>(1)</p>
