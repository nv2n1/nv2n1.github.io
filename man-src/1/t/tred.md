---

title: "tred(1)"
name: "tred"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tred/"
description: "tred – transitive reduction filter for directed graphs"
---

<p>tred – transitive reduction filter for directed graphs</p> <h2>SYNOPSIS</h2>
<pre><code>tred [ -ovr? ] [ files ]</code></pre><h2>DESCRIPTION</h2>
<p><b>tred</b> computes the transitive reduction of directed graphs, and prints the resulting graphs to a file or standard output. This removes edges implied by transitivity. Nodes and subgraphs are not otherwise affected. The ``meaning'' and validity of the reduced graphs is application dependent. <b>tred</b> is particularly useful as a preprocessor to <i>dot</i> to reduce clutter in dense layouts.</p>
<p>Undirected graphs are silently ignored.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>-o FILE</b></dt> 
<dd>Redirect output to the given file. By default, output goes to stdout.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose output to stderr.</dd> 
<dt><b>-r</b></dt> 
<dd>Print information of removed edges to stderr.</dd> 
<dt><b>-?</b></dt> 
<dd>Print usage information.</dd>
</dl> <h2>OPERANDS</h2>
<p>The following operand is supported:</p>
<dl> 
<dt><i>files</i></dt> 
<dd>Names of files containing 1 or more graphs in dot format. If no <i>files</i> operand is specified, the standard input will be used.</dd>
</dl> <h2>BUGS</h2>
<p>Using bitmaps internally would substantially decrease running time.</p> <h2>DIAGNOSTICS</h2>
<p>If a graph has cycles, its transitive reduction is not uniquely defined. In this case <i>tred</i> emits a warning.</p> <h2>AUTHORS</h2>
<p>Stephen C. North &lt;north@research.att.com&gt; <br/> Emden R. Gansner &lt;erg@research.att.com&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-gc/">gc</a>(1), <a href="/docs/linux/man/1-dot/">dot</a>(1), <a href="/docs/linux/man/1-acyclic/">acyclic</a>(1), <a href="/docs/linux/man/1-gvpr/">gvpr</a>(1), <a href="/docs/linux/man/1-gvcolor/">gvcolor</a>(1), <a href="/docs/linux/man/1-ccomps/">ccomps</a>(1), <a href="/docs/linux/man/1-sccmap/">sccmap</a>(1), libgraph(3)</p>
