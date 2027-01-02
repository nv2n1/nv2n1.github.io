---
title: "Graph::Easy::Node::Cell(3)"
name: "graph-easy-node-cell"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-easy-node-cell/"
description: "Graph::Easy::Node::Cell – An empty filler cell"
---

<p>Graph::Easy::Node::Cell – An empty filler cell</p> <h2>SYNOPSIS</h2>
<pre><code>        use Graph::Easy;
        use Graph::Easy::Edge;
        my $graph = Graph::Easy-&gt;new();
        my $node = $graph-&gt;add_node('A');
        my $path = Graph::Easy::Node::Cell-&gt;new(
          graph =&gt; $graph, node =&gt; $node,
        );
        ...
        print $graph-&gt;as_ascii();</code></pre><h2>DESCRIPTION</h2>
<p>A &quot;Graph::Easy::Node::Cell&quot; is used to reserve a cell in the grid for nodes that occupy more than one cell.</p>
<p>You should not need to use this class directly.</p> <h2>METHODS</h2> <h3><b>error()</b></h3>
<pre>        $last_error = $cell-&gt;error();
        $cvt-&gt;error($error);                    # set new messages
        $cvt-&gt;error('');                        # clear error
</pre>
<p>Returns the last error message, or '' for no error.</p> <h3><b>node()</b></h3>
<pre>        my $node = $cell-&gt;node();
</pre>
<p>Returns the node this filler cell belongs to.</p> <h2>SEE ALSO</h2>
<p>Graph::Easy.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2004 - 2005 by Tels &lt;http://bloodgate.com&gt;.</p>
<p>See the LICENSE file for more details.</p>
