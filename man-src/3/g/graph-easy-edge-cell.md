---
title: "Graph::Easy::Edge::Cell(3)"
name: "graph-easy-edge-cell"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-easy-edge-cell/"
description: "Graph::Easy::Edge::Cell – A cell in an edge in Graph::Easy"
---

<p>Graph::Easy::Edge::Cell – A cell in an edge in Graph::Easy</p> <h2>SYNOPSIS</h2>
<pre><code>        use Graph::Easy;
        my $ssl = Graph::Easy::Edge-&gt;new(
                label =&gt; 'encrypted connection',
                style =&gt; 'solid',
                color =&gt; 'red',
        );
        my $src = Graph::Easy::Node-&gt;new( 'source' );
        my $dst = Graph::Easy::Node-&gt;new( 'destination' );
        $graph = Graph::Easy-&gt;new();
        $graph-&gt;add_edge($src, $dst, $ssl);
        print $graph-&gt;as_ascii();</code></pre><h2>DESCRIPTION</h2>
<p>A &quot;Graph::Easy::Edge::Cell&quot; represents an edge between two (or more) nodes in a simple graph.</p>
<p>Each edge has a direction (from source to destination, or back and forth), plus a style (line width and style), colors etc. It can also have a name, e.g. a text label associated with it.</p>
<p>There should be no need to use this package directly.</p> <h2>METHODS</h2> <h3><b>error()</b></h3>
<pre>        $last_error = $edge-&gt;error();
        $cvt-&gt;error($error);                    # set new messages
        $cvt-&gt;error('');                        # clear error
</pre>
<p>Returns the last error message, or '' for no error.</p> <h3><b>as_ascii()</b></h3>
<pre>        my $ascii = $path-&gt;as_ascii();
</pre>
<p>Returns the path-cell as a little ascii representation.</p> <h3><b>as_html()</b></h3>
<pre>        my $html = $path-&gt;as_html($tag,$id);
</pre>
<p>eturns the path-cell as HTML code.</p> <h3><b>label()</b></h3>
<pre>        my $label = $path-&gt;label();
</pre>
<p>Returns the name (also known as 'label') of the path-cell.</p> <h3><b>style()</b></h3>
<pre>        my $style = $edge-&gt;style();
</pre>
<p>Returns the style of the edge.</p> <h2>EXPORT</h2>
<p>None by default. Can export the following on request:</p>

<pre>  EDGE_START_E
  EDGE_START_W
  EDGE_START_N
  EDGE_START_S
  EDGE_END_E
  EDGE_END_W
  EDGE_END_N
  EDGE_END_S
  EDGE_SHORT_E
  EDGE_SHORT_W
  EDGE_SHORT_N
  EDGE_SHORT_S
  EDGE_SHORT_BD_EW
  EDGE_SHORT_BD_NS
  EDGE_SHORT_UN_EW
  EDGE_SHORT_UN_NS
  EDGE_HOR
  EDGE_VER
  EDGE_CROSS
  EDGE_N_E
  EDGE_N_W
  EDGE_S_E
  EDGE_S_W
  EDGE_S_E_W
  EDGE_N_E_W
  EDGE_E_N_S
  EDGE_W_N_S
  EDGE_LOOP_NORTH
  EDGE_LOOP_SOUTH
  EDGE_LOOP_EAST
  EDGE_LOOP_WEST
  EDGE_N_W_S
  EDGE_S_W_N
  EDGE_E_S_W
  EDGE_W_S_E
  EDGE_TYPE_MASK
  EDGE_FLAG_MASK
  EDGE_ARROW_MASK
  EDGE_START_MASK
  EDGE_END_MASK
  EDGE_MISC_MASK
  ARROW_RIGHT
  ARROW_LEFT
  ARROW_UP
  ARROW_DOWN
</pre> <h2>SEE ALSO</h2>
<p>Graph::Easy.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2004 - 2007 by Tels &lt;http://bloodgate.com&gt;.</p>
<p>See the LICENSE file for more details.</p>
