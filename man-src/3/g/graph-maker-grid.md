---
title: "Graph::Maker::Grid(3)"
name: "graph-maker-grid"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-maker-grid/"
description: "Graph::Maker::Grid – Creates a graph in a d-dimensional grid."
---

<p>Graph::Maker::Grid – Creates a graph in a d-dimensional grid.</p> <h2>VERSION</h2>
<p>Version 0.01</p> <h2>SYNOPSIS</h2>
<p>Creates a grid with the specified number of nodes in each dimension.</p><pre><code>        use strict;
        use warnings;
        use Graph;
        use Graph::Maker;
        use Graph::Maker::Grid;
        my $g = new Graph::Maker('grid', dims =&gt; [3,4], undirected =&gt; 1); # 3 by 4 grid
        my $g2 = new Graph::Maker('grid', dims =&gt; [3,4], cyclic =&gt; 1, undirected =&gt; 1); # 3 by 4 grid with wrap-around
        # work with the graph</code></pre><h2>FUNCTIONS</h2> <h3>new %params</h3>
<p>Creates a grid with the specified number of nodes in each dimension (dims). The recognized parameters are dims (an array reference where the ith element gives the number of nodes in that dimension; all elements have to be positive), graph_maker, cyclic (if true then the grid wraps-around), and any others are passed onto Graph's constructor. If dims is an empty array reference, it returns an empty graph. If graph_maker is specified , it will be called to create the Graph class as desired (for example if you have a subclass of Graph).</p> <h2>AUTHOR</h2>
<p>Matt Spear, &quot;&lt;batman900+cpan at gmail.com&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-graph-maker-grid at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Graph-Maker&gt;. If graph_maker is specified it will be called to create the Graph class as desired (for example if you have a subclass of Graph), this defaults to create a Graph with the parameters specified.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>This package owes a lot to NetworkX.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008 Matt Spear, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
