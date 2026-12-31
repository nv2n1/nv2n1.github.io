---

title: "unflatten(1)"
name: "unflatten"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unflatten/"
description: "unflatten – adjust directed graphs to improve layout aspect ratio"
---

<p>unflatten – adjust directed graphs to improve layout aspect ratio</p> <h2>SYNOPSIS</h2>
<pre><code>unflatten [-f?] [-llen] [-clen ] [ -o outfile ] [ files ]</code></pre><h2>DESCRIPTION</h2>
<p><b>unflatten</b> is a preprocessor to <b>dot</b> that is used to improve the aspect ratio of graphs having many leaves or disconnected nodes. The usual layout for such a graph is very wide or tall. <b>unflatten</b> creates chains with invisible edges or adjusts the <b>minlen</b> on edges to improve layout compaction.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>-l</b><i> len</i></dt> 
<dd>The <b>minlen</b> of leaf edges is staggered between 1 and <i>len</i> (a small integer).</dd> 
<dt><b>-f</b></dt> 
<dd>Applies the <b>-l</b> option to fanout nodes whose indegree and outdegree are both 1. This helps with structures such as <i>a -&gt; {w x y z} -&gt; b</i>. This option only works if the <b>-l</b> flag is set.</dd> 
<dt><b>-c</b><i> len</i></dt> 
<dd>Form disconnected nodes into chains of up to <i>len</i> edges.</dd> 
<dt><b>-o</b><i> outfile</i></dt> 
<dd>causes the output to be written to the specified file; by default, output is written to <b>stdout</b>.</dd> 
<dt><b>-?</b></dt> 
<dd>Prints the usage and exits.</dd>
</dl> <h2>OPERANDS</h2>
<p>The following operand is supported:</p>
<dl> 
<dt><i>files</i></dt> 
<dd>Names of files containing 1 or more graphs in dot format. If no <i>files</i> operand is specified, the standard input will be used.</dd>
</dl> <h2>AUTHORS</h2>
<p>Stephen C. North &lt;north@research.att.com&gt; <br/> Emden R. Gansner &lt;erg@research.att.com&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-gc/">gc</a>(1), <a href="/docs/linux/man/1-dot/">dot</a>(1), <a href="/docs/linux/man/1-acyclic/">acyclic</a>(1), <a href="/docs/linux/man/1-gvpr/">gvpr</a>(1), <a href="/docs/linux/man/1-gvcolor/">gvcolor</a>(1), <a href="/docs/linux/man/1-ccomps/">ccomps</a>(1), <a href="/docs/linux/man/1-tred/">tred</a>(1), libgraph(3)</p>
