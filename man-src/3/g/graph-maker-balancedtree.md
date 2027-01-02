---
title: "Graph::Maker::BalancedTree(3)"
name: "graph-maker-balancedtree"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-maker-balancedtree/"
description: "Graph::Maker::BalancedTree – Creates a balanced tree with specified fan out and height"
---

<p>Graph::Maker::BalancedTree – Creates a balanced tree with specified fan out and height</p> <h2>VERSION</h2>
<p>Version 0.01</p> <h2>SYNOPSIS</h2>
<p>Creates a tree of the given height and a fan out of fan_out. If the graph is directed, then edges are added in both directions to create an undirected graph.</p><pre><code>        use strict;
        use warnings;
        use Graph;
        use Graph::Maker;
        use Graph::Maker::BalancedTree;
        my $g = new Graph::Maker('balanced_tree', fan_out =&gt; 3, height =&gt; 3);
        # work with the graph</code></pre><h2>FUNCTIONS</h2> <h3>new %params</h3>
<p>Creates a tree of the given height and fan out. The parameters are graph_maker, fan_out (fan_out &gt;= 2) and height (height &gt;= 1), and any others are passed onto Graph's constructor. If graph_maker is specified, it will be called to create the Graph class (for example if you have a subclass of Graph); otherwise, this defaults to create a Graph with the parameters specified.</p> <h2>AUTHOR</h2>
<p>Matt Spear, &quot;&lt;batman900+cpan at gmail.com&gt;&quot;</p> <h2>BUGS</h2>
<p>None at the moment...</p>
<p>Please report any bugs or feature requests to &quot;bug-graph-maker-balancedtree at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Graph-Maker&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008 Matt Spear, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
