---
title: "Graph::Easy::As_ascii(3)"
name: "graph-easy-as_ascii"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-easy-as_ascii/"
description: "Graph::Easy::As_ascii – Generate ASCII art"
---

<p>Graph::Easy::As_ascii – Generate ASCII art</p> <h2>SYNOPSIS</h2>
<pre><code>        use Graph::Easy;
        my $graph = Graph::Easy-&gt;new();
        $graph-&gt;add_edge('Bonn', 'Berlin');
        print $graph-&gt;as_ascii();</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Graph::Easy::As_ascii&quot; contains the code to render Nodes/Edges as ASCII art. It is used by Graph::Easy automatically, and there should be no need to use it directly.</p> <h2>EXPORT</h2>
<p>Exports nothing.</p> <h2>SEE ALSO</h2>
<p>Graph::Easy.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2004 - 2007 by Tels &lt;http://bloodgate.com&gt;.</p>
<p>See the LICENSE file for more details.</p>
