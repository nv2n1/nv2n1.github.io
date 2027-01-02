---
title: "Graph::Easy::As_vcg(3)"
name: "graph-easy-as_vcg"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-easy-as_vcg/"
description: "Graph::Easy::As_vcg – Generate VCG/GDL text from Graph::Easy object"
---

<p>Graph::Easy::As_vcg – Generate VCG/GDL text from Graph::Easy object</p> <h2>SYNOPSIS</h2>
<pre><code>        use Graph::Easy;
        my $graph = Graph::Easy-&gt;new();
        my $bonn = Graph::Easy::Node-&gt;new(
                name =&gt; 'Bonn',
        );
        my $berlin = Graph::Easy::Node-&gt;new(
                name =&gt; 'Berlin',
        );
        $graph-&gt;add_edge ($bonn, $berlin);
        print $graph-&gt;as_vcg();</code></pre><p>This prints something like this:</p><pre><code>        graph: {
                node: { title: "Bonn" }
                node: { title: "Berlin" }
                edge: { sourcename: "Bonn" targetname: "Berlin" }
        }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Graph::Easy::As_vcg&quot; contains just the code for converting a Graph::Easy object to either a VCG or GDL textual description.</p>
<p>Note that the generated format is compatible to &quot;GDL&quot; aka <i>Graph</i> <i>Description Language</i>.</p> <h2>EXPORT</h2>
<p>Exports nothing.</p> <h2>SEE ALSO</h2>
<p>Graph::Easy, &lt;http://rw4.cs.uni-sb.de/~sander/html/gsvcg1.html&gt;.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2004-2008 by Tels &lt;http://bloodgate.com&gt;</p>
<p>See the LICENSE file for information.</p>
