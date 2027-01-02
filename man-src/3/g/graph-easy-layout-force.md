---
title: "Graph::Easy::Layout::Force(3)"
name: "graph-easy-layout-force"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-easy-layout-force/"
description: "Graph::Easy::Layout::Force – Force-based layouter for Graph::Easy"
---

<p>Graph::Easy::Layout::Force – Force-based layouter for Graph::Easy</p> <h2>SYNOPSIS</h2>
<pre><code>        use Graph::Easy;
        my $graph = Graph::Easy-&gt;new();
        $graph-&gt;add_edge ('Bonn', 'Berlin');
        $graph-&gt;add_edge ('Bonn', 'Ulm');
        $graph-&gt;add_edge ('Ulm', 'Berlin');
        $graph-&gt;layout( type =&gt; 'force' );
        print $graph-&gt;as_ascii( );
        # prints:
        #   +------------------------+
        #   |                        v
        # +------+     +-----+     +--------+
        # | Bonn | --&gt; | Ulm | --&gt; | Berlin |
        # +------+     +-----+     +--------+</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Graph::Easy::Layout::Force&quot; contains routines that calculate a force-based layout for a graph.</p>
<p>Nodes repell each other, while edges connecting them draw them together.</p>
<p>The layouter calculates the forces on each node, then moves them around according to these forces until things have settled down.</p>
<p>Used automatically by Graph::Easy.</p> <h2>EXPORT</h2>
<p>Exports nothing.</p> <h2>SEE ALSO</h2>
<p>Graph::Easy.</p> <h2>METHODS</h2>
<p>This module injects the following methods into Graph::Easy:</p> <h3><b>_layout_force()</b></h3>
<p>Calculates the node position with a force-based method.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2004 - 2007 by Tels &lt;http://bloodgate.com&gt;.</p>
<p>See the LICENSE file for information.</p>
