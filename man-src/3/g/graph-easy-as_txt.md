---
title: "Graph::Easy::As_txt(3)"
name: "graph-easy-as_txt"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-easy-as_txt/"
description: "Graph::Easy::As_txt – Generate textual description from graph object"
---

<p>Graph::Easy::As_txt – Generate textual description from graph object</p> <h2>SYNOPSIS</h2>
<pre><code>        use Graph::Easy;
        my $graph = Graph::Easy-&gt;new();
        my $bonn = Graph::Easy::Node-&gt;new(
                name =&gt; 'Bonn',
        );
        my $berlin = Graph::Easy::Node-&gt;new(
                name =&gt; 'Berlin',
        );
        $graph-&gt;add_edge ($bonn, $berlin);
        print $graph-&gt;as_txt();
        # prints something like:
        # [ Bonn ] -&gt; [ Berlin ]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Graph::Easy::As_txt&quot; contains just the code for converting a Graph::Easy object to a human-readable textual description.</p> <h2>EXPORT</h2>
<p>Exports nothing.</p> <h2>SEE ALSO</h2>
<p>Graph::Easy.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2004 - 2007 by Tels &lt;http://bloodgate.com&gt;</p>
<p>See the LICENSE file for information.</p>
