---
title: "Graph::TransitiveClosure::Matrix(3)"
name: "graph-transitiveclosure-matrix"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-transitiveclosure-matrix/"
description: "Graph::TransitiveClosure::Matrix – create and query transitive closure of graph"
---

<p>Graph::TransitiveClosure::Matrix – create and query transitive closure of graph</p> <h2>SYNOPSIS</h2>
<pre><code>    use Graph::TransitiveClosure::Matrix;
    use Graph::Directed; # or Undirected
    my $g  = Graph::Directed-&gt;new;
    $g-&gt;add_...(); # build $g
    # Compute the transitive closure matrix.
    my $tcm = Graph::TransitiveClosure::Matrix-&gt;new($g);
    # Being reflexive is the default,
    # meaning that null transitions are included.
    my $tcm = Graph::TransitiveClosure::Matrix-&gt;new($g, reflexive =&gt; 1);
    $tcm-&gt;is_reachable($u, $v)
    # is_reachable(u, v) is always reflexive.
    $tcm-&gt;is_reachable($u, $v)
    # The reflexivity of is_transitive(u, v) depends on the reflexivity
    # of the transitive closure.
    $tcg-&gt;is_transitive($u, $v)
    my $tcm = Graph::TransitiveClosure::Matrix-&gt;new($g, path_length =&gt; 1);
    my $n = $tcm-&gt;path_length($u, $v)
    my $tcm = Graph::TransitiveClosure::Matrix-&gt;new($g, path_vertices =&gt; 1);
    my @v = $tcm-&gt;path_vertices($u, $v)
    my $tcm =
        Graph::TransitiveClosure::Matrix-&gt;new($g,
                                              attribute_name =&gt; 'length');
    my $n = $tcm-&gt;path_length($u, $v)
    my @v = $tcm-&gt;vertices</code></pre><h2>DESCRIPTION</h2>
<p>You can use &quot;Graph::TransitiveClosure::Matrix&quot; to compute the transitive closure matrix of a graph and optionally also the minimum paths (lengths and vertices) between vertices, and after that query the transitiveness between vertices by using the is_reachable() and is_transitive() methods, and the paths by using the path_length() and path_vertices() methods.</p>
<p>If you modify the graph after computing its transitive closure, the transitive closure and minimum paths may become invalid.</p> <h2>Methods</h2> <h3>Class Methods</h3>
<dl> 
<dt>new($g)</dt> 
<dd>Construct the transitive closure matrix of the graph $g.</dd> 
<dt>new($g, options)</dt> 
<dd>Construct the transitive closure matrix of the graph $g with options as a hash. The known options are</dd>
</dl> <dl> 
<dt>&quot;attribute_name&quot; =&gt; <i>attribute_name</i></dt> 
<dd>By default the edge attribute used for distance is &quot;weight&quot;. You can change that by giving another attribute name with the &quot;attribute_name&quot; attribute to the <b>new()</b> constructor.</dd> 
<dt>reflexive =&gt; boolean</dt> 
<dd>By default the transitive closure matrix is not reflexive: that is, the adjacency matrix has zeroes on the diagonal. To have ones on the diagonal, use true for the &quot;reflexive&quot; option.</dd> 
<dt>path =&gt; boolean</dt> 
<dd>If set true, sets &quot;path_length&quot; and &quot;path_vertices&quot;. If either of those are true (and &quot;path_vertices&quot; is by default), then both are calculated.</dd> 
<dt>path_length =&gt; boolean</dt> 
<dd>By default &quot;false&quot;, but see above as overridden by default &quot;path_vertices&quot; being true. If calculated, they can be retrieved using the <b>path_length()</b> method.</dd> 
<dt>path_vertices =&gt; boolean</dt> 
<dd>By default the paths are computed, with the boolean transitivity, they can be retrieved using the <b>path_vertices()</b> method.</dd> 
<dt>path_count =&gt; boolean</dt> 
<dd>As an alternative to setting &quot;path_length&quot;, if this is true then the matrix will store the quantity of paths between the two vertices. This is still retrieved using the <b>path_length()</b> method. The path vertices will not be available. You should probably only use this on a DAG, and not with &quot;reflexive&quot;.</dd>
</dl>  <h3>Object Methods</h3>
<dl> 
<dt>is_reachable($u, $v)</dt> 
<dd>Return true if the vertex $v is reachable from the vertex $u, or false if not.</dd> 
<dt>path_length($u, $v)</dt> 
<dd>Return the minimum path length from the vertex $u to the vertex $v, or undef if there is no such path.</dd> 
<dt>path_vertices($u, $v)</dt> 
<dd>Return the minimum path (as a list of vertices) from the vertex $u to the vertex $v, or an empty list if there is no such path, OR also return an empty list if $u equals $v.</dd> 
<dt>has_vertices($u, $v, ...)</dt> 
<dd>Return true if the transitive closure matrix has all the listed vertices, false if not.</dd> 
<dt>is_transitive($u, $v)</dt> 
<dd>Return true if the vertex $v is transitively reachable from the vertex $u, false if not.</dd> 
<dt>vertices</dt> 
<dd>Return the list of vertices in the transitive closure matrix.</dd> 
<dt>path_successor($u, $v)</dt> 
<dd>Return the successor of vertex $u in the transitive closure path towards vertex $v.</dd> 
<dt>all_paths($u, $v)</dt> 
<dd>Return list of array-refs with all the paths from $u to $v. Will ignore self-loops.</dd>
</dl> <h2>RETURN VALUES</h2>
<p>For <b>path_length()</b> the return value will be the sum of the appropriate attributes on the edges of the path, &quot;weight&quot; by default. If no attribute has been set, one (1) will be assumed.</p>
<p>If you try to ask about vertices not in the graph, undefs and empty lists will be returned.</p> <h2>ALGORITHM</h2>
<p>The transitive closure algorithm used is Warshall and Floyd-Warshall for the minimum paths, which is O(V**3) in time, and the returned matrices are O(V**2) in space.</p> <h2>SEE ALSO</h2>
<p>Graph::AdjacencyMatrix</p> <h2>AUTHOR AND COPYRIGHT</h2>
<p>Jarkko Hietaniemi <i>jhi@iki.fi</i></p> <h2>LICENSE</h2>
<p>This module is licensed under the same terms as Perl itself.</p>
