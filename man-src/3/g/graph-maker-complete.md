---
title: "Graph::Maker::Complete(3)"
name: "graph-maker-complete"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-maker-complete/"
description: "Graph::Maker::Complete – Create complete (fully-connected) graphs"
---

<p>Graph::Maker::Complete – Create complete (fully-connected) graphs</p> <h2>VERSION</h2>
<p>Version 0.01</p> <h2>SYNOPSIS</h2>
<p>Creates the complete graph with the number of nodes. A complete graph has edges between every pair of nodes. If the graph is directed then edges are added in both directions to create an undirected graph.</p><pre><code>        use strict;
        use warnings;
        use Graph;
        use Graph::Maker;
        use Graph::Maker::Complete;
        my $g = new Graph::Maker('complete', N =&gt; 4, undirected =&gt; 1);
        # work with the graph</code></pre><h2>FUNCTIONS</h2> <h3>new %params</h3>
<p>Creates the complete graph with the specified number of nodes (N). The recognized parameters are N, and graph_maker any others are passed onto Graph's constructor. If N is not given it defaults to 0. If graph_maker is specified it will be called to create the Graph class as desired (for example if you have a subclass of Graph), this defaults to create a Graph with the parameters specified.</p> <h2>AUTHOR</h2>
<p>Matt Spear, &quot;&lt;batman900+cpan at gmail.com&gt;&quot;</p> <h2>BUGS</h2>
<p>None at the moment...</p>
<p>Please report any bugs or feature requests to &quot;bug-graph-maker-complete at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Graph-Maker&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008 Matt Spear, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
