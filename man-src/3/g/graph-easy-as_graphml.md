---
title: "Graph::Easy::As_graphml(3)"
name: "graph-easy-as_graphml"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-easy-as_graphml/"
description: "Graph::Easy::As_graphml – Generate a GraphML text from a Graph::Easy object"
---

<p>Graph::Easy::As_graphml – Generate a GraphML text from a Graph::Easy object</p> <h2>SYNOPSIS</h2>
<pre><code>        use Graph::Easy;
        my $graph = Graph::Easy-&gt;new();
        $graph-&gt;add_edge ('Bonn', 'Berlin');
        print $graph-&gt;as_graphml();</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Graph::Easy::As_graphml&quot; contains just the code for converting a Graph::Easy object to a GraphML text.</p> <h3>Attributes</h3>
<p>Attributes are output in the format that &quot;Graph::Easy&quot; specifies. More details about the valid attributes and their default values can be found in the Graph::Easy online manual:</p>
<p>&lt;http://bloodgate.com/perl/graph/manual/&gt;.</p> <h2>EXPORT</h2>
<p>Exports nothing.</p> <h2>SEE ALSO</h2>
<p>Graph::Easy, &lt;http://graphml.graphdrawing.org/&gt;.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2004 - 2008 by Tels &lt;http://bloodgate.com&gt;</p>
<p>See the LICENSE file for information.</p>
