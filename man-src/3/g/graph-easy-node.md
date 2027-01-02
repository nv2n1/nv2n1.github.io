---
title: "Graph::Easy::Node(3)"
name: "graph-easy-node"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-easy-node/"
description: "Graph::Easy::Node – Represents a node in a Graph::Easy graph"
---

<p>Graph::Easy::Node – Represents a node in a Graph::Easy graph</p> <h2>SYNOPSIS</h2>
<pre><code>        use Graph::Easy::Node;
        my $bonn = Graph::Easy::Node-&gt;new('Bonn');
        $bonn-&gt;set_attribute('border', 'solid 1px black');
        my $berlin = Graph::Easy::Node-&gt;new( name =&gt; 'Berlin' );</code></pre><h2>DESCRIPTION</h2>
<p>A &quot;Graph::Easy::Node&quot; represents a node in a simple graph. Each node has contents (a text, an image or another graph), and dimension plus an origin. The origin is typically determined by a graph layouter module like Graph::Easy.</p> <h2>METHODS</h2>
<p>Apart from the methods of the base class Graph::Easy::Base, a &quot;Graph::Easy::Node&quot; has the following methods:</p> <h3><b>new()</b></h3>
<pre>        my $node = Graph::Easy::Node-&gt;new( name =&gt; 'node name' );
        my $node = Graph::Easy::Node-&gt;new( 'node name' );
</pre>
<p>Creates a new node. If you want to add the node to a Graph::Easy object, then please use the following to create the node object:</p>

<pre>        my $node = $graph-&gt;add_node('Node name');
</pre>
<p>You can then use &quot;$node-&gt;set_attribute();&quot; or &quot;$node-&gt;set_attributes();&quot; to set the new Node's attributes.</p> <h3><b>as_ascii()</b></h3>
<pre>        my $ascii = $node-&gt;as_ascii();
</pre>
<p>Return the node as a little box drawn in ASCII art as a string.</p> <h3><b>as_txt()</b></h3>
<pre>        my $txt = $node-&gt;as_txt();
</pre>
<p>Return the node in simple txt format, including attributes.</p> <h3><b>as_svg()</b></h3>
<pre>        my $svg = $node-&gt;as_svg();
</pre>
<p>Returns the node as Scalable Vector Graphic. The actual code for that routine is defined Graph::Easy::As_svg.pm.</p> <h3><b>as_graphviz()</b></h3>
<p><b>For internal use</b> mostly - use at your own risk.</p>

<pre>        my $txt = $node-&gt;as_graphviz();
</pre>
<p>Returns the node as graphviz compatible text which can be fed to dot etc to create images.</p>
<p>One needs to load Graph::Easy::As_graphviz first before this method can be called.</p> <h3><b>as_graphviz_txt()</b></h3>
<p><b>For internal use</b> mostly - use at your own risk.</p>

<pre>        my $txt = $node-&gt;as_graphviz_txt();
</pre>
<p>Return only the node itself (without attributes) as a graphviz representation.</p>
<p>One needs to load Graph::Easy::As_graphviz first before this method can be called.</p> <h3><b>as_pure_txt()</b></h3>
<pre>        my $txt = $node-&gt;as_pure_txt();
</pre>
<p>Return the node in simple txt format, without the attributes.</p> <h3><b>text_styles_as_css()</b></h3>
<pre>        my $styles = $graph-&gt;text_styles_as_css();      # or $edge-&gt;...() etc.
</pre>
<p>Return the text styles as a chunk of CSS styling that can be embedded into a &quot; style=&quot;&quot; &quot; parameter.</p> <h3><b>as_html()</b></h3>
<pre>        my $html = $node-&gt;as_html();
</pre>
<p>Return the node as HTML code.</p> <h3><b>attribute()</b>, <b>get_attribute()</b></h3>
<pre>        $node-&gt;attribute('border-style');
</pre>
<p>Returns the respective attribute of the node or undef if it was not set. If there is a default attribute for all nodes of the specific class the node is in, then this will be returned.</p> <h3><b>get_attributes()</b></h3>
<pre>        my $att = $object-&gt;get_attributes();
</pre>
<p>Return all effective attributes on this object (graph/node/group/edge) as an anonymous hash ref. This respects inheritance and default values.</p>
<p>Note that this does not include custom attributes.</p>
<p>See also get_custom_attributes and <b>raw_attributes()</b>.</p> <h3><b>get_custom_attributes()</b></h3>
<pre>        my $att = $object-&gt;get_custom_attributes();
</pre>
<p>Return all the custom attributes on this object (graph/node/group/edge) as an anonymous hash ref.</p> <h3><b>custom_attributes()</b></h3>
<pre>    my $att = $object-&gt;custom_attributes();
</pre>
<p>&quot;custom_attributes()&quot; is an alias for get_custom_attributes.</p> <h3><b>raw_attributes()</b></h3>
<pre>        my $att = $object-&gt;get_attributes();
</pre>
<p>Return all set attributes on this object (graph/node/group/edge) as an anonymous hash ref. This respects inheritance, but does not include default values for unset attributes.</p>
<p>See also <b>get_attributes()</b>.</p> <h3><b>default_attribute()</b></h3>
<pre>        my $def = $graph-&gt;default_attribute($class, 'fill');
</pre>
<p>Returns the default value for the given attribute <b>in the class</b> of the object.</p>
<p>The default attribute is the value that will be used if the attribute on the object itself, as well as the attribute on the class is unset.</p>
<p>To find out what attribute is on the class, use the three-arg form of attribute on the graph:</p>

<pre>        my $g = Graph::Easy-&gt;new();
        my $node = $g-&gt;add_node('Berlin');
        print $node-&gt;attribute('fill'), &quot;\n&quot;;           # print &quot;white&quot;
        print $node-&gt;default_attribute('fill'), &quot;\n&quot;;   # print &quot;white&quot;
        print $g-&gt;attribute('node','fill'), &quot;\n&quot;;       # print &quot;white&quot;
        $g-&gt;set_attribute('node','fill','red');         # class is &quot;red&quot;
        $node-&gt;set_attribute('fill','green');           # this object is &quot;green&quot;
        print $node-&gt;attribute('fill'), &quot;\n&quot;;           # print &quot;green&quot;
        print $node-&gt;default_attribute('fill'), &quot;\n&quot;;   # print &quot;white&quot;
        print $g-&gt;attribute('node','fill'), &quot;\n&quot;;       # print &quot;red&quot;
</pre>
<p>See also <b>raw_attribute()</b>.</p> <h3>attributes_as_txt</h3>
<pre>        my $txt = $node-&gt;attributes_as_txt();
</pre>
<p>Return the attributes of this node as text description. This is used by the &quot;$graph-&gt;as_txt()&quot; code and there should be no reason to use this function on your own.</p> <h3><b>set_attribute()</b></h3>
<pre>        $node-&gt;set_attribute('border-style', 'none');
</pre>
<p>Sets the specified attribute of this (and only this!) node to the specified value.</p> <h3><b>del_attribute()</b></h3>
<pre>        $node-&gt;del_attribute('border-style');
</pre>
<p>Deletes the specified attribute of this (and only this!) node.</p> <h3><b>set_attributes()</b></h3>
<pre>        $node-&gt;set_attributes( $hash );
</pre>
<p>Sets all attributes specified in $hash as key =&gt; value pairs in this (and only this!) node.</p> <h3><b>border_attribute()</b></h3>
<pre>        my $border = $node-&gt;border_attribute();
</pre>
<p>Assembles the &quot;border-width&quot;, &quot;border-color&quot; and &quot;border-style&quot; attributes into a string like &quot;solid 1px red&quot;.</p> <h3><b>color_attribute()</b></h3>
<pre>        # returns f.i. #ff0000
        my $color = $node-&gt;get_color_attribute( 'fill' );
</pre>
<p>Just like <b>get_attribute()</b>, but only for colors, and returns them as hex, using the current colorscheme.</p> <h3><b>get_color_attribute()</b></h3>
<p>Is an alias for <b>color_attribute()</b>.</p> <h3><b>raw_attribute()</b>, <b>get_raw_attribute()</b></h3>
<pre>        my $value = $object-&gt;raw_attribute( $name );
</pre>
<p>Return the value of attribute $name from the object it this method is called on (graph, node, edge, group etc.). If the attribute is not set on the object itself, returns undef.</p>
<p>This method respects inheritance, so an attribute value of 'inherit' on an object will make the method return the inherited value:</p>

<pre>        my $g = Graph::Easy-&gt;new();
        my $n = $g-&gt;add_node('A');
        $g-&gt;set_attribute('color','red');
        print $n-&gt;raw_attribute('color');               # undef
        $n-&gt;set_attribute('color','inherit');
        print $n-&gt;raw_attribute('color');               # 'red'
</pre>
<p>See also <b>attribute()</b>.</p> <h3><b>raw_color_attribute()</b></h3>
<pre>        # returns f.i. #ff0000
        my $color = $graph-&gt;raw_color_attribute('color' );
</pre>
<p>Just like <b>raw_attribute()</b>, but only for colors, and returns them as hex, using the current colorscheme.</p>
<p>If the attribute is not set on the object, returns &quot;undef&quot;.</p> <h3><b>text_styles()</b></h3>
<pre>        my $styles = $node-&gt;text_styles();
        if ($styles-&gt;{'italic'})
          {
          print 'is italic\n';
          }
</pre>
<p>Return a hash with the given text-style properties, aka 'underline', 'bold' etc.</p> <h3><b>find_grandparent()</b></h3>
<pre>        my $grandpa = $node-&gt;find_grandparent();
</pre>
<p>For a node that has no origin (is not relative to another), returns $node. For all others, follows the chain of origin back until a node without a parent is found and returns this node. This code assumes there are no loops, which &quot;origin()&quot; prevents from happening.</p> <h3><b>name()</b></h3>
<pre>        my $name = $node-&gt;name();
</pre>
<p>Return the name of the node. In a graph, each node has a unique name, which, unless a node label is set, will be displayed when rendering the graph.</p> <h3><b>label()</b></h3>
<pre>        my $label = $node-&gt;label();
        my $label = $node-&gt;label(1);            # raw
</pre>
<p>Return the label of the node. If no label was set, returns the &quot;name&quot; of the node.</p>
<p>If the optional parameter is true, then the label will returned 'raw', that is any potential escape of the form &quot;\N&quot;, &quot;\E&quot;, &quot;\G&quot;, &quot;\T&quot; or &quot;\H&quot; will not be left alone and not be replaced.</p> <h3><b>background()</b></h3>
<pre>        my $bg = $node-&gt;background();
</pre>
<p>Returns the background color. This method honours group membership and inheritance.</p> <h3><b>quoted_comment()</b></h3>
<pre>        my $cmt = $node-&gt;comment();
</pre>
<p>Comment of this object, quoted suitable as to be embedded into HTML/SVG. Returns the empty string if this object doesn't have a comment set.</p> <h3><b>title()</b></h3>
<pre>        my $title = $node-&gt;title();
        my $title = $node-&gt;title(1);            # raw
</pre>
<p>Returns a potential title that can be used for mouse-over effects. If no title was set (or autogenerated), will return an empty string.</p>
<p>If the optional parameter is true, then the title will returned 'raw', that is any potential escape of the form &quot;\N&quot;, &quot;\E&quot;, &quot;\G&quot;, &quot;\T&quot; or &quot;\H&quot; will be left alone and not be replaced.</p> <h3><b>link()</b></h3>
<pre>        my $link = $node-&gt;link();
        my $link = $node-&gt;link(1);              # raw
</pre>
<p>Returns the URL, build from the &quot;linkbase&quot; and &quot;link&quot; (or &quot;autolink&quot;) attributes. If the node has no link associated with it, return an empty string.</p>
<p>If the optional parameter is true, then the link will returned 'raw', that is any potential escape of the form &quot;\N&quot;, &quot;\E&quot;, &quot;\G&quot;, &quot;\T&quot; or &quot;\H&quot; will not be left alone and not be replaced.</p> <h3><b>dimensions()</b></h3>
<pre>        my ($w,$h) = $node-&gt;dimensions();
</pre>
<p>Returns the dimensions of the node/cell derived from the label (or name) in characters. Assumes the label/name has literal '\n' replaced by &quot;\n&quot;.</p> <h3><b>size()</b></h3>
<pre>        my ($cx,$cy) = $node-&gt;size();
</pre>
<p>Returns the node size in cells.</p> <h3><b>contents()</b></h3>
<pre>        my $contents = $node-&gt;contents();
</pre>
<p>For nested nodes, returns the contents of the node.</p> <h3><b>width()</b></h3>
<pre>        my $width = $node-&gt;width();
</pre>
<p>Returns the width of the node. This is a unitless number.</p> <h3><b>height()</b></h3>
<pre>        my $height = $node-&gt;height();
</pre>
<p>Returns the height of the node. This is a unitless number.</p> <h3><b>columns()</b></h3>
<pre>        my $cols = $node-&gt;columns();
</pre>
<p>Returns the number of columns (in cells) that this node occupies.</p> <h3><b>rows()</b></h3>
<pre>        my $cols = $node-&gt;rows();
</pre>
<p>Returns the number of rows (in cells) that this node occupies.</p> <h3><b>is_multicelled()</b></h3>
<pre>        if ($node-&gt;is_multicelled())
          {
          ...
          }
</pre>
<p>Returns true if the node consists of more than one cell. See als <b>rows()</b> and <b>cols()</b>.</p> <h3><b>is_anon()</b></h3>
<pre>        if ($node-&gt;is_anon())
          {
          ...
          }
</pre>
<p>Returns true if the node is an anonymous node. False for &quot;Graph::Easy::Node&quot; objects, and true for &quot;Graph::Easy::Node::Anon&quot;.</p> <h3><b>pos()</b></h3>
<pre>        my ($x,$y) = $node-&gt;pos();
</pre>
<p>Returns the position of the node. Initially, this is undef, and will be set from <b>Graph::Easy::layout()</b>. Only valid during the layout phase.</p> <h3><b>offset()</b></h3>
<pre>        my ($dx,$dy) = $node-&gt;offset();
</pre>
<p>Returns the position of the node relativ to the origin. Returns &quot;(0,0)&quot; if the origin node was not sset.</p> <h3>x()</h3>
<pre>        my $x = $node-&gt;x();
</pre>
<p>Returns the X position of the node. Initially, this is undef, and will be set from <b>Graph::Easy::layout()</b>. Only valid during the layout phase.</p> <h3>y()</h3>
<pre>        my $y = $node-&gt;y();
</pre>
<p>Returns the Y position of the node. Initially, this is undef, and will be set from <b>Graph::Easy::layout()</b>. Only valid during the layout phase.</p> <h3><b>id()</b></h3>
<pre>        my $id = $node-&gt;id();
</pre>
<p>Returns the node's unique, internal ID number.</p> <h3><b>connections()</b></h3>
<pre>        my $cnt = $node-&gt;connections();
</pre>
<p>Returns the count of incoming and outgoing connections of this node. Self-loops count as two connections, so in the following example, node &quot;N&quot; has <b>four</b> connections, but only <b>three</b> edges:</p>

<pre>                    +--+
                    v  |
        +---+     +------+     +---+
        | 1 | --&gt; |  N   | --&gt; | 2 |
        +---+     +------+     +---+
</pre>
<p>See also <b>edges()</b>.</p> <h3><b>edges()</b></h3>
<pre>        my $edges = $node-&gt;edges();
</pre>
<p>Returns a list of all the edges (as Graph::Easy::Edge objects) at this node, in no particular order.</p> <h3><b>predecessors()</b></h3>
<pre>        my @pre = $node-&gt;predecessors();
</pre>
<p>Returns all nodes (as objects) that link to us.</p> <h3><b>has_predecessors()</b></h3>
<pre>        if ($node-&gt;has_predecessors())
          {
          ...
          }
</pre>
<p>Returns true if the node has one or more predecessors. Will return true for nodes with selfloops.</p> <h3><b>successors()</b></h3>
<pre>        my @suc = $node-&gt;successors();
</pre>
<p>Returns all nodes (as objects) that we are linking to.</p> <h3><b>sorted_successors()</b></h3>
<pre>        my @suc = $node-&gt;sorted_successors();
</pre>
<p>Return successors of the node sorted by their chain value (e.g. successors with more successors first).</p> <h3><b>has_as_successor()</b></h3>
<pre>        if ($node-&gt;has_as_successor($other))
          {
          ...
          }
</pre>
<p>Returns true if $other ( a node or group) is a successor of node, that is if there is an edge leading from node to $other.</p> <h3><b>has_as_predecessor()</b></h3>
<pre>        if ($node-&gt;has_as_predecessor($other))
          {
          ...
          }
</pre>
<p>Returns true if the node has $other (a group or node) as predecessor, that is if there is an edge leading from $other to node.</p> <h3><b>edges_to()</b></h3>
<pre>        my @edges = $node-&gt;edges_to($other_node);
</pre>
<p>Returns all the edges (as objects) that start at $node and go to $other_node.</p> <h3><b>shared_edges()</b></h3>
<pre>        my @edges = $node-&gt;shared_edges();
</pre>
<p>Return a list of all edges starting/ending at this node, that share a port with another edge.</p> <h3><b>nodes_sharing_start()</b></h3>
<pre>        my @nodes = $node-&gt;nodes_sharing_start($side, $port);
</pre>
<p>Return a list of unique nodes that share a start point with an edge from this node, on the specified side (absolute) and port number.</p> <h3><b>nodes_sharing_end()</b></h3>
<pre>        my @nodes = $node-&gt;nodes_sharing_end($side, $port);
</pre>
<p>Return a list of unique nodes that share an end point with an edge from this node, on the specified side (absolute) and port number.</p> <h3><b>edges_at_port()</b></h3>
<pre>        my @edges = $node-&gt;edges_to('start', 'south', '0');
</pre>
<p>Returns all the edge objects that share the same &quot;start&quot; or &quot;end&quot; port at the specified side and port number. The side must be one of &quot;south&quot;, &quot;north&quot;, &quot;west&quot; or &quot;east&quot;. The port number must be positive.</p> <h3><b>incoming()</b></h3>
<pre>        my @edges = $node-&gt;incoming();
</pre>
<p>Return all edges that end at this node.</p> <h3><b>outgoing()</b></h3>
<pre>        my @edges = $node-&gt;outgoing();
</pre>
<p>Return all edges that start at this node.</p> <h3><b>add_to_group()</b></h3>
<pre>        $node-&gt;add_to_group( $group );
</pre>
<p>Put the node into this group.</p> <h3><b>group()</b></h3>
<pre>        my $group = $node-&gt;group();
</pre>
<p>Return the group this node belongs to, or undef.</p> <h3><b>parent()</b></h3>
<pre>        my $parent = $node-&gt;parent();
</pre>
<p>Returns the parent object of the node, which is either the group the node belongs to, or the graph.</p> <h3><b>origin()</b></h3>
<pre>        my $origin_node = $node-&gt;origin();
</pre>
<p>Returns the node this node is relativ to, or undef otherwise.</p> <h3><b>relative_to()</b></h3>
<pre>        $node-&gt;relative_to($parent, $dx, $dy);
</pre>
<p>Sets itself relativ to $parent with the offset &quot;$dx,$dy&quot;.</p> <h3><b>shape()</b></h3>
<pre>        my $shape = $node-&gt;shape();
</pre>
<p>Returns the shape of the node as string, defaulting to 'rect'.</p> <h3><b>angle()</b></h3>
<pre>        my $angle = $self-&gt;rotation();
</pre>
<p>Return the node's rotation, based on the &quot;rotate&quot; attribute, and in case this is relative, on the node's flow.</p> <h3><b>flow()</b></h3>
<pre>        my $flow = $node-&gt;flow();
</pre>
<p>Returns the outgoing flow for this node as absolute direction in degrees.</p>
<p>The value is computed from the incoming flow (or the general flow as default) and the flow attribute of this node.</p> <h3><b>_extra_params()</b></h3>
<pre>        my $extra_params = $node-&gt;_extra_params();
</pre>
<p>The return value of that method is added as extra params to the HTML tag for a node when <b>as_html()</b> is called. Returns the empty string by default, and can be overridden in subclasses. See also <b>use_class()</b>.</p>
<p>Overridden method should return a text with a leading space, or the empty string.</p>
<p>Example:</p>

<pre>        package Graph::Easy::MyNode;
        use base qw/Graph::Easy::Node/;
        sub _extra_params
          {
          my $self = shift;
          ' ' . 'onmouseover=&quot;alert(\'' . $self-&gt;name() . '\');&quot;';
          }
        1;
</pre> <h2>EXPORT</h2>
<p>None by default.</p> <h2>SEE ALSO</h2>
<p>Graph::Easy.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2004 - 2007 by Tels &lt;http://bloodgate.com&gt;.</p>
<p>See the LICENSE file for more details.</p>
