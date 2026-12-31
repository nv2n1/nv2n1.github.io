---

title: "sccmap(1)"
name: "sccmap"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sccmap/"
description: "sccmap – extract strongly connected components of directed graphs"
---

<p>sccmap – extract strongly connected components of directed graphs</p> <h2>SYNOPSIS</h2>
<pre><code>sccmap [-dsSv] [ -ooutfile ] [ files ]</code></pre><h2>DESCRIPTION</h2>
<p><i>sccmap</i> decomposes digraphs into strongly connected components and an auxiliary map of the relationship between components. In this map, each component is collapsed into a node. The resulting graphs are printed to standard out. The number of nodes, edges and strongly connected components are printed to standard error. <b>sccmap</b> is a way of partitioning large graphs into more manageable pieces.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>-d</b></dt> 
<dd>Preserve degenerate components of only one node.</dd> 
<dt><b>-s</b></dt> 
<dd>Do not print the resulting graphs. Only the statistics are important.</dd> 
<dt><b>-S</b></dt> 
<dd>Just print the resulting graphs. No statistics are printed.</dd> 
<dt><b>-o</b><i>output</i></dt> 
<dd>Prints output to the file <i>output</i>. If not given, <b>sccmap</b> uses stdout.</dd> 
<dt><b>-v</b></dt> 
<dd>Generate additional statistics. In particular, <b>sccmap</b> prints the number of nodes, edges, connected components, and strongly connected components, followed by the fraction of nodes in a non-trivial strongly connected components, the maximum degree of the graph, and fraction of non-tree edges in the graph.</dd>
</dl> <h2>OPERANDS</h2>
<p>The following operand is supported:</p>
<dl> 
<dt><i>files</i></dt> 
<dd>Names of files containing 1 or more graphs in dot format. If no <i>files</i> operand is specified, the standard input will be used.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p><b>sccmap</b> emits a warning if it encounters an undirected graph, and ignores it.</p> <h2>AUTHORS</h2>
<p>Stephen C. North &lt;north@research.att.com&gt; <br/> Emden R. Gansner &lt;erg@research.att.com&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-gc/">gc</a>(1), <a href="/docs/linux/man/1-dot/">dot</a>(1), <a href="/docs/linux/man/1-acyclic/">acyclic</a>(1), <a href="/docs/linux/man/1-gvpr/">gvpr</a>(1), <a href="/docs/linux/man/1-gvcolor/">gvcolor</a>(1), <a href="/docs/linux/man/1-ccomps/">ccomps</a>(1), <a href="/docs/linux/man/1-tred/">tred</a>(1), libgraph(3)</p>
