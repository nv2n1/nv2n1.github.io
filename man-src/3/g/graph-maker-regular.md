---
title: "Graph::Maker::Regular(3)"
name: "graph-maker-regular"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-maker-regular/"
description: "Graph::Maker::Regular – Creates a k-regular graph."
---

<p>Graph::Maker::Regular – Creates a k-regular graph.</p> <h2>VERSION</h2>
<p>Version 0.01</p> <h2>SYNOPSIS</h2>
<p>Creates a regular graph with the number of nodes and the specified degree. A regular graph has every node connected to exactly K other nodes. If the graph is directed then edges are added in both directions to create an undirected graph.</p><pre><code>        use strict;
        use warnings;
        use Graph;
        use Graph::Maker;
        use Graph::Maker::Regular;
        my $g = new Graph::Maker('regular', N =&gt; 10, K =&gt; 2, undirected =&gt; 1);
        # work with the graph</code></pre><h2>FUNCTIONS</h2> <h3>new %params</h3>
<p>Creates a k-regular graph with the number of nodes. The recognized parameters are graph_maker, N, and K any others are passed onto Graph's constructor. If N is not given it defaults to 0. If K is not given it defaults to 0. N*K must be even. If graph_maker is specified and is it will be called to create the Graph class as desired (for example if you have a subclass of Graph). Will croak with the message &quot;Could not form the requested graph...&quot; if it is unable to create the requested graph.</p> <h2>AUTHOR</h2>
<p>Matt Spear, &quot;&lt;batman900+cpan at gmail.com&gt;&quot;</p> <h2>BUGS</h2>
<p>None at the moment...</p>
<p>Please report any bugs or feature requests to &quot;bug-graph-maker-regular at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Graph-Maker&gt;. If graph_maker is specified it will be called to create the Graph class as desired (for example if you have a subclass of Graph), this defaults to create a Graph with the parameters specified.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>This package owes a lot to NetworkX.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008 Matt Spear, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
