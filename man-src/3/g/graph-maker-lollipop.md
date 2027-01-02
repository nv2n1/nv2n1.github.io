---
title: "Graph::Maker::Lollipop(3)"
name: "graph-maker-lollipop"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-maker-lollipop/"
description: "Graph::Maker::Lollipop – Creates a lollipop graph."
---

<p>Graph::Maker::Lollipop – Creates a lollipop graph.</p> <h2>VERSION</h2>
<p>Version 0.01</p> <h2>SYNOPSIS</h2>
<p>Creates the lollipop graph with N1 nodes on the left and N2 nodes in a bar. A lollipop graph is one in which there is one fully-connected components of size N1 connected to a single path of N2 nodes. If the graph is directed then edges are added in both directions to create an undirected graph.</p><pre><code>        use strict;
        use warnings;
        use Graph;
        use Graph::Maker;
        use Graph::Maker::Lollipop;
        my $g = new Graph::Maker('lollipop', N1 =&gt; 4, N2 =&gt; 2);
        # work with the graph</code></pre><h2>FUNCTIONS</h2> <h3>new %params</h3>
<p>Creates the lollipop graph with N1 nodes on the left and N2 nodes in the bar, The recognized parameters are N1 (N1 &gt;= 2), N2 (N2 &gt;= 0), graph_maker, and any others are passed onto Graph's constructor. If graph_maker is specified, it will be called to create the Graph class (for example if you have a subclass of Graph), this defaults to create a Graph with the parameters specified.</p> <h2>AUTHOR</h2>
<p>Matt Spear, &quot;&lt;batman900+cpan at gmail.com&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-graph-maker-lollipop at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Graph-Maker&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008 Matt Spear, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
