---
title: "make2graph(1)"
name: "make2graph"
section: "1"
letter: "m"
url: "/docs/linux/man/1-make2graph/"
description: "makefile2graph – Creates a graph of dependencies from GNU-Make"
---

<p>makefile2graph – Creates a graph of dependencies from GNU-Make</p> <h2>SYNOPSIS</h2>
<pre><code>make -Bnd | make2graph &gt; output.dot</code></pre><h2>DESCRIPTION</h2>
<p>Creates a graph of dependencies from GNU-Make; Output is a graphiz-dot file or a Gexf-XML file. sub-makefiles are not supported.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b></dt> 
<dd>formats :(x) XML output (gexf), (E) print a list of deepest targets, (l) print a list of targets, (d) dot output (default)</dd> 
<dt><b>-b</b></dt> 
<dd>print file basename</dd> 
<dt><b>-s</b></dt> 
<dd>print file extension</dd> 
<dt><b>-r</b></dt> 
<dd>show root node</dd> 
<dt><b>-v</b></dt> 
<dd>print version</dd>
</dl> <h2>SEE ALSO</h2>
<p>makefile2graph(1), <a href="/docs/linux/man/1-make/">make</a>(1), <a href="/docs/linux/man/1-dot/">dot</a>(1)</p> <h2>AUTHOR</h2>
<p>Pierre Lindenbaum (@yokofakun)</p>
