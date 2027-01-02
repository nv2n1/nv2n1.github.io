---
title: "Graph::Reader::XML(3)"
name: "graph-reader-xml"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-reader-xml/"
description: "Graph::Reader::XML – class for reading a Graph instance from XML"
---

<p>Graph::Reader::XML – class for reading a Graph instance from XML</p> <h2>SYNOPSIS</h2>
<pre><code>  use Graph::Reader::XML;
  use Graph;
  $reader = Graph::Reader::XML-&gt;new();
  $graph = $reader-&gt;read_graph('mygraph.xml');</code></pre><h2>DESCRIPTION</h2>
<p><b>Graph::Reader::XML</b> is a perl class used to read a directed graph stored as XML, and return an instance of the <b>Graph</b> class.</p>
<p>The XML format is designed to support the Graph classes: it can be used to represent a single graph with a collection of nodes, and edges between those nodes. The graph, nodes, and edges can all have attributes specified,</p>
<p><b>Graph::Reader::XML</b> is a subclass of <b>Graph::Reader</b>, which defines the generic interface for Graph reader classes.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Constructor - generate a new reader instance.</p>

<pre>  $reader = Graph::Reader::XML-&gt;new();
</pre>
<p>This doesn't take any arguments.</p> <h3><b>read_graph()</b></h3>
<p>Read a graph from a file:</p>

<pre>  $graph = $reader-&gt;read_graph( $file );
</pre>
<p>The $file argument can be either a filename or a filehandle of a previously opened file.</p> <h2>KNOWN BUGS</h2>
<p>Attribute values must be scalar. If they're not, well, you're on your own.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Graph::Reader</dt> 
<dd>The base class for <b>Graph::Reader::XML</b>.</dd> 
<dt>Graph::Writer::XML</dt> 
<dd>Used to serialise a Graph instance as XML.</dd> 
<dt>Graph</dt> 
<dd>Jarkko Hietaniemi's classes for representing directed graphs.</dd>
</dl> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/neilb/Graph-ReadWrite&gt;</p> <h2>AUTHOR</h2>
<p>Neil Bowers &lt;neil@bowers.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001-2012, Neil Bowers. All rights reserved. Copyright (c) 2001, Canon Research Centre Europe. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
