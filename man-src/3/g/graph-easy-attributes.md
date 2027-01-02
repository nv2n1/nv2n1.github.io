---
title: "Graph::Easy::Attributes(3)"
name: "graph-easy-attributes"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-easy-attributes/"
description: "Graph::Easy::Attributes – Define and check attributes for Graph::Easy"
---

<p>Graph::Easy::Attributes – Define and check attributes for Graph::Easy</p> <h2>SYNOPSIS</h2>
<pre><code>        use Graph::Easy;
        my $graph = Graph::Easy-&gt;new();
        my $hexred = Graph::Easy-&gt;color_as_hex( 'red' );
        my ($name, $value) = $graph-&gt;valid_attribute( 'color', 'red', 'graph' );
        print "$name =&gt; $value\n" if !ref($value);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Graph::Easy::Attributes&quot; contains the definitions of valid attribute names and values for Graph::Easy. It is used by both the parser and by Graph::Easy to check attributes for being valid and well-formed.</p>
<p>There should be no need to use this module directly.</p>
<p>For a complete list of attributes and their possible values, please see Graph::Easy::Manual.</p> <h2>EXPORT</h2>
<p>Exports nothing.</p> <h2>SEE ALSO</h2>
<p>Graph::Easy.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2004 - 2008 by Tels &lt;http://bloodgate.com&gt;</p>
<p>See the LICENSE file for information.</p>
