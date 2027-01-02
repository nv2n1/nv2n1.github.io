---
title: "Graph::Maker::Utils(3)"
name: "graph-maker-utils"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-maker-utils/"
description: "Graph::Maker::Utils – Small routines that Graph::Maker::* uses."
---

<p>Graph::Maker::Utils – Small routines that Graph::Maker::* uses.</p> <h2>VERSION</h2>
<p>Version 0.02</p> <h2>SYNOPSIS</h2>
<p>Some utility functions for Graphs.</p><pre><code>        use strict;
        use warnings;
        use Graph::Maker;
        use Graph::Maker::Linear;
        use Graph::Maker::Utils qw/is_valid_degree_seq cartesian_product/;
        my @seq = (2, 1, 1);
        my $bool = is_valid_degree_seq(@seq); # returns true
        my @se2 = (2, 1, 1, 1)
        my $boo2 = is_valid_degree_seq(@se2); # returns false
        my $g1 = new Graph::Maker('linear', N =&gt; 10);
        my $g2 = new Graph::Maker('linear', N =&gt; 10);
        my $g = cartesian_product($g1, $g2); # returns the 2-dimensional plane</code></pre><h2>EXPORT</h2>
<p>Nothing by default, specify any set of functions, or :all to import everything.</p> <h2>FUNCTIONS</h2> <h3>cartesian_product $g, $h</h3>
<p>Creates a new graph that is the cartesian product of $g and $h. For example, the cartesian product of two linear graphs is a grid graph.</p> <h3>is_valid_degree_seq @seq</h3>
<p>Tests if @seq is a valid degree sequence, that is if it can be used to generate a graph. This is mainly used in other Graph::Maker packages.</p> <h2>AUTHOR</h2>
<p>Matt Spear, &quot;&lt;batman900+cpan at gmail.com&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-graph-maker-smallworldws at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Graph-Maker&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>This package owes a lot to NetworkX.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008 Matt Spear, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
