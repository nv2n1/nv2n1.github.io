---
title: "Graph::Writer::VCG(3)"
name: "graph-writer-vcg"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-writer-vcg/"
description: "Graph::Writer::VCG – write out directed graph in VCG format"
---

<p>Graph::Writer::VCG – write out directed graph in VCG format</p> <h2>SYNOPSIS</h2>
<pre><code>  use Graph;
  use Graph::Writer::VCG;
  $graph = Graph-&gt;new();
  # add edges and nodes to the graph
  $writer = Graph::Writer::VCG-&gt;new();
  $writer-&gt;write_graph($graph, 'mygraph.vcg');</code></pre><h2>DESCRIPTION</h2>
<p><b>Graph::Writer::VCG</b> is a class for writing out a directed graph in the file format used by the <i>VCG</i> tool, originally developed for Visualising Compiler Graphs. The graph must be an instance of the Graph class, which is actually a set of classes developed by Jarkko Hietaniemi.</p>
<p>If you have defined any attributes for the graph, nodes, or edges, they will be written out to the file, as long as they are attributes understood by VCG.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Constructor - generate a new writer instance.</p>

<pre>  $writer = Graph::Writer::VCG-&gt;new();
</pre>
<p>This doesn't take any arguments.</p> <h3><b>write_graph()</b></h3>
<p>Write a specific graph to a named file:</p>

<pre>  $writer-&gt;write_graph($graph, $file);
</pre>
<p>The $file argument can either be a filename, or a filehandle for a previously opened file.</p> <h2>KNOWN BUGS AND LIMITATIONS</h2>
<ul> <li>Attributes with non-atomic values aren't currently handled. This includes the <b>loc</b>, <b>classname</b>, <b>colorentry</b>, and <b>infoname</b> attributes for graphs, and the <b>loc</b> attribute for nodes,</li> <li>Can currently only handle <b>graph</b>, <b>node</b>, and <b>edge</b> elements and their attributes. So doesn't know about <b>foldnode_defaults</b> and things like that.</li>
</ul> <h2>SEE ALSO</h2>
<dl> 
<dt>http://www.cs.uni-sb.de/RW/users/sander/html/gsvcg1.html</dt> 
<dd>The home page for VCG.</dd> 
<dt>Graph</dt> 
<dd>Jarkko Hietaniemi's modules for representing directed graphs, available from CPAN under modules/by-module/Graph/</dd> 
<dt>Algorithms in Perl</dt> 
<dd>The O'Reilly book which has a chapter on directed graphs, which is based around Jarkko's modules.</dd> 
<dt>Graph::Writer</dt> 
<dd>The base-class for Graph::Writer::VCG</dd>
</dl> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/neilb/Graph-ReadWrite&gt;</p> <h2>AUTHOR</h2>
<p>Neil Bowers &lt;neil@bowers.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001-2012, Neil Bowers. All rights reserved. Copyright (c) 2001, Canon Research Centre Europe. All rights reserved.</p>
<p>This script is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
