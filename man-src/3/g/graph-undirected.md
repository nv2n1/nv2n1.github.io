---
title: "Graph::Undirected(3)"
name: "graph-undirected"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-undirected/"
description: "Graph::Undirected – undirected graphs"
---

<p>Graph::Undirected – undirected graphs</p> <h2>SYNOPSIS</h2>
<pre><code>    use Graph::Undirected;
    my $g = Graph::Undirected-&gt;new;
    # Or alternatively:
    use Graph;
    my $g = Graph-&gt;new(undirected =&gt; 1);
    my $g = Graph-&gt;new(directed =&gt; 0);</code></pre><h2>DESCRIPTION</h2>
<p>Graph::Undirected allows you to create undirected graphs.</p>
<p>For the available methods, see Graph.</p> <h2>SEE ALSO</h2>
<p>Graph, Graph::Directed</p> <h2>AUTHOR AND COPYRIGHT</h2>
<p>Jarkko Hietaniemi <i>jhi@iki.fi</i></p> <h2>LICENSE</h2>
<p>This module is licensed under the same terms as Perl itself.</p>
