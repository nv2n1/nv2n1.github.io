---
title: "Graph::Directed(3)"
name: "graph-directed"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-directed/"
description: "Graph::Directed – directed graphs"
---

<p>Graph::Directed – directed graphs</p> <h2>SYNOPSIS</h2>
<pre><code>    use Graph::Directed;
    my $g = Graph::Directed-&gt;new;
    # Or alternatively:
    use Graph;
    my $g = Graph-&gt;new(directed =&gt; 1);
    my $g = Graph-&gt;new(undirected =&gt; 0);</code></pre><h2>DESCRIPTION</h2>
<p>Graph::Directed allows you to create directed graphs.</p>
<p>For the available methods, see Graph.</p> <h2>SEE ALSO</h2>
<p>Graph, Graph::Undirected</p> <h2>AUTHOR AND COPYRIGHT</h2>
<p>Jarkko Hietaniemi <i>jhi@iki.fi</i></p> <h2>LICENSE</h2>
<p>This module is licensed under the same terms as Perl itself.</p>
