---
title: "Graph::UnionFind(3)"
name: "graph-unionfind"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-unionfind/"
description: "Graph::UnionFind – union-find data structures"
---

<p>Graph::UnionFind – union-find data structures</p> <h2>SYNOPSIS</h2>
<pre><code>    use Graph::UnionFind;
    my $uf = Graph::UnionFind-&gt;new;
    # Add the vertices to the data structure.
    $uf-&gt;add($u);
    $uf-&gt;add($v);
    # Join the partitions of the vertices.
    $uf-&gt;union( $u, $v );
    # Find the partitions the vertices belong to
    # in the union-find data structure.  If they
    # are equal, they are in the same partition.
    # If the vertex has not been seen,
    # undef is returned.
    my $pu = $uf-&gt;find( $u );
    my $pv = $uf-&gt;find( $v );
    $uf-&gt;same($u, $v) # Equal to $pu eq $pv. 
    # Has the union-find seen this vertex?
    $uf-&gt;has( $v )</code></pre><h2>DESCRIPTION</h2>
<p><i>Union-find</i> is a special data structure that can be used to track the partitioning of a set into subsets (a problem also known as <i>disjoint sets</i>).</p>
<p>&quot;Graph::UnionFind&quot; is used for &quot;connected_components&quot; in Graph, &quot;connected_component&quot; in Graph, and &quot;same_connected_components&quot; in Graph if you specify a true &quot;unionfind&quot; parameter when you create an undirected graph.</p>
<p>Union-find is one way: you cannot (easily) 'ununion' vertices once you have 'unioned' them. This is why Graph throws an exception if you try to delete edges from a union-find graph.</p> <h3>API</h3>
<dl> 
<dt>add</dt> 
<dd> <pre>    $uf-&gt;add(@v)
    </pre> <p>Add the vertices to the union-find.</p> </dd> 
<dt>union</dt> 
<dd> <pre>    $uf-&gt;union([$u, $v], [$w, $x], ...)
    </pre> <p>Add the edge u-v to the union-find. Also implicitly adds the vertices.</p> </dd> 
<dt>find</dt> 
<dd> <pre>    @partitions = $uf-&gt;find(@v)
    </pre> <p>For each given vertex, return the union-find partition it belongs to, or &quot;undef&quot; if it has not been added.</p> </dd> 
<dt>new</dt> 
<dd> <pre>    $uf = Graph::UnionFind-&gt;new()
    </pre> <p>The constructor.</p> </dd> 
<dt>same</dt> 
<dd> <pre>    $uf-&gt;same($u, $v)
    </pre> <p>Return true of the vertices belong to the same union-find partition the vertex v belongs to, false otherwise.</p> </dd>
</dl> <h2>AUTHOR AND COPYRIGHT</h2>
<p>Jarkko Hietaniemi <i>jhi@iki.fi</i></p> <h2>LICENSE</h2>
<p>This module is licensed under the same terms as Perl itself.</p>
