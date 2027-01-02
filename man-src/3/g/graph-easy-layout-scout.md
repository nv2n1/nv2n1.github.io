---
title: "Graph::Easy::Layout::Scout(3)"
name: "graph-easy-layout-scout"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-easy-layout-scout/"
description: "Graph::Easy::Layout::Scout – Find paths in a Manhattan-style grid"
---

<p>Graph::Easy::Layout::Scout – Find paths in a Manhattan-style grid</p> <h2>SYNOPSIS</h2>
<pre><code>        use Graph::Easy;
        my $graph = Graph::Easy-&gt;new();
        my $bonn = Graph::Easy::Node-&gt;new(
                name =&gt; 'Bonn',
        );
        my $berlin = Graph::Easy::Node-&gt;new(
                name =&gt; 'Berlin',
        );
        $graph-&gt;add_edge ($bonn, $berlin);
        $graph-&gt;layout();
        print $graph-&gt;as_ascii( );
        # prints:
        # +------+     +--------+
        # | Bonn | --&gt; | Berlin |
        # +------+     +--------+</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Graph::Easy::Layout::Scout&quot; contains just the actual pathfinding code for Graph::Easy. It should not be used directly.</p> <h2>EXPORT</h2>
<p>Exports nothing.</p> <h2>METHODS</h2>
<p>This package inserts a few methods into &quot;Graph::Easy&quot; and &quot;Graph::Easy::Node&quot; to enable path-finding for graphs. It should not be used directly.</p> <h2>SEE ALSO</h2>
<p>Graph::Easy.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2004 - 2007 by Tels &lt;http://bloodgate.com&gt;.</p>
<p>See the LICENSE file for information.</p>
