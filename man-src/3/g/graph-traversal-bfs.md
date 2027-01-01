---
title: "Graph::Traversal::BFS(3)"
name: "graph-traversal-bfs"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-traversal-bfs/"
description: "Graph::Traversal::BFS – breadth-first traversal of graphs"
---

<p>Graph::Traversal::BFS – breadth-first traversal of graphs</p> <h2>SYNOPSIS</h2>
<pre><code>    use Graph;
    my $g = Graph-&gt;new;
    $g-&gt;add_edge(...);
    use Graph::Traversal::BFS;
    my $b = Graph::Traversal::BFS-&gt;new($g, %opt);
    $b-&gt;bfs; # Do the traversal.</code></pre><h2>DESCRIPTION</h2>
<p>With this class one can traverse a Graph in breadth-first order.</p>
<p>The callback parameters %opt are explained in Graph::Traversal.</p> <h3>Methods</h3>
<p>The following methods are available:</p>
<dl> 
<dt>bfs</dt> 
<dd>Traverse the graph in breadth-first order. Returns all vertices traversed in post-order.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Graph::Traversal, Graph::Traversal::DFS, Graph.</p>
