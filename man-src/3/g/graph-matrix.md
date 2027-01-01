---
title: "Graph::Matrix(3)"
name: "graph-matrix"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-matrix/"
description: "Graph::Matrix – create and manipulate a V x V matrix of graph G"
---

<p>Graph::Matrix – create and manipulate a V x V matrix of graph G</p> <h2>SYNOPSIS</h2>
<pre><code>    use Graph::Matrix;
    use Graph::Directed;
    my $g  = Graph::Directed-&gt;new;
    $g-&gt;add_...(); # build $g
    my $m = Graph::Matrix-&gt;new($g);
    $m-&gt;get($u, $v)
    $s-&gt;get($u, $v, $val)</code></pre><h2>DESCRIPTION</h2>
<p><b>This module is meant for internal use by the Graph module.</b></p> <h3>Class Methods</h3>
<dl> 
<dt>new($g)</dt> 
<dd>Construct a new Matrix from the Graph $g.</dd>
</dl> <h3>Object Methods</h3>
<dl> 
<dt>get($u, $v)</dt> 
<dd>Return the value at the edge from $u to $v.</dd> 
<dt>set($u, $v, $val)</dt> 
<dd>Set the edge from $u to $v to value $val.</dd> 
<dt>stringify</dt> 
<dd>Returns a string roughly representing the matrix, with the $u down the left-hand side, and $v across the top.</dd>
</dl> <h2>AUTHOR AND COPYRIGHT</h2>
<p>Jarkko Hietaniemi <i>jhi@iki.fi</i></p> <h2>LICENSE</h2>
<p>This module is licensed under the same terms as Perl itself.</p>
