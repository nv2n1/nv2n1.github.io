---
title: "Graph::Easy::As_graphviz(3)"
name: "graph-easy-as_graphviz"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-easy-as_graphviz/"
description: "Graph::Easy::As_graphviz – Generate graphviz description from graph object"
---

<p>Graph::Easy::As_graphviz – Generate graphviz description from graph object</p> <h2>SYNOPSIS</h2>
<pre><code>        use Graph::Easy;
        my $graph = Graph::Easy-&gt;new();
        my $bonn = Graph::Easy::Node-&gt;new(
                name =&gt; 'Bonn',
        );
        my $berlin = Graph::Easy::Node-&gt;new(
                name =&gt; 'Berlin',
        );
        $graph-&gt;add_edge ($bonn, $berlin);
        print $graph-&gt;as_graphviz();
        # prints something like:
        # digraph NAME { Bonn -&gt; Berlin }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Graph::Easy::As_graphviz&quot; contains just the code for converting a Graph::Easy object to a textual description suitable for feeding it to Graphviz programs like &quot;dot&quot;.</p> <h2>EXPORT</h2>
<p>Exports nothing.</p> <h2>SEE ALSO</h2>
<p>Graph::Easy, Graph::Easy::Parser::Graphviz.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2004 - 2008 by Tels &lt;http://bloodgate.com&gt;</p>
<p>See the LICENSE file for information.</p>
