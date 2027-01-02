---
title: "Graph::Writer::DSM(3)"
name: "graph-writer-dsm"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-writer-dsm/"
description: "Graph::Writer::DSM – draw graph as a DSM matrix"
---

<p>Graph::Writer::DSM – draw graph as a DSM matrix</p> <h2>VERSION</h2>
<p>version 0.008</p> <h2>DESCRIPTION</h2>
<p>Write graph as a quadractic matrix N x N, where N is the number of vertices in the graph. It is useful to visualize graphs with at least 1k vertices.</p>
<p>See more about DSM: &lt;http://en.wikipedia.org/wiki/Design_structure_matrix&gt;.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Graph;
    use Graph::Writer::DSM;
    my $graph = Graph-&gt;new();
    my $writer = Graph::Writer::DSM-&gt;new(%OPTIONS);
    $writer-&gt;write_graph($graph, "output.png");</code></pre> <h2><b>new()</b></h2>
<p>Like Graph::Writer::GraphViz, this module provide some extra parameters to <b>new()</b> method.</p>

<pre>    $writer = Graph::Writer::DSM-&gt;new(color =&gt; 'red');
</pre>
<p>Supported parameters are:</p>
<dl> 
<dt>pointsize</dt> 
<dd>Default: 0.2.</dd> 
<dt>color</dt> 
<dd>Default: 'blue'.</dd> 
<dt>tics_label</dt> 
<dd>Default: false.</dd>
</dl> <h2><b>write_graph()</b></h2>
<p>Write a specific graph to a named file:</p>

<pre>    $writer-&gt;write_graph($graph, $file);
</pre>
<p>The $file argument can either be a filename, or a filehandle for a previously opened file.</p> <h2>SEE ALSO</h2>
<p>Graph, Graph::Writer, Chart::Gnuplot.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2013, Joenio Costa</p>
