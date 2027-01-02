---
title: "Graph::Easy::Edge(3)"
name: "graph-easy-edge"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-easy-edge/"
description: "Graph::Easy::Edge – An edge (a path connecting one ore more nodes)"
---

<p>Graph::Easy::Edge – An edge (a path connecting one ore more nodes)</p> <h2>SYNOPSIS</h2>
<pre><code>        use Graph::Easy;
        my $ssl = Graph::Easy::Edge-&gt;new(
                label =&gt; 'encrypted connection',
                style =&gt; 'solid',
        );
        $ssl-&gt;set_attribute('color', 'red');
        my $src = Graph::Easy::Node-&gt;new('source');
        my $dst = Graph::Easy::Node-&gt;new('destination');
        $graph = Graph::Easy-&gt;new();
        $graph-&gt;add_edge($src, $dst, $ssl);
        print $graph-&gt;as_ascii();</code></pre><h2>DESCRIPTION</h2>
<p>A &quot;Graph::Easy::Edge&quot; represents an edge between two (or more) nodes in a simple graph.</p>
<p>Each edge has a direction (from source to destination, or back and forth), plus a style (line width and style), colors etc. It can also have a label, e.g. a text associated with it.</p>
<p>During the layout phase, each edge also contains a list of path-elements (also called cells), which make up the path from source to destination.</p> <h2>METHODS</h2> <h3><b>error()</b></h3>
<pre>        $last_error = $edge-&gt;error();
        $cvt-&gt;error($error);                    # set new messages
        $cvt-&gt;error('');                        # clear error
</pre>
<p>Returns the last error message, or '' for no error.</p> <h3><b>as_ascii()</b></h3>
<pre>        my $ascii = $edge-&gt;as_ascii();
</pre>
<p>Returns the edge as a little ascii representation.</p> <h3><b>as_txt()</b></h3>
<pre>        my $txt = $edge-&gt;as_txt();
</pre>
<p>Returns the edge as a little Graph::Easy textual representation.</p> <h3><b>label()</b></h3>
<pre>        my $label = $edge-&gt;label();
</pre>
<p>Returns the label (also known as 'name') of the edge.</p> <h3><b>name()</b></h3>
<pre>        my $label = $edge-&gt;name();
</pre>
<p>To make the interface more consistent, the &quot;name()&quot; method of an edge can also be called, and it will returned either the edge label, or the empty string if the edge doesn't have a label.</p> <h3><b>style()</b></h3>
<pre>        my $style = $edge-&gt;style();
</pre>
<p>Returns the style of the edge, like 'solid', 'dotted', 'double', etc.</p> <h3><b>nodes()</b></h3>
<pre>        my @nodes = $edge-&gt;nodes();
</pre>
<p>Returns the source and target node that this edges connects as objects.</p> <h3><b>bidirectional()</b></h3>
<pre>        $edge-&gt;bidirectional(1);
        if ($edge-&gt;bidirectional())
          {
          }
</pre>
<p>Returns true if the edge is bidirectional, aka has arrow heads on both ends. An optional parameter will set the bidirectional status of the edge.</p> <h3><b>undirected()</b></h3>
<pre>        $edge-&gt;undirected(1);
        if ($edge-&gt;undirected())
          {
          }
</pre>
<p>Returns true if the edge is undirected, aka has now arrow at all. An optional parameter will set the undirected status of the edge.</p> <h3><b>has_ports()</b></h3>
<pre>        if ($edge-&gt;has_ports())
          {
          ...
          }
</pre>
<p>Return true if the edge has restriction on the starting or ending port, e.g. either the &quot;start&quot; or &quot;end&quot; attribute is set on this edge.</p> <h3><b>start_port()</b></h3>
<pre>        my $port = $edge-&gt;start_port();
</pre>
<p>Return undef if the edge does not have a fixed start port, otherwise returns the port as &quot;side, number&quot;, for example &quot;south, 0&quot;.</p> <h3><b>end_port()</b></h3>
<pre>        my $port = $edge-&gt;end_port();
</pre>
<p>Return undef if the edge does not have a fixed end port, otherwise returns the port as &quot;side, number&quot;, for example &quot;south, 0&quot;.</p> <h3><b>from()</b></h3>
<pre>        my $from = $edge-&gt;from();
</pre>
<p>Returns the node that this edge starts at. See also &quot;to()&quot;.</p> <h3><b>to()</b></h3>
<pre>        my $to = $edge-&gt;to();
</pre>
<p>Returns the node that this edge leads to. See also &quot;from()&quot;.</p> <h3><b>start_at()</b></h3>
<pre>        $edge-&gt;start_at($other);
        my $other = $edge-&gt;start_at('some node');
</pre>
<p>Set the edge's start point to the given node. If given a node name, will add that node to the graph first.</p>
<p>Returns the new edge start point node.</p> <h3><b>end_at()</b></h3>
<pre>        $edge-&gt;end_at($other);
        my $other = $edge-&gt;end_at('some other node');
</pre>
<p>Set the edge's end point to the given node. If given a node name, will add that node to the graph first.</p>
<p>Returns the new edge end point node.</p> <h3><b>flip()</b></h3>
<pre>        $edge-&gt;flip();
</pre>
<p>Swaps the &quot;start&quot; and &quot;end&quot; nodes on this edge, e.g. reverses the direction of the edge.</p> <h3><b>flow()</b></h3>
<pre>        my $flow = $edge-&gt;flow();
</pre>
<p>Returns the flow for this edge, honoring inheritance. An edge without a specific flow set will inherit the flow from the node it comes from.</p> <h3><b>edge_flow()</b></h3>
<pre>        my $flow = $edge-&gt;edge_flow();
</pre>
<p>Returns the flow for this edge, or undef if it has none set on either the object itself or its class.</p> <h3><b>port()</b></h3>
<pre>        my ($side, $number) = $edge-&gt;port('start');
        my ($side, $number) = $edge-&gt;port('end');
</pre>
<p>Return the side and port number where this edge starts or ends.</p>
<p>Returns undef for $side if the edge has no port restriction. The returned side will be one absolute direction of &quot;east&quot;, &quot;west&quot;, &quot;north&quot; or &quot;south&quot;, depending on the port restriction and flow at that edge.</p> <h3><b>get_attributes()</b></h3>
<pre>        my $att = $object-&gt;get_attributes();
</pre>
<p>Return all effective attributes on this object (graph/node/group/edge) as an anonymous hash ref. This respects inheritance and default values.</p>
<p>See also <b>raw_attributes()</b>.</p> <h3><b>raw_attributes()</b></h3>
<pre>        my $att = $object-&gt;get_attributes();
</pre>
<p>Return all set attributes on this object (graph/node/group/edge) as an anonymous hash ref. This respects inheritance, but does not include default values for unset attributes.</p>
<p>See also <b>get_attributes()</b>.</p> <h3>attribute related methods</h3>
<p>You can call all the various attribute related methods like &quot;set_attribute()&quot;, &quot;get_attribute()&quot;, etc. on an edge, too. For example:</p>

<pre>        $edge-&gt;set_attribute('label', 'by train');
        my $attr = $edge-&gt;get_attributes();
        my $raw_attr = $edge-&gt;raw_attributes();
</pre>
<p>You can find more documentation in Graph::Easy.</p> <h2>EXPORT</h2>
<p>None by default.</p> <h2>SEE ALSO</h2>
<p>Graph::Easy.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2004 - 2008 by Tels &lt;http://bloodgate.com&gt;.</p>
<p>See the LICENSE file for more details.</p>
