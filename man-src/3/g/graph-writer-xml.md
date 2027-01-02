---
title: "Graph::Writer::XML(3)"
name: "graph-writer-xml"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-writer-xml/"
description: "Graph::Writer::XML – write out directed graph as XML"
---

<p>Graph::Writer::XML – write out directed graph as XML</p> <h2>SYNOPSIS</h2>
<pre><code>    use Graph;
    use Graph::Writer::XML;
    $graph = Graph-&gt;new();
    # add edges and nodes to the graph
    $writer = Graph::Writer::XML-&gt;new();
    $writer-&gt;write_graph($graph, 'mygraph.xml');</code></pre><h2>DESCRIPTION</h2>
<p><b>Graph::Writer::XML</b> is a class for writing out a directed graph in a simple XML format. The graph must be an instance of the Graph class, which is actually a set of classes developed by Jarkko Hietaniemi.</p>
<p>The XML format is designed to support the Graph classes: it can be used to represent a single graph with a collection of nodes, and edges between those nodes. The graph, nodes, and edges can all have attributes specified, where an attribute is a (name,value) pair, with the value being scalar.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Constructor - generate a new writer instance.</p>

<pre>    $writer = Graph::Writer::XML-&gt;new();
</pre>
<p>This doesn't take any arguments.</p> <h3><b>write_graph()</b></h3>
<p>Write a specific graph to a named file:</p>

<pre>    $writer-&gt;write_graph($graph, $file);
</pre>
<p>The $file argument can either be a filename, or a filehandle for a previously opened file.</p> <h2>KNOWN BUGS</h2>
<p>Attribute values must be scalar. If they're not, well, you're on your own.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>XML::Writer</dt> 
<dd>The perl module used to actually write out the XML. It handles entities etc.</dd> 
<dt>Graph</dt> 
<dd>Jarkko Hietaniemi's modules for representing directed graphs, available from CPAN under modules/by-module/Graph/</dd> 
<dt>Algorithms in Perl</dt> 
<dd>The O'Reilly book which has a chapter on directed graphs, which is based around Jarkko's modules.</dd> 
<dt>Graph::Writer</dt> 
<dd>The base-class for Graph::Writer::XML</dd>
</dl> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/neilb/Graph-ReadWrite&gt;</p> <h2>AUTHOR</h2>
<p>Neil Bowers &lt;neil@bowers.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001-2012, Neil Bowers. All rights reserved. Copyright (c) 2001, Canon Research Centre Europe. All rights reserved.</p>
<p>This script is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
