---
title: "Graph::Reader::HTK(3)"
name: "graph-reader-htk"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-reader-htk/"
description: "Graph::Reader::HTK – read an HTK lattice in as an instance of Graph"
---

<p>Graph::Reader::HTK – read an HTK lattice in as an instance of Graph</p> <h2>SYNOPSIS</h2>
<pre><code>  use Graph::Reader::HTK;
  $reader = Graph::Reader::HTK-&gt;new;
  $graph = $reader-&gt;read_graph('mylattice.lat');</code></pre><h2>DESCRIPTION</h2>
<p>This module can be used to read a directed graph in the HTK &lt;http://htk.eng.cam.ac.uk&gt; lattice format. It returns an instance of the Graph class.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Graph</dt> 
<dd>Jarkko Hietaniemi's Graph class and others, used for representing and manipulating directed graphs. Available from CPAN. Also described / used in the chapter on directed graph algorithms in the <b>Algorithms in Perl</b> book from O'Reilly.</dd> 
<dt>Graph::Reader</dt> 
<dd>The base-class for this module, which defines the public methods, and describes the ideas behind Graph reader and writer modules.</dd> 
<dt>Graph::Writer::HTK</dt> 
<dd>A class which will write a perl Graph out as an HTK lattice.</dd> 
<dt>HTK &lt;http://htk.eng.cam.ac.uk&gt;</dt> 
<dd>The Hidden Markov Model Toolkit.</dd>
</dl> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/neilb/Graph-ReadWrite&gt;</p> <h2>AUTHOR</h2>
<p>Neil Bowers &lt;neil@bowers.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2012, Neil Bowers. All rights reserved. Copyright (c) 2000, Canon Research Centre Europe. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
