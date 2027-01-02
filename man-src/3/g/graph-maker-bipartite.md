---
title: "Graph::Maker::Bipartite(3)"
name: "graph-maker-bipartite"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-maker-bipartite/"
description: "Graph::Maker::Bipartite – Creates a bipartite graph with a given distribution."
---

<p>Graph::Maker::Bipartite – Creates a bipartite graph with a given distribution.</p> <h2>VERSION</h2>
<p>Version 0.01</p> <h2>SYNOPSIS</h2>
<p>Creates a bipartite graph with the given distributions. A bipartite graph is one in which it can be decomposed into two unique sets with edges only between these sets. If the graph is directed then edges are added in both directions to create an undirected graph.</p><pre><code>        use strict;
        use warnings;
        use Graph;
        use Graph::Maker;
        use Graph::Maker::Bipartite;
        my (@a, @b);
        @a = (2); @b = (1,1);
        $g = new Graph::Maker('bipartite', N1 =&gt; 5, N2 =&gt; 4, seq1 =&gt; [@a], seq2 =&gt; [@b], undirected =&gt; 1);
        @a = (2,3,1,2,1); @b = (2,2,1,3,1);
        $g2 = new Graph::Maker('bipartite', seq1 =&gt; [@a], seq2 =&gt; [@b]);
        @a = (2,3,1,2,1); @b = (2,2,1,3,1);
        $g3 = new Graph::Maker('bipartite', seq1 =&gt; [@a], seq2 =&gt; [@b], strict =&gt; 1, undirected =&gt; 1);
        # This distribution cannot be satisfied and the resulting graph will be incorrect
        @a = (2); @b = (2);
        eval {
                $g = new Graph::Maker('bipartite', N1 =&gt; 5, N2 =&gt; 4, seq1 =&gt; [@a], seq2 =&gt; [@b], undirected =&gt; 1);
        };
        # $@ has a message informing the graph could not be constructed
        # work with the graph</code></pre><h2>FUNCTIONS</h2> <h3>new %params</h3>
<p>Creates a bipartite graph with the given distributions (seq1 and seq2 respectively) with sets of size N1 and N2 respectfully. The recognized parameters are graph_maker, N1, N2, seq1, and seq2. any others are passed onto Graph's constructor. If N1 is not given it is assumed to be the length of seq1, same for N2. If N1 (N2) is greater than seq1 (seq2) then the remaining values are assumed to be zero. If strict is set then uses a deterministic algorithm to ensure (if possible) the correct degree distribution, otherwise it is not guarenteed that it will have the exact distribution specified. If graph_maker is specified it will be called to create the Graph class as desired (for example if you have a subclass of Graph), this defaults to create a Graph with the parameters specified. Will croak if strict is turned on and it is unable to create a graph with the given degree sequences with the message &quot;Could not build a graph with the requested sequences (seq1), (seq2)&quot;.</p> <h2>AUTHOR</h2>
<p>Matt Spear, &quot;&lt;batman900+cpan at gmail.com&gt;&quot;</p> <h2>BUGS</h2>
<p>Quite possibly, but hopefully not.</p>
<p>Please report any bugs or feature requests to &quot;bug-graph-maker-randombipartite at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Graph-Maker&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008 Matt Spear, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
