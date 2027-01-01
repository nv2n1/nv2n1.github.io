---
title: "Graph::BitMatrix(3)"
name: "graph-bitmatrix"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-bitmatrix/"
description: "Graph::BitMatrix – create and manipulate a V x V bit matrix of graph G"
---

<p>Graph::BitMatrix – create and manipulate a V x V bit matrix of graph G</p> <h2>SYNOPSIS</h2>
<pre><code>    use Graph::BitMatrix;
    use Graph::Directed;
    my $g  = Graph::Directed-&gt;new;
    $g-&gt;add_...(); # build $g
    my $m = Graph::BitMatrix-&gt;new($g, %opt);
    $m-&gt;get($u, $v)
    $m-&gt;set($u, $v)
    $m-&gt;unset($u, $v)
    $m-&gt;get_row($u, $v1, $v2, ..., $vn)
    $m-&gt;set_row($u, $v1, $v2, ..., $vn)
    $m-&gt;unset_row($u, $v1, $v2, ..., $vn)
    $a-&gt;vertices()</code></pre><h2>DESCRIPTION</h2>
<p>This class enables creating bit matrices that compactly describe the connected of the graphs.</p> <h3>Class Methods</h3>
<dl> 
<dt>new($g)</dt> 
<dd>Create a bit matrix from a Graph $g. The %opt, if present, can have the following options:</dd>
</dl> <ul> <li>connect_edges <p>If true or if not present, set the bits in the bit matrix that correspond to edges. If false, do not set any bits. In either case the bit matrix of V x V bits is allocated.</p> </li> <li>transpose <p>If true, set the bits in the bit matrix that correspond to edges but in the reverse direction. This has the effect of transposing the matrix. Obviously makes no difference to the result for undirected graphs.</p> </li>
</ul>  <h3>Object Methods</h3>
<dl> 
<dt>get($u, $v)</dt> 
<dd>Return true if the bit matrix has a &quot;one bit&quot; between the vertices $u and $v; in other words, if there is (at least one) a vertex going from $u to $v. If there is no vertex and therefore a &quot;zero bit&quot;, return false.</dd> 
<dt>set($u, $v)</dt> 
<dd>Set the bit between the vertices $u and $v; in other words, connect the vertices $u and $v by an edge. The change does not get mirrored back to the original graph. Returns nothing.</dd> 
<dt>unset($u, $v)</dt> 
<dd>Unset the bit between the vertices $u and $v; in other words, disconnect the vertices $u and $v by an edge. The change does not get mirrored back to the original graph. Returns nothing.</dd> 
<dt>get_row($u, $v1, $v2, ..., $vn)</dt> 
<dd>Test the row at vertex &quot;u&quot; for the vertices &quot;v1&quot;, &quot;v2&quot;, ..., &quot;vn&quot; Returns a list of <i>n</i> truth values.</dd> 
<dt>set_row($u, $v1, $v2, ..., $vn)</dt> 
<dd>Sets the row at vertex &quot;u&quot; for the vertices &quot;v1&quot;, &quot;v2&quot;, ..., &quot;vn&quot;, in other words, connects the vertex &quot;u&quot; to the vertices &quot;vi&quot;. The changes do not get mirrored back to the original graph. Returns nothing.</dd> 
<dt>unset_row($u, $v1, $v2, ..., $vn)</dt> 
<dd>Unsets the row at vertex &quot;u&quot; for the vertices &quot;v1&quot;, &quot;v2&quot;, ..., &quot;vn&quot;, in other words, disconnects the vertex &quot;u&quot; from the vertices &quot;vi&quot;. The changes do not get mirrored back to the original graph. Returns nothing.</dd> 
<dt>vertices</dt> 
<dd>Return the list of vertices in the bit matrix.</dd>
</dl> <h2>ALGORITHM</h2>
<p>The algorithm used to create the matrix is two nested loops, which is O(V**2) in time, and the returned matrices are O(V**2) in space.</p> <h2>AUTHOR AND COPYRIGHT</h2>
<p>Jarkko Hietaniemi <i>jhi@iki.fi</i></p> <h2>LICENSE</h2>
<p>This module is licensed under the same terms as Perl itself.</p>
