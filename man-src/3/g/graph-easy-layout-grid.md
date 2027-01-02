---
title: "Graph::Easy::Layout::Grid(3)"
name: "graph-easy-layout-grid"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-easy-layout-grid/"
description: "Graph::Easy::Layout::Grid – Grid management and size calculation"
---

<p>Graph::Easy::Layout::Grid – Grid management and size calculation</p> <h2>SYNOPSIS</h2>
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
<p>&quot;Graph::Easy::Layout::Grid&quot; contains routines that calculate cell sizes on the grid, which is necessary for ASCII, boxart and SVG output.</p>
<p>Used automatically by Graph::Easy.</p> <h2>EXPORT</h2>
<p>Exports nothing.</p> <h2>SEE ALSO</h2>
<p>Graph::Easy.</p> <h2>METHODS</h2>
<p>This module injects the following methods into Graph::Easy:</p> <h3><b>_prepare_layout()</b></h3>
<pre>        my ($rows,$cols,$max_x,$max_y, \@V) = $graph-&gt;_prepare_layout();
</pre>
<p>Returns two hashes ($rows and $cols), containing the columns and rows of the layout with their nec. sizes (in chars) plus the maximum framebuffer size nec. for this layout. Also returns reference of a list of all cells to be rendered.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2004 - 2006 by Tels &lt;http://bloodgate.com&gt;.</p>
<p>See the LICENSE file for information.</p>
