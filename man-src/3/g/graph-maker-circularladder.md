---
title: "Graph::Maker::CircularLadder(3)"
name: "graph-maker-circularladder"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-maker-circularladder/"
description: "Graph::Maker::CircularLadder – Create a circular ladder"
---

<p>Graph::Maker::CircularLadder – Create a circular ladder</p> <h2>VERSION</h2>
<p>Version 0.01</p> <h2>SYNOPSIS</h2>
<p>Creates the circular ladder with the specified number of rungs. The circular ladder is a ladder graph in which the first rung and last rung are neighbors.</p><pre><code>        use strict;
        use warnings;
        use Graph;
        use Graph::Maker;
        use Graph::Maker::CircularLadder;
        my $g = new Graph::Maker('circular_ladder', rungs =&gt; 4, undirected =&gt; 1);
        # work with the graph</code></pre><h2>FUNCTIONS</h2> <h3>new %params</h3>
<p>Creates a circular ladder graph with the specified number of rungs. The recognized parameters are rungs, and graph_maker. Any others are passed onto Graph's constructor. If rungs is not given, it is assumed to be 0. If graph_maker is specified it will be called to create the Graph class as desired (for example if you have a subclass of Graph); otherwise, this defaults to create a Graph with the parameters specified.</p> <h2>AUTHOR</h2>
<p>Matt Spear, &quot;&lt;batman900+cpan at gmail.com&gt;&quot;</p> <h2>BUGS</h2>
<p>None at the moment...</p>
<p>Please report any bugs or feature requests to &quot;bug-graph-maker-circularladder at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Graph-Maker&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008 Matt Spear, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
