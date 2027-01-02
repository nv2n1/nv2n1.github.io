---
title: "Graph::Maker::Barbell(3)"
name: "graph-maker-barbell"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-maker-barbell/"
description: "Graph::Maker::Barbell – Create barbell graphs"
---

<p>Graph::Maker::Barbell – Create barbell graphs</p> <h2>VERSION</h2>
<p>Version 0.01</p> <h2>SYNOPSIS</h2>
<p>Creates the barbell graph with N1 nodes on the left, N1 nodes on the right and N2 nodes in the center bar. A barbell graph is one in which there are two fully-connected components of size N1 connected by a single bridge of N2 nodes. If the graph is directed, then edges are added in both directions to create an undirected graph.</p><pre><code>        use strict;
        use warnings;
        use Graph;
        use Graph::Maker;
        use Graph::Maker::Barbell;
        my $g = new Graph::Maker('barbell', N1 =&gt; 4, N2 =&gt; 2);
        # work with the graph</code></pre><h2>FUNCTIONS</h2> <h3>new %params</h3>
<p>Creates the barbell graph with N1 nodes on the left and right and N2 nodes in the center bar, The recognized parameters are graph_maker, N1 and N2 any others are passed onto Graph's constructor. If N1 is not given it defaults to 0. If N2 is not given it defaults to 0. If graph_maker is specified it will be called to create the Graph class as desired (for example if you have a subclass of Graph), this defaults to create a Graph with the parameters specified.</p> <h2>AUTHOR</h2>
<p>Matt Spear, &quot;&lt;batman900+cpan at gmail.com&gt;&quot;</p> <h2>BUGS</h2>
<p>None at the moment...</p>
<p>Please report any bugs or feature requests to &quot;bug-graph-maker-barbell at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Graph-Maker&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008 Matt Spear, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
