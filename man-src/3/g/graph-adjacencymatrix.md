---
title: "Graph::AdjacencyMatrix(3)"
name: "graph-adjacencymatrix"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-adjacencymatrix/"
description: "Graph::AdjacencyMatrix – create and query the adjacency matrix of graph G"
---

<p>Graph::AdjacencyMatrix – create and query the adjacency matrix of graph G</p> <h2>SYNOPSIS</h2>
<pre><code>    use Graph::AdjacencyMatrix;
    use Graph::Directed; # or Undirected
    my $g  = Graph::Directed-&gt;new;
    $g-&gt;add_...(); # build $g
    my $am = Graph::AdjacencyMatrix-&gt;new($g);
    $am-&gt;is_adjacent($u, $v)
    my $am = Graph::AdjacencyMatrix-&gt;new($g, distance_matrix =&gt; 1);
    $am-&gt;distance($u, $v)
    my $am = Graph::AdjacencyMatrix-&gt;new($g, attribute_name =&gt; 'length');
    $am-&gt;distance($u, $v)
    my $am = Graph::AdjacencyMatrix-&gt;new($g, ...);
    my @V  = $am-&gt;vertices();
    $g = Graph-&gt;new(multiedged =&gt; 1);
    $g-&gt;add_...(); # build $g
    $am = Graph::AdjacencyMatrix-&gt;new($g, distance_matrix =&gt; 1);
    $am-&gt;distance($u, $v) # returns hash-ref of ID =&gt; distance</code></pre><h2>DESCRIPTION</h2>
<p>You can use &quot;Graph::AdjacencyMatrix&quot; to compute the adjacency matrix and optionally also the distance matrix of a graph, and after that query the adjacencyness between vertices by using the is_adjacent() method, or query the distance between vertices by using the distance() method.</p>
<p>By default the edge attribute used for distance is &quot;w&quot;, but you can change that in <b>new()</b>, see below.</p>
<p>If you modify the graph after creating the adjacency matrix of it, the adjacency matrix and the distance matrix may become invalid.</p> <h2>Methods</h2> <h3>Class Methods</h3>
<dl> 
<dt>new($g)</dt> 
<dd>Construct the adjacency matrix of the graph $g.</dd> 
<dt>new($g, options)</dt> 
<dd>Construct the adjacency matrix of the graph $g with options as a hash. The known options are</dd>
</dl> <dl> 
<dt>distance_matrix =&gt; boolean</dt> 
<dd>By default only the adjacency matrix is computed. To compute also the distance matrix, use the attribute &quot;distance_matrix&quot; with a true value to the <b>new()</b> constructor.</dd> 
<dt>attribute_name =&gt; attribute_name</dt> 
<dd>By default the edge attribute used for distance is &quot;w&quot;. You can change that by giving another attribute name with the &quot;attribute_name&quot; attribute to <b>new()</b> constructor. Using this attribute also implicitly causes the distance matrix to be computed.</dd>
</dl>  <h3>Object Methods</h3>
<dl> 
<dt>is_adjacent($u, $v)</dt> 
<dd>Return true if the vertex $v is adjacent to vertex $u, or false if not.</dd> 
<dt>distance($u, $v)</dt> 
<dd>Return the distance between the vertices $u and $v, or &quot;undef&quot; if the vertices are not adjacent. <p>If the underlying graph is multiedged, returns hash-ref of ID mapped to distance. If a given edge ID does not have the attribute defined, it will not be represented. If no edge IDs have the attribute, &quot;undef&quot; will be returned.</p> </dd> 
<dt>adjacency_matrix</dt> 
<dd>Return the adjacency matrix itself (a list of bitvector scalars).</dd> 
<dt>vertices</dt> 
<dd>Return the list of vertices (useful for indexing the adjacency matrix).</dd>
</dl> <h2>ALGORITHM</h2>
<p>The algorithm used to create the matrix is two nested loops, which is O(V**2) in time, and the returned matrices are O(V**2) in space.</p> <h2>SEE ALSO</h2>
<p>Graph::TransitiveClosure, Graph::BitMatrix</p> <h2>AUTHOR AND COPYRIGHT</h2>
<p>Jarkko Hietaniemi <i>jhi@iki.fi</i></p> <h2>LICENSE</h2>
<p>This module is licensed under the same terms as Perl itself.</p>
