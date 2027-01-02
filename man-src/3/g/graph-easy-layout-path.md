---
title: "Graph::Easy::Layout::Path(3)"
name: "graph-easy-layout-path"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-easy-layout-path/"
description: "Graph::Easy::Layout::Path – Path management for Manhattan-style grids"
---

<p>Graph::Easy::Layout::Path – Path management for Manhattan-style grids</p> <h2>SYNOPSIS</h2>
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
<p>&quot;Graph::Easy::Layout::Scout&quot; contains just the actual path-managing code for Graph::Easy, e.g. to create/destroy/maintain paths, node placement etc.</p> <h2>EXPORT</h2>
<p>Exports nothing.</p> <h2>SEE ALSO</h2>
<p>Graph::Easy.</p> <h2>METHODS into Graph::Easy</h2>
<p>This module injects the following methods into &quot;Graph::Easy&quot;:</p> <h3><b>_path_is_clear()</b></h3>
<pre>        $graph-&gt;_path_is_clear($path);
</pre>
<p>For all points (x,y pairs) in the path, check that the cell is still free. $path points to a list x,y,type pairs as in &quot;[ [x,y,type], [x,y,type], ...]&quot;.</p> <h3><b>_create_cell()</b></h3>
<pre>        my $cell = $graph-&gt;($edge,$x,$y,$type);
</pre>
<p>Create a cell at &quot;$x,$y&quot; coordinates with type $type for the specified edge.</p> <h3><b>_path_is_clear()</b></h3>
<pre>        $graph-&gt;_path_is_clear();
</pre>
<p>For all points (x,y pairs) in the path, check that the cell is still free. $path points to a list of &quot;[ x,y,type, x,y,type, ...]&quot;.</p>
<p>Returns true when the path is clear, false otherwise.</p> <h3><b>_trace_path()</b></h3>
<pre>        my $path = my $graph-&gt;_trace_path($src,$dst,$edge);
</pre>
<p>Find a free way from source node/group to destination node/group for the specified edge. Both source and destination need to be placed beforehand.</p> <h2>METHODS in Graph::Easy::Node</h2>
<p>This module injects the following methods into &quot;Graph::Easy::Node&quot;:</p> <h3><b>_near_places()</b></h3>
<pre>        my $node-&gt;_near_places();
</pre>
<p>Take a node and return a list of possible placements around it and prune out already occupied cells. $d is the distance from the node border and defaults to two (for placements). Set it to one for adjacent cells.</p> <h3><b>_shuffle_dir()</b></h3>
<pre>        my $dirs = $node-&gt;_shuffle_dir( [ 0,1,2,3 ], $dir);
</pre>
<p>Take a ref to an array with four entries and shuffle them around according to $dir.</p> <h3><b>_shift()</b></h3>
<pre>        my $dir = $node-&gt;_shift($degrees);
</pre>
<p>Return a the &quot;flow()&quot; direction shifted by X degrees to $dir.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2004 - 2007 by Tels &lt;http://bloodgate.com&gt;.</p>
<p>See the LICENSE file for information.</p>
