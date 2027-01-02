---
title: "Graph::Writer::Dot(3)"
name: "graph-writer-dot"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-writer-dot/"
description: "Graph::Writer::Dot – write out directed graph in Dot format"
---

<p>Graph::Writer::Dot – write out directed graph in Dot format</p> <h2>SYNOPSIS</h2>
<pre><code>  use Graph;
  use Graph::Writer::Dot;
  $graph = Graph-&gt;new();
  # add edges and nodes to the graph
  $writer = Graph::Writer::Dot-&gt;new();
  $writer-&gt;write_graph($graph, 'mygraph.dot');</code></pre><h2>DESCRIPTION</h2>
<p><b>Graph::Writer::Dot</b> is a class for writing out a directed graph in the file format used by the <i>dot</i> tool (part of the AT+T graphviz package). The graph must be an instance of the Graph class, which is actually a set of classes developed by Jarkko Hietaniemi.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Constructor - generate a new writer instance.</p>

<pre>  $writer = Graph::Writer::Dot-&gt;new();
</pre>
<p>This can take one optional argument that tell to cluster nodes in subgraphs by using the attribute passed as value. See:</p>

<pre>  $writer = Graph::Writer::Dot-&gt;new(cluster =&gt; 'group');
</pre>
<p>It will group nodes that have the the same value in the 'group' attribute.</p> <h3><b>write_graph()</b></h3>
<p>Write a specific graph to a named file:</p>

<pre>  $writer-&gt;write_graph($graph, $file);
</pre>
<p>The $file argument can either be a filename, or a filehandle for a previously opened file.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>www.graphviz.org &lt;http://www.graphviz.org/&gt;</dt> 
<dd>The home page for the AT+T graphviz toolkit that includes the dot tool.</dd> 
<dt>Graph</dt> 
<dd>Jarkko Hietaniemi's modules for representing directed graphs, available from CPAN under modules/by-module/Graph/</dd> 
<dt>Algorithms in Perl</dt> 
<dd>The O'Reilly book which has a chapter on directed graphs, which is based around Jarkko's modules.</dd> 
<dt>Graph::Writer</dt> 
<dd>The base-class for Graph::Writer::Dot</dd>
</dl> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/neilb/Graph-ReadWrite&gt;</p> <h2>AUTHOR</h2>
<p>Neil Bowers &lt;neil@bowers.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001-2012, Neil Bowers. All rights reserved. Copyright (c) 2001, Canon Research Centre Europe. All rights reserved.</p>
<p>This script is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
