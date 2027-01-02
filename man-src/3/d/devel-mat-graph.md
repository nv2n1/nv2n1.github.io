---
title: "Devel::MAT::Graph(3)"
name: "devel-mat-graph"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-mat-graph/"
description: "\"Devel::MAT::Graph\" – a set of references between related SVs"
---

<p>&quot;Devel::MAT::Graph&quot; – a set of references between related SVs</p> <h2>DESCRIPTION</h2>
<p>Instances of this class represent an entire graph of references between related SVs, as a helper method for return values from various Devel::MAT methods, which might be used for some sort of screen layout or other analysis tasks.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $graph = Devel::MAT::Graph-&gt;new( $dumpfile );
</pre>
<p>Constructs a new &quot;Devel::MAT::Graph&quot; instance backed by the given dumpfile (which is only actually used to make the &quot;$node-&gt;sv&quot; method work).</p> <h2>MUTATION METHODS</h2> <h3>add_sv</h3>
<pre>   $graph-&gt;add_sv( $sv );
</pre>
<p>Makes the graph aware of the given Devel::MAT::SV. This is not strictly necessary before calling &quot;add_ref&quot; or &quot;add_root&quot;, but ensures that &quot;has_sv&quot; will return true immediately after it, and so can be used as a sentinel for recursion control.</p> <h3>add_ref</h3>
<pre>   $graph-&gt;add_ref( $from_sv, $to_sv, $desc );
</pre>
<p>Adds an edge to the graph, from and to the given SVs, with the given description.</p> <h3>add_root</h3>
<pre>   $graph-&gt;add_root( $from_sv, $desc );
</pre>
<p>Adds a root edge to the graph, at the given SV with the given description.</p> <h2>QUERY METHODS</h2> <h3>has_sv</h3>
<pre>   $bool = $graph-&gt;has_sv( $sv );
</pre>
<p>Returns true if the graph has edges or roots for the given SV, or it has at least been given to &quot;add_sv&quot;.</p> <h3>get_sv_node</h3>
<pre>   $node = $graph-&gt;get_sv_node( $sv );
</pre>
<p>Returns a &quot;Node&quot; object for the given SV.</p> <h3>get_root_nodes</h3>
<pre>   @desc_nodes = $graph-&gt;get_root_nodes;
</pre>
<p>Returns an even-sized list of pairs, containing root descriptions and the nodes having those roots, in no particular order.</p> <h2>NODE OBJECTS</h2>
<p>The values returned by &quot;get_sv_node&quot; respond to the following methods:</p> <h3>graph</h3>
<pre>   $graph = $node-&gt;graph;
</pre>
<p>Returns the containing &quot;Devel::MAT::Graph&quot; instance.</p> <h3>addr</h3>
<pre>   $addr = $node-&gt;addr;
</pre>
<p>Returns the address of the SV represented by this node.</p> <h3>sv</h3>
<pre>   $sv = $node-&gt;sv;
</pre>
<p>Returns the SV object itself, as taken from the dumpfile instance.</p> <h3>roots</h3>
<pre>   @roots = $node-&gt;roots;
</pre>
<p>Returns any root descriptions given (by calls to &quot;$graph-&gt;add_root&quot; for the SV at this node.</p>

<pre>   $graph-&gt;add_root( $sv, $desc );
   ( $desc, ... ) = $graph-&gt;get_sv_node( $sv )-&gt;roots;
</pre> <h3>edges_out</h3>
<pre>   @edges = $node-&gt;edges_out;
</pre>
<p>Returns an even-sized list of any edge descriptions and more &quot;Node&quot; objects given as references (by calls to &quot;$graph-&gt;add_ref&quot;) from the SV at this node.</p>

<pre>   $graph-&gt;add_ref( $from_sv, $to_sv, $desc );
   ( $desc, $to_edge, ... ) = $graph-&gt;get_sv_node( $from_sv )-&gt;edges_out;
</pre> <h3>edges_out (scalar)</h3>
<pre>   $n_edges = $node-&gt;edges_out;
</pre>
<p>In scalar context, returns the <i>number of edges</i> that exist; i.e. half the size of the pairlist that would be returned in list context.</p> <h3>edges_in</h3>
<pre>   @edges = $node-&gt;edges_in;
</pre>
<p>Similar to &quot;edges_out&quot;, but returns edges in the opposite direction; i.e. edges of references to this node.</p>

<pre>   $graph-&gt;add_ref( $from_sv, $to_sv, $desc );
   ( $desc, $from_edge, ... ) = $graph-&gt;get_sv_node( $to_sv )-&gt;edges_in;
</pre> <h3>edges_in (scalar)</h3>
<pre>   $n_edges = $node-&gt;edges_out;
</pre>
<p>In scalar context, returns the <i>number of edges</i> that exist; i.e. half the size of the pairlist that would be returned in list context.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
