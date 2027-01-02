---
title: "Graph::Easy::Group::Cell(3)"
name: "graph-easy-group-cell"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-easy-group-cell/"
description: "Graph::Easy::Group::Cell – A cell in a group"
---

<p>Graph::Easy::Group::Cell – A cell in a group</p> <h2>SYNOPSIS</h2>
<pre><code>        use Graph::Easy;
        my $ssl = Graph::Easy::Edge-&gt;new( );
        $ssl-&gt;set_attributes(
                label =&gt; 'encrypted connection',
                style =&gt; '--&gt;',
                color =&gt; 'red',
        );
        $graph = Graph::Easy-&gt;new();
        $graph-&gt;add_edge('source', 'destination', $ssl);
        print $graph-&gt;as_ascii();</code></pre><h2>DESCRIPTION</h2>
<p>A &quot;Graph::Easy::Group::Cell&quot; represents a cell of a group.</p>
<p>Group cells can have a background and, if they are on the outside, a border.</p>
<p>There should be no need to use this package directly.</p> <h2>METHODS</h2> <h3><b>error()</b></h3>
<pre>        $last_error = $group-&gt;error();
        $group-&gt;error($error);                  # set new messages
        $group-&gt;error('');                      # clear error
</pre>
<p>Returns the last error message, or '' for no error.</p> <h3><b>as_ascii()</b></h3>
<pre>        my $ascii = $cell-&gt;as_ascii();
</pre>
<p>Returns the cell as a little ascii representation.</p> <h3><b>as_html()</b></h3>
<pre>        my $html = $cell-&gt;as_html($tag,$id);
</pre>
<p>Returns the cell as HTML code.</p> <h3><b>label()</b></h3>
<pre>        my $label = $cell-&gt;label();
</pre>
<p>Returns the name (also known as 'label') of the cell.</p> <h3><b>class()</b></h3>
<pre>        my $class = $cell-&gt;class();
</pre>
<p>Returns the classname(s) of this cell, like:</p>

<pre>        group_cities gr gb
</pre>
<p>for a cell with a bottom (gb) and right (gr) border in the class &quot;cities&quot;.</p> <h2>EXPORT</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>Graph::Easy.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2004 - 2007 by Tels &lt;http://bloodgate.com&gt;.</p>
<p>See the LICENSE file for more details.</p>
