---
title: "makefile2graph(1)"
name: "makefile2graph"
section: "1"
letter: "m"
url: "/docs/linux/man/1-makefile2graph/"
description: "makefile2graph – Creates a graph of dependencies from GNU-Make"
---

<p>makefile2graph – Creates a graph of dependencies from GNU-Make</p> <h2>SYNOPSIS</h2>
<pre><code>makefile2graph
makefile2graph -B</code></pre><h2>DESCRIPTION</h2>
<p>Creates a graph of dependencies from GNU-Make; Output is a graphiz-dot file. sub-makefiles are not supported.</p> <h2>OPTIONS</h2>
<p>The options of makefile2graph are the same as <a href="/docs/linux/man/1-make/">make</a>(1).</p>
<dl> 
<dt><b>-B</b>, <b>--always-make</b></dt> 
<dd>Show the graph as though all targets would be remade from scratch.</dd>
</dl> <h2>SEE ALSO</h2>
<p>make2graph(1), <a href="/docs/linux/man/1-make/">make</a>(1), <a href="/docs/linux/man/1-dot/">dot</a>(1)</p> <h2>AUTHOR</h2>
<p>Shaun jackmnan (@sjackman) wrote this small script. <br/> Pierre Lindenbaum (@yokofakun) wrote make2graph.</p>
