---
title: "Graph::Maker::SmallWorldWS(3)"
name: "graph-maker-smallworldws"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-maker-smallworldws/"
description: "Graph::Maker::SmallWorldWS – Creates a small-world graph according to (Newman) Watt and Strogatz"
---

<p>Graph::Maker::SmallWorldWS – Creates a small-world graph according to (Newman) Watt and Strogatz</p> <h2>VERSION</h2>
<p>Version 0.01</p> <h2>SYNOPSIS</h2>
<p>Creates a small world graph according to (Newman and) Watt and Strogatz's model. A small world graph has an approximate power law degree distribution and a high clustering coefficient. If the graph is directed then edges are added in both directions to create an undirected graph.</p><pre><code>        use strict;
        use warnings;
        use Graph;
        use Graph::Maker;
        use Graph::Maker::SmallWorldWS;
        my $g = new Graph::Maker('small_world_ws', N =&gt; 10, K =&gt; 2, PR =&gt; .1, undirected =&gt; 1);
        my $g2 = new Graph::Maker('small_world_ws', N =&gt; 10, K =&gt; 2, PR =&gt; .1, keep_edges =&gt; 1, undirected =&gt; 1);
        # work with the graph</code></pre><h2>FUNCTIONS</h2> <h3>new %params</h3>
<p>Creates a small world graph with N nodes, K initial connections, and a probability of rewiring of PR according to Watts and Strogats. The recognized parameters are N, K, PR, graph_maker, and keep_edges any others are passed onto Graph's constructor. If N is not given it defaults to 0. If K is not given it defaults to 0. If PR is not given it defaults to 0. keep_edges uses the Newman, Watts and Strogatz model where &quot;rewiring&quot; adds an edge between two random nodes, instead of removing and then adding. If graph_maker is specified it will be called to create the Graph class as desired (for example if you have a subclass of Graph), this defaults to create a Graph with the parameters specified.</p> <h2>AUTHOR</h2>
<p>Matt Spear, &quot;&lt;batman900+cpan at gmail.com&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-graph-maker-smallworldws at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Graph-Maker&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008 Matt Spear, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
