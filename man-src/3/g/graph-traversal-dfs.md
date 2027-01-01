---
title: "Graph::Traversal::DFS(3)"
name: "graph-traversal-dfs"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-traversal-dfs/"
description: "Graph::Traversal::DFS – depth-first traversal of graphs"
---

<p>Graph::Traversal::DFS – depth-first traversal of graphs</p> <h2>SYNOPSIS</h2>
<pre><code>    use Graph;
    my $g = Graph-&gt;new;
    $g-&gt;add_edge(...);
    use Graph::Traversal::DFS;
    my $d = Graph::Traversal::DFS-&gt;new($g, %opt);
    $d-&gt;dfs; # Do the traversal.</code></pre><h2>DESCRIPTION</h2>
<p>With this class one can traverse a Graph in depth-first order.</p>
<p>The callback parameters %opt are explained in Graph::Traversal.</p> <h3>Methods</h3>
<p>The following methods are available:</p>
<dl> 
<dt>dfs</dt> 
<dd>Traverse the graph in depth-first order. Returns all vertices traversed in post-order.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Graph::Traversal, Graph::Traversal::BFS, Graph.</p>
