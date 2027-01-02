---
title: "Graph::Maker::CompleteBipartite(3)"
name: "graph-maker-completebipartite"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-maker-completebipartite/"
description: "Graph::Maker::CompleteBipartite – Creates a complete bipartite graph."
---

<p>Graph::Maker::CompleteBipartite – Creates a complete bipartite graph.</p> <h2>VERSION</h2>
<p>Version 0.01</p> <h2>SYNOPSIS</h2>
<p>Creates a complete bipartite graph with N1 nodes in one set and N2 in the other. A complete bipartite graph is one in which it can be decomposed into two unique sets with edges only between these sets, and every node in one set is linked to every node in the other set. If the graph is directed then edges are added in both directions to create an undirected graph.</p><pre><code>        use strict;
        use warnings;
        use Graph;
        use Graph::Maker;
        use Graph::Maker::CompleteBipartite;
        my (@a, @b);
        $g = new Graph::Maker('complete_bipartite', N1 =&gt; 5, N2 =&gt; 4, undirected =&gt; 1);
        # work with the graph</code></pre><h2>FUNCTIONS</h2> <h3>new %params</h3>
<p>Creates a complete bipartite graph with N1 (N2) in the first (second) set. The recognized parameters are N1, N2, graph_maker, and any others will be passed onto Graph's constructor. If N1 or N2 is not given, they default to 0. If graph_maker is specified, it will be called to create the Graph class (for example if you have a subclass of Graph); otherwise, this defaults to create a Graph with the parameters specified.</p> <h2>AUTHOR</h2>
<p>Matt Spear, &quot;&lt;batman900+cpan at gmail.com&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-graph-maker-completebipartite at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Graph-Maker&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008 Matt Spear, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
