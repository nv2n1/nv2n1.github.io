---

title: "gc(1)"
name: "gc"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gc/"
description: "gc – count graph components"
---

<p>gc – count graph components</p> <h2>SYNOPSIS</h2>
<pre><code>gc [ -necCaDUrsv? ] [ files ]</code></pre><h2>DESCRIPTION</h2>
<p><b>gc</b> is a graph analogue to <b>wc</b> in that it prints to standard output the number of nodes, edges, connected components or clusters contained in the input files. It also prints a total count for all graphs if more than one graph is given.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>-n</b></dt> 
<dd>Count nodes.</dd> 
<dt><b>-e</b></dt> 
<dd>Count edges.</dd> 
<dt><b>-c</b></dt> 
<dd>Count connected components.</dd> 
<dt><b>-C</b></dt> 
<dd>Count clusters. By definition, a cluster is a graph or subgraph whose name begins with &quot;cluster&quot;.</dd> 
<dt><b>-a</b></dt> 
<dd>Count all. Equivalent to <b>-encC</b></dd> 
<dt><b>-r</b></dt> 
<dd>Recursively analyze subgraphs.</dd> 
<dt><b>-s</b></dt> 
<dd>Print no output. Only exit value is important.</dd> 
<dt><b>-D</b></dt> 
<dd>Only analyze directed graphs.</dd> 
<dt><b>-U</b></dt> 
<dd>Only analyze undirected graphs.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose output.</dd> 
<dt><b>-?</b></dt> 
<dd>Print usage information.</dd>
</dl>
<p>By default, <i>gc</i> returns the number of nodes and edges.</p> <h2>OPERANDS</h2>
<p>The following operand is supported:</p>
<dl> 
<dt><i>files</i></dt> 
<dd>Names of files containing 1 or more graphs in dot format. If no <i>files</i> operand is specified, the standard input will be used.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The following exit values are returned:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>Successful completion.</dd> 
<dt><b>1</b></dt> 
<dd>The <b>-U</b> or <b>-E</b> option was used, and a graph of the wrong type was encountered.</dd>
</dl> <h2>AUTHOR</h2>
<p>Emden R. Gansner &lt;erg@research.att.com&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-wc/">wc</a>(1), <a href="/docs/linux/man/1-acyclic/">acyclic</a>(1), <a href="/docs/linux/man/1-gvpr/">gvpr</a>(1), <a href="/docs/linux/man/1-gvcolor/">gvcolor</a>(1), <a href="/docs/linux/man/1-ccomps/">ccomps</a>(1), <a href="/docs/linux/man/1-sccmap/">sccmap</a>(1), <a href="/docs/linux/man/1-tred/">tred</a>(1), libgraph(3)</p>
