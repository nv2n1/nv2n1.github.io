---
title: "Graph::Easy::Node::Anon(3)"
name: "graph-easy-node-anon"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-easy-node-anon/"
description: "Graph::Easy::Node::Anon – An anonymous, invisible node in Graph::Easy"
---

<p>Graph::Easy::Node::Anon – An anonymous, invisible node in Graph::Easy</p> <h2>SYNOPSIS</h2>
<pre><code>        use Graph::Easy::Node::Anon;
        my $anon = Graph::Easy::Node::Anon-&gt;new();</code></pre><h2>DESCRIPTION</h2>
<p>A &quot;Graph::Easy::Node::Anon&quot; represents an anonymous, invisible node. These can be used to let edges start and end &quot;nowhere&quot;.</p>
<p>The syntax in the Graph::Easy textual description language looks like this:</p>

<pre>        [ ] -&gt; [ Bonn ] -&gt; [ ]
</pre> <h2>EXPORT</h2>
<p>None by default.</p> <h2>SEE ALSO</h2>
<p>Graph::Easy::Node.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2004 - 2006 by Tels &lt;http://bloodgate.com&gt;.</p>
<p>See the LICENSE file for more details.</p>
