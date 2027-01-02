---
title: "Graph::Writer::HTK(3)"
name: "graph-writer-htk"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-writer-htk/"
description: "Graph::Writer::HTK – write a perl Graph out as an HTK lattice file"
---

<p>Graph::Writer::HTK – write a perl Graph out as an HTK lattice file</p> <h2>SYNOPSIS</h2>
<pre><code>  use Graph::Writer::HTK;
  $writer = Graph::Reader::HTK-&gt;new();
  $reader-&gt;write_graph($graph, 'mylattice.lat');</code></pre><h2>DESCRIPTION</h2>
<p>This module will write a directed graph to a file in the HTK &lt;http://htk.eng.cam.ac.uk&gt; lattice format. The graph must be an instance of the Graph class.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Graph</dt> 
<dd>Jarkko Hietaniemi's Graph class and others, used for representing and manipulating directed graphs. Available from CPAN. Also described / used in the chapter on directed graph algorithms in the <b>Algorithms in Perl</b> book from O'Reilly.</dd> 
<dt>Graph::Writer</dt> 
<dd>The base-class for this module, which defines the public methods, and describes the ideas behind Graph reader and writer modules.</dd> 
<dt>Graph::Reader::HTK</dt> 
<dd>A class which will read a perl Graph from an HTK lattice file.</dd>
</dl> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/neilb/Graph-ReadWrite&gt;</p> <h2>AUTHOR</h2>
<p>Neil Bowers &lt;neil@bowers.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2012, Neil Bowers. All rights reserved. Copyright (c) 2000, Canon Research Centre Europe. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
