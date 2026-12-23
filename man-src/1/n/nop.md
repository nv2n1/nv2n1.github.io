---

title: "nop(1)"
name: "nop"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nop/"
description: "nop – pretty-print graph file"
---

<p>nop – pretty-print graph file</p> <h2>SYNOPSIS</h2>
<pre><code>nop [ -p? ] [ files ]</code></pre><h2>DESCRIPTION</h2>
<p><b>nop</b> reads a stream of graphs and prints each in pretty-printed (canonical) format on stdout. If no <i>files</i> are given, it reads from stdin.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>-p</b></dt> 
<dd>Produce no output - just check the input for valid DOT.</dd> 
<dt><b>-?</b></dt> 
<dd>Print usage information.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>If any errors occurred while processing any input, such as a file not found or a file containing illegal DOT, <b>EXIT_FAILURE</b> is returned. Otherwise <b>EXIT_SUCCESS</b> is returned.</p> <h2>SEE ALSO</h2>
<p>wc(1), <a href="/docs/linux/man/1-acyclic/">acyclic</a>(1), <a href="/docs/linux/man/1-gvpr/">gvpr</a>(1), <a href="/docs/linux/man/1-gvcolor/">gvcolor</a>(1), <a href="/docs/linux/man/1-ccomps/">ccomps</a>(1), <a href="/docs/linux/man/1-sccmap/">sccmap</a>(1), <a href="/docs/linux/man/1-tred/">tred</a>(1), libgraph(3)</p>
