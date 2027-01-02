---
title: "Graph::Maker(3)"
name: "graph-maker"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-maker/"
description: "Graph::Maker – Create many types of graphs"
---

<p>Graph::Maker – Create many types of graphs</p> <h2>VERSION</h2>
<p>Version 0.02</p> <h2>SYNOPSIS</h2>
<p>Base class for Graph::Maker::*. Subclasses extend this class and override the init method. The init method is passed the class and the parameters. This uses Class::Factory.</p><pre><code>        use strict;
        use warnings;
        use Graph;
        use Graph::Maker;
        use Graph::Maker::Linear; # or import qw/Graph::Maker/;
        my $g = new Graph::Maker('linear', N =&gt; 10);
        # work with the graph</code></pre><h2>SUBCLASSING</h2>
<p>The simplest example is the linear graph, nodes i is connected to node i+1. The implimentation can simply be:</p>

<pre>        package Graph::Maker::Linear;
        use strict;
        use warnings;
        use Carp;
        use base qw/Graph::Maker/;
        use Graph;
        sub init
        {
                my ($self, %params) = @_;
                my $N = delete($params{N});
                my $g = new Graph(%params);
                $g-&gt;add_path(1..$N);
                return $g;
        }
        Graph::Maker-&gt;add_factory_type( 'linear' =&gt; __PACKAGE__ );
        1;
</pre>
<p>A real implimentation should check that N is defined and is valid (the one provided in this package does). It is that simple.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Class::Factory</dt> 
 
<dt>Graph</dt> 

</dl> <h2>AUTHOR</h2>
<p>Matt Spear, &quot;&lt;batman900+cpan at gmail.com&gt;&quot;</p> <h2>BUGS</h2>
<p>None at the moment...</p>
<p>Please report any bugs or feature requests to &quot;bug-graph-maker at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Graph-Maker&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>This package owes a lot to NetworkX &lt;http://networkx.lanl.gov/&gt;, this is something I think is really needed to extend the great Graph module.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008 Matt Spear, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
