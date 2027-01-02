---
title: "Graph::Maker::Degree(3)"
name: "graph-maker-degree"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-maker-degree/"
description: "Graph::Maker::Degree – Creates a graph from a degree distribution."
---

<p>Graph::Maker::Degree – Creates a graph from a degree distribution.</p> <h2>VERSION</h2>
<p>Version 0.01</p> <h2>SYNOPSIS</h2>
<p>Creates a graph with the given degree distribution. If the graph is directed, then edges sare added in both directions to create an undirected graph.</p><pre><code>        use strict;
        use warnings;
        use Graph;
        use Graph::Maker;
        use Graph::Maker::Degree;
        my (@a, @b);
        @a = (2,1,1);
        $g = new Graph::Maker('degree', N =&gt; 5, seq =&gt; [@a], undirected =&gt; 1);
        @a = (2,3,1,1,1);
        $g = new Graph::Maker('degree', seq =&gt; [@a], strict =&gt; 1, undirected =&gt; 1);
        ok(&amp;checkgraph());
        # a 3-regular graph
        @a = (3,3,3,3,3,3,3,3,3,3,3,3);
        $g = new Graph::Maker('degree', seq =&gt; [@a], strict =&gt; 1, undirected =&gt; 1);
        # This will croak.
        eval {
        @a = (2,2);
        $g = new Graph::Maker('degree', N =&gt; 5, seq =&gt; [@a], undirected =&gt; 1);
        };
        warn $@;
        # work with the graph</code></pre><h2>FUNCTIONS</h2> <h3>new %params</h3>
<p>Creates a graph with the given degree distribution (seq) with N nodes. The recognized parameters are graph_maker, N and seq, and any others that are passed onto Graph's constructor. If N is not given, it is assumed to be the length of seq. If N is greater than seq, then the remaining values are assumed to be zero. If strict is set, then uses a deterministic algorithm to ensure (if possible) the correct degree distribution; otherwise it is not guaranteed that it will have the exact distribution specified. If graph_maker is specified, it will be called to create the Graph class (for example if you have a subclass of Graph). Will croak if strict is turned on and it is unable to create a graph with the given degree sequences with either the message <i>&quot;Could not build a graph with the requested sequences (seq1), (seq2)&quot;</i> or <i>&quot;seq must be an array reference and be a valid degree sequence&quot;</i>.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-graph-maker-smallworldws at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Graph-Maker&gt;. If graph_maker is specified it will be called to create the Graph class as desired (for example if you have a subclass of Graph), this defaults to create a Graph with the parameters specified.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>This package owes a lot to NetworkX.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008 Matt Spear, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
