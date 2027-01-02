---
title: "Graph::Easy::Layout(3)"
name: "graph-easy-layout"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-easy-layout/"
description: "Graph::Easy::Layout – Layout the graph from Graph::Easy"
---

<p>Graph::Easy::Layout – Layout the graph from Graph::Easy</p> <h2>SYNOPSIS</h2>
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
<p>&quot;Graph::Easy::Layout&quot; contains just the actual layout code for Graph::Easy.</p> <h2>METHODS</h2>
<p>&quot;Graph::Easy::Layout&quot; injects the following methods into the &quot;Graph::Easy&quot; namespace:</p> <h3><b>layout()</b></h3>
<pre>        $graph-&gt;layout();
</pre>
<p>Layout the actual graph.</p> <h3><b>_assign_ranks()</b></h3>
<pre>        $graph-&gt;_assign_ranks();
</pre>
<p>Used by &quot;layout()&quot; to assign each node a rank, so they can be sorted and grouped on these.</p> <h3>_optimize_layout</h3>
<p>Used by &quot;layout()&quot; to optimize the layout as a last step.</p> <h2>EXPORT</h2>
<p>Exports nothing.</p> <h2>SEE ALSO</h2>
<p>Graph::Easy.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2004 - 2008 by Tels &lt;http://bloodgate.com&gt;</p>
<p>See the LICENSE file for information.</p>
