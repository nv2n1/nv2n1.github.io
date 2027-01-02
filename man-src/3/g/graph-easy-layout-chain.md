---
title: "Graph::Easy::Layout::Chain(3)"
name: "graph-easy-layout-chain"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-easy-layout-chain/"
description: "Graph::Easy::Layout::Chain – Chain of nodes for layouter"
---

<p>Graph::Easy::Layout::Chain – Chain of nodes for layouter</p> <h2>SYNOPSIS</h2>
<pre><code>        # used internally, do not use directly
        use Graph::Easy;
        use Graph::Easy::Layout::Chain;
        my $graph = Graph::Easy-&gt;new( );
        my ($node, $node2) = $graph-&gt;add_edge( 'A', 'B' );
        my $chain = Graph::Easy::Layout::Chain-&gt;new(
                start =&gt; $node,
                graph =&gt; $graph, );
        $chain-&gt;add_node( $node2 );</code></pre><h2>DESCRIPTION</h2>
<p>A &quot;Graph::Easy::Layout::Chain&quot; object represents a chain of nodes for the layouter.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<pre>        my $chain = Graph::Easy::Layout::Chain-&gt;new( start =&gt; $node );
</pre>
<p>Create a new chain and set its starting node to $node.</p> <h3><b>length()</b></h3>
<pre>        my $len = $chain-&gt;length();
</pre>
<p>Return the length of the chain, in nodes.</p>

<pre>        my $len = $chain-&gt;length( $node );
</pre>
<p>Given an optional $node as argument, returns the length from that node onwards. For the chain with the three nodes A, B and C would return 3, 2, and 1 for A, B and C, respectively.</p>
<p>Returns 0 if the passed node is not part of this chain.</p> <h3><b>nodes()</b></h3>
<pre>        my @nodes = $chain-&gt;nodes();
</pre>
<p>Return all the node objects in the chain as list, in order.</p> <h3><b>add_node()</b></h3>
<pre>        $chain-&gt;add_node( $node );
</pre>
<p>Add $node to the end of the chain.</p> <h3><b>start()</b></h3>
<pre>        my $node = $chain-&gt;start();
</pre>
<p>Return first node in the chain.</p> <h3><b>end()</b></h3>
<pre>        my $node = $chain-&gt;end();
</pre>
<p>Return last node in the chain.</p> <h3><b>layout()</b></h3>
<pre>        my $todo = $chain-&gt;layout();
</pre>
<p>Return an action stack as array ref, containing the nec. actions to layout the chain (nodes, plus interlinks in the chain).</p>
<p>Will recursively traverse all chains linked to this chain.</p> <h3><b>merge()</b></h3>
<pre>        my $chain-&gt;merge ( $other_chain );
        my $chain-&gt;merge ( $other_chain, $where );
</pre>
<p>Merge the other chain into ourselves, adding its nodes at our end. The other chain is emptied and must be deleted by the caller.</p>
<p>If $where is defined and a member of $other_chain, absorb only the nodes from $where onwards, instead of all of them.</p> <h3><b>error()</b></h3>
<pre>        $last_error = $node-&gt;error();
        $node-&gt;error($error);                   # set new messages
        $node-&gt;error('');                       # clear error
</pre>
<p>Returns the last error message, or '' for no error.</p> <h3><b>dump()</b></h3>
<pre>        $chain-&gt;dump();
</pre>
<p>Dump the chain to STDERR, to aid debugging.</p> <h2>EXPORT</h2>
<p>None by default.</p> <h2>SEE ALSO</h2>
<p>Graph::Easy, Graph::Easy::Layout.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2004 - 2006 by Tels &lt;http://bloodgate.com&gt;.</p>
<p>See the LICENSE file for more details.</p>
