---
title: "Graph::Easy(3)"
name: "graph-easy"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-easy/"
description: "Graph::Easy – Convert or render graphs (as ASCII, HTML, SVG or via Graphviz)"
---

<p>Graph::Easy – Convert or render graphs (as ASCII, HTML, SVG or via Graphviz)</p> <h2>SYNOPSIS</h2>
<pre><code>        use Graph::Easy;
        my $graph = Graph::Easy-&gt;new();
        # make a fresh copy of the graph
        my $new_graph = $graph-&gt;copy();
        $graph-&gt;add_edge ('Bonn', 'Berlin');
        # will not add it, since it already exists
        $graph-&gt;add_edge_once ('Bonn', 'Berlin');
        print $graph-&gt;as_ascii( );              # prints:
        # +------+     +--------+
        # | Bonn | --&gt; | Berlin |
        # +------+     +--------+
        #####################################################
        # alternatively, let Graph::Easy parse some text:
        my $graph = Graph::Easy-&gt;new( '[Bonn] -&gt; [Berlin]' );
        #####################################################
        # slightly more verbose way:
        my $graph = Graph::Easy-&gt;new();
        my $bonn = $graph-&gt;add_node('Bonn');
        $bonn-&gt;set_attribute('border', 'solid 1px black');
        my $berlin = $graph-&gt;add_node('Berlin');
        $graph-&gt;add_edge ($bonn, $berlin);
        print $graph-&gt;as_ascii( );
        # You can use plain scalars as node names and for the edge label:
        $graph-&gt;add_edge ('Berlin', 'Frankfurt', 'via train');
        # adding edges with attributes:
        my $edge = Graph::Easy::Edge-&gt;new();
        $edge-&gt;set_attributes( {
                label =&gt; 'train',
                style =&gt; 'dotted',
                color =&gt; 'red',
        } );
        # now with the optional edge object
        $graph-&gt;add_edge ($bonn, $berlin, $edge);
        # raw HTML section
        print $graph-&gt;as_html( );
        # complete HTML page (with CSS)
        print $graph-&gt;as_html_file( );
        # Other possibilities:
        # SVG (possible after you installed Graph::Easy::As_svg):
        print $graph-&gt;as_svg( );
        # Graphviz:
        my $graphviz = $graph-&gt;as_graphviz();
        open $DOT, '|dot -Tpng -o graph.png' or die ("Cannot open pipe to dot: $!");
        print $DOT $graphviz;
        close $DOT;
        # Please see also the command line utility 'graph-easy'</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Graph::Easy&quot; lets you generate graphs consisting of various shaped nodes connected by edges (with optional labels).</p>
<p>It can read and write graphs in a variety of formats, as well as render them via its own grid-based layouter.</p>
<p>Since the layouter works on a grid (manhattan layout), the output is most useful for flow charts, network diagrams, or hierarchy trees.</p> <h3>Input</h3>
<p>Apart from driving the module with Perl code, you can also use &quot;Graph::Easy::Parser&quot; to parse graph descriptions like:</p>

<pre>        [ Bonn ]      --&gt; [ Berlin ]
        [ Frankfurt ] &lt;=&gt; [ Dresden ]
        [ Bonn ]      --  [ Frankfurt ]
</pre>
<p>See the &quot;EXAMPLES&quot; section below for how this might be rendered.</p> <h3>Creating graphs</h3>
<p>First, create a graph object:</p>

<pre>        my $graph = Graph::Easy-&gt;new();
</pre>
<p>Then add a node to it:</p>

<pre>        my $node = $graph-&gt;add_node('Koblenz');
</pre>
<p>Don't worry, adding the node again will do nothing:</p>

<pre>        $node = $graph-&gt;add_node('Koblenz');
</pre>
<p>You can get back a node by its name with &quot;node()&quot;:</p>

<pre>        $node = $graph-&gt;node('Koblenz');
</pre>
<p>You can either add another node:</p>

<pre>        my $second = $graph-&gt;node('Frankfurt');
</pre>
<p>Or add an edge straight-away:</p>

<pre>        my ($first,$second,$edge) = $graph-&gt;add_edge('Mainz','Ulm');
</pre>
<p>Adding the edge the second time creates another edge from 'Mainz' to 'Ulm':</p>

<pre>        my $other_edge;
         ($first,$second,$other_edge) = $graph-&gt;add_edge('Mainz','Ulm');
</pre>
<p>This can be avoided by using &quot;add_edge_once()&quot;:</p>

<pre>        my $edge = $graph-&gt;add_edge_once('Mainz','Ulm');
        if (defined $edge)
          {
          # the first time the edge was added, do something with it
          $edge-&gt;set_attribute('color','blue');
          }
</pre>
<p>You can set attributes on nodes and edges:</p>

<pre>        $node-&gt;attribute('fill', 'yellow');
        $edge-&gt;attribute('label', 'train');
</pre>
<p>It is possible to add an edge with a label:</p>

<pre>        $graph-&gt;add_edge('Cottbus', 'Berlin', 'my label');
</pre>
<p>You can also add self-loops:</p>

<pre>        $graph-&gt;add_edge('Bremen','Bremen');
</pre>
<p>Adding multiple nodes is easy:</p>

<pre>        my ($bonn,$rom) = Graph::Easy-&gt;add_nodes('Bonn','Rom');
</pre>
<p>You can also have subgraphs (these are called groups):</p>

<pre>        my ($group) = Graph::Easy-&gt;add_group('Cities');
</pre>
<p>Only nodes can be part of a group, edges are automatically considered to be in the group if they lead from one node inside the group to another node in the same group. There are multiple ways to add one or more nodes into a group:</p>

<pre>        $group-&gt;add_member($bonn);
        $group-&gt;add_node($rom);
        $group-&gt;add_nodes($rom,$bonn);
</pre>
<p>For more options please see the online manual: &lt;http://bloodgate.com/perl/graph/manual/&gt; .</p> <h3>Output</h3>
<p>The output can be done in various styles:</p>
<dl> 
<dt>ASCII ART</dt> 
<dd>Uses things like &quot;+&quot;, &quot;-&quot; &quot;&lt;&quot; and &quot;|&quot; to render the boxes.</dd> 
<dt>BOXART</dt> 
<dd>Uses Unicode box art drawing elements to output the graph.</dd> 
<dt>HTML</dt> 
<dd>HTML tables with CSS making everything &quot;pretty&quot;.</dd> 
<dt>SVG</dt> 
<dd>Creates a Scalable Vector Graphics output.</dd> 
<dt>Graphviz</dt> 
<dd>Creates graphviz code that can be feed to 'dot', 'neato' or similar programs.</dd> 
<dt>GraphML</dt> 
<dd>Creates a textual description of the graph in the GraphML format.</dd> 
<dt>GDL/VCG</dt> 
<dd>Creates a textual description of the graph in the VCG or GDL (Graph Description Language) format.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following examples are given in the simple text format that is understood by Graph::Easy::Parser.</p>
<p>You can also see many more examples at:</p>
<p>&lt;http://bloodgate.com/perl/graph/&gt;</p> <h3>One node</h3>
<p>The most simple graph (apart from the empty one :) is a graph consisting of only one node:</p>

<pre>        [ Dresden ]
</pre> <h3>Two nodes</h3>
<p>A simple graph consisting of two nodes, linked together by a directed edge:</p>

<pre>        [ Bonn ] -&gt; [ Berlin ]
</pre> <h3>Three nodes</h3>
<p>A graph consisting of three nodes, and both are linked from the first:</p>

<pre>        [ Bonn ] -&gt; [ Berlin ]
        [ Bonn ] -&gt; [ Hamburg ]
</pre> <h3>Three nodes in a chain</h3>
<p>A graph consisting of three nodes, showing that you can chain connections together:</p>

<pre>        [ Bonn ] -&gt; [ Berlin ] -&gt; [ Hamburg ]
</pre> <h3>Two not connected graphs</h3>
<p>A graph consisting of two separate parts, both of them not connected to each other:</p>

<pre>        [ Bonn ] -&gt; [ Berlin ]
        [ Freiburg ] -&gt; [ Hamburg ]
</pre> <h3>Three nodes, interlinked</h3>
<p>A graph consisting of three nodes, and two of the are connected from the first node:</p>

<pre>        [ Bonn ] -&gt; [ Berlin ]
        [ Berlin ] -&gt; [ Hamburg ]
        [ Bonn ] -&gt; [ Hamburg ]
</pre> <h3>Different edge styles</h3>
<p>A graph consisting of a couple of nodes, linked with the different possible edge styles.</p>

<pre>        [ Bonn ] &lt;-&gt; [ Berlin ]         # bidirectional
        [ Berlin ] ==&gt; [ Rostock ]      # double
        [ Hamburg ] ..&gt; [ Altona ]      # dotted
        [ Dresden ] - &gt; [ Bautzen ]     # dashed
        [ Leipzig ] ~~&gt; [ Kirchhain ]   # wave
        [ Hof ] .-&gt; [ Chemnitz ]        # dot-dash
        [ Magdeburg ] &lt;=&gt; [ Ulm ]       # bidrectional, double etc
        [ Magdeburg ] -- [ Ulm ]        # arrow-less edge
</pre>
<p>More examples at: &lt;http://bloodgate.com/perl/graph/&gt;</p> <h2>ANIMATION SUPPORT</h2>
<p><b>Note: Animations are not yet implemented!</b></p>
<p>It is possible to add animations to a graph. This is done by adding <i>steps</i> via the pseudo-class &quot;step&quot;:</p>

<pre>        step.0 {
          target: Bonn;         # find object with id=Bonn, or
                                # if this fails, the node named
                                # &quot;Bonn&quot;.
          animate: fill:        # animate this attribute
          from: yellow;         # start value (0% of duration)
          via: red;             # at 50% of the duration
          to: yellow;           # and 100% of duration
          wait: 0;              # after triggering, wait so many seconds
          duration: 5;          # entire time to go from &quot;from&quot; to &quot;to&quot;
          trigger: onload;      # when to trigger this animation
          repeat: 2;            # how often to repeat (&quot;2&quot; means two times)
                                # also &quot;infinite&quot;, then &quot;next&quot; will be ignored
          next: 1;              # which step to take after repeat is up
        }
        step.1 {
          from: white;          # set to white
          to: white;
          duration: 0.1;        # 100ms
          next: 0;              # go back to step.0
        }
</pre>
<p>Here two steps are created, <i>0</i> and <i>1</i> and the animation will be going like this:</p>

<pre>                               0.1s
                             +-------------------------------+
                             v                               |
        +--------+  0s   +--------+  5s   +--------+  5s   +--------+
        | onload | ----&gt; | step.0 | ----&gt; | step.0 | ----&gt; | step.1 |
        +--------+       +--------+       +--------+       +--------+
</pre>
<p>You can generate a a graph with the animation flow via &quot;animation_as_graph()&quot;.</p> <h3>Output</h3>
<p>Currently no output formats supports animations yet.</p> <h2>METHODS</h2>
<p>&quot;Graph::Easy&quot; supports the following methods:</p> <h3><b>new()</b></h3>
<pre>        use Graph::Easy;
        my $graph = Graph::Easy-&gt;new( );
</pre>
<p>Creates a new, empty &quot;Graph::Easy&quot; object.</p>
<p>Takes optional a hash reference with a list of options. The following are valid options:</p>

<pre>        debug                   if true, enables debug output
        timeout                 timeout (in seconds) for the layouter
        fatal_errors            wrong attributes are fatal errors, default: true
        strict                  test attribute names for being valid, default: true
        undirected              create an undirected graph, default: false
</pre> <h3><b>copy()</b></h3>
<pre>    my $copy = $graph-&gt;copy( );
</pre>
<p>Create a copy of this graph and return it as a new Graph::Easy object.</p> <h3><b>error()</b></h3>
<pre>        my $error = $graph-&gt;error();
</pre>
<p>Returns the last error or '' for none. Optionally, takes an error message to be set.</p>

<pre>        $graph-&gt;error( 'Expected Foo, but found Bar.' );
</pre>
<p>See <b>warn()</b> on how to catch error messages. See also <b>non_fatal_errors()</b> on how to turn errors into warnings.</p> <h3><b>warn()</b></h3>
<pre>        my $warning = $graph-&gt;warn();
</pre>
<p>Returns the last warning or '' for none. Optionally, takes a warning message to be output to STDERR:</p>

<pre>        $graph-&gt;warn( 'Expected Foo, but found Bar.' );
</pre>
<p>If you want to catch warnings from the layouter, enable catching of warnings or errors:</p>

<pre>        $graph-&gt;catch_messages(1);
        # Or individually:
        # $graph-&gt;catch_warnings(1);
        # $graph-&gt;catch_errors(1);
        # something which warns or throws an error:
        ...
        if ($graph-&gt;error())
          {
          my @errors = $graph-&gt;errors();
          }
        if ($graph-&gt;warning())
          {
          my @warnings = $graph-&gt;warnings();
          }
</pre>
<p>See Graph::Easy::Base for more details on error/warning message capture.</p> <h3><b>add_edge()</b></h3>
<pre>        my ($first, $second, $edge) = $graph-&gt;add_edge( 'node 1', 'node 2');
</pre> <h3><b>add_edge()</b></h3>
<pre>        my ($first, $second, $edge) = $graph-&gt;add_edge( 'node 1', 'node 2');
        my $edge = $graph-&gt;add_edge( $x, $y, $edge);
        $graph-&gt;add_edge( $x, $y);
</pre>
<p>Add an edge between nodes X and Y. The optional edge object defines the style of the edge, if not present, a default object will be used.</p>
<p>When called in scalar context, will return $edge. In array/list context it will return the two nodes and the edge object.</p>
<p>$x and $y should be either plain scalars with the names of the nodes, or objects of Graph::Easy::Node, while the optional $edge should be Graph::Easy::Edge.</p>
<p>Note: &quot;Graph::Easy&quot; graphs are multi-edged, and adding the same edge twice will result in two edges going from $x to $y! See &quot;add_edge_once()&quot; on how to avoid that.</p>
<p>You can also use &quot;edge()&quot; to check whether an edge from X to Y already exists in the graph.</p> <h3><b>add_edge_once()</b></h3>
<pre>        my ($first, $second, $edge) = $graph-&gt;add_edge_once( 'node 1', 'node 2');
        my $edge = $graph-&gt;add_edge_once( $x, $y, $edge);
        $graph-&gt;add_edge_once( $x, $y);
        if (defined $edge)
          {
          # got added once, so do something with it
          $edge-&gt;set_attribute('label','unique');
          }
</pre>
<p>Adds an edge between nodes X and Y, unless there exists already an edge between these two nodes. See &quot;add_edge()&quot;.</p>
<p>Returns undef when an edge between X and Y already exists.</p>
<p>When called in scalar context, will return $edge. In array/list context it will return the two nodes and the edge object.</p> <h3><b>flip_edges()</b></h3>
<pre>        my $graph = Graph::Easy-&gt;new();
        $graph-&gt;add_edge('Bonn','Berlin');
        $graph-&gt;add_edge('Berlin','Bonn');
        print $graph-&gt;as_ascii();
        #   +--------------+
        #   v              |
        # +--------+     +------+
        # | Berlin | --&gt; | Bonn |
        # +--------+     +------+
        $graph-&gt;flip_edges('Bonn', 'Berlin');
        print $graph-&gt;as_ascii();
        #   +--------------+
        #   |              v
        # +--------+     +------+
        # | Berlin | --&gt; | Bonn |
        # +--------+     +------+
</pre>
<p>Turn around (transpose) all edges that are going from the first node to the second node.</p> <h3><b>add_node()</b></h3>
<pre>        my $node = $graph-&gt;add_node( 'Node 1' );
        # or if you already have a Graph::Easy::Node object:
        $graph-&gt;add_node( $x );
</pre>
<p>Add a single node X to the graph. $x should be either a &quot;Graph::Easy::Node&quot; object, or a unique name for the node. Will do nothing if the node already exists in the graph.</p>
<p>It returns an Graph::Easy::Node object.</p> <h3><b>add_anon_node()</b></h3>
<pre>        my $anon_node = $graph-&gt;add_anon_node( );
</pre>
<p>Creates a single, anonymous node and adds it to the graph, returning the &quot;Graph::Easy::Node::Anon&quot; object.</p>
<p>The created node is equal to one created via &quot; [ ] &quot; in the Graph::Easy text description.</p> <h3><b>add_nodes()</b></h3>
<pre>        my @nodes = $graph-&gt;add_nodes( 'Node 1', 'Node 2' );
</pre>
<p>Add all the given nodes to the graph. The arguments should be either a &quot;Graph::Easy::Node&quot; object, or a unique name for the node. Will do nothing if the node already exists in the graph.</p>
<p>It returns a list of Graph::Easy::Node objects.</p> <h3><b>rename_node()</b></h3>
<pre>        $node = $graph-&gt;rename_node($node, $new_name);
</pre>
<p>Changes the name of a node. If the passed node is not part of this graph or just a string, it will be added with the new name to this graph.</p>
<p>If the node was part of another graph, it will be deleted there and added to this graph with the new name, effectively moving the node from the old to the new graph and renaming it at the same time.</p> <h3><b>del_node()</b></h3>
<pre>        $graph-&gt;del_node('Node name');
        $graph-&gt;del_node($node);
</pre>
<p>Delete the node with the given name from the graph.</p> <h3><b>del_edge()</b></h3>
<pre>        $graph-&gt;del_edge($edge);
</pre>
<p>Delete the given edge object from the graph. You can use &quot;edge()&quot; to find an edge from Node A to B:</p>

<pre>        $graph-&gt;del_edge( $graph-&gt;edge('A','B') );
</pre> <h3><b>merge_nodes()</b></h3>
<pre>        $graph-&gt;merge_nodes( $first_node, $second_node );
        $graph-&gt;merge_nodes( $first_node, $second_node, $joiner );
</pre>
<p>Merge two nodes. Will delete all connections between the two nodes, then move over any connection to/from the second node to the first, then delete the second node from the graph.</p>
<p>Any attributes on the second node will be lost.</p>
<p>If present, the optional $joiner argument will be used to join the label of the second node to the label of the first node. If not present, the label of the second node will be dropped along with all the other attributes:</p>

<pre>        my $graph = Graph::Easy-&gt;new('[A]-&gt;[B]-&gt;[C]-&gt;[D]');
        # this produces &quot;[A]-&gt;[C]-&gt;[D]&quot;
        $graph-&gt;merge_nodes( 'A', 'B' );
        # this produces &quot;[A C]-&gt;[D]&quot;
        $graph-&gt;merge_nodes( 'A', 'C', ' ' );
        # this produces &quot;[A C \n D]&quot;, note single quotes on the third argument!
        $graph-&gt;merge_nodes( 'A', 'C', ' \n ' );
</pre> <h3><b>get_attribute()</b></h3>
<pre>        my $value = $graph-&gt;get_attribute( $class, $name );
</pre>
<p>Return the value of attribute $name from class $class.</p>
<p>Example:</p>

<pre>        my $color = $graph-&gt;attribute( 'node', 'color' );
</pre>
<p>You can also call all the various attribute related methods on members of the graph directly, for instance:</p>

<pre>        $node-&gt;get_attribute('label');
        $edge-&gt;get_attribute('color');
        $group-&gt;get_attribute('fill');
</pre> <h3><b>attribute()</b></h3>
<pre>        my $value = $graph-&gt;attribute( $class, $name );
</pre>
<p>Is an alias for get_attribute.</p> <h3><b>color_attribute()</b></h3>
<pre>        # returns f.i. #ff0000
        my $color = $graph-&gt;get_color_attribute( 'node', 'color' );
</pre>
<p>Just like <b>get_attribute()</b>, but only for colors, and returns them as hex, using the current colorscheme.</p> <h3><b>get_color_attribute()</b></h3>
<p>Is an alias for <b>color_attribute()</b>.</p> <h3><b>get_attributes()</b></h3>
<pre>        my $att = $object-&gt;get_attributes();
</pre>
<p>Return all effective attributes on this object (graph/node/group/edge) as an anonymous hash ref. This respects inheritance and default values.</p>
<p>Note that this does not include custom attributes.</p>
<p>See also get_custom_attributes and <b>raw_attributes()</b>.</p> <h3><b>get_custom_attributes()</b></h3>
<pre>        my $att = $object-&gt;get_custom_attributes();
</pre>
<p>Return all the custom attributes on this object (graph/node/group/edge) as an anonymous hash ref.</p> <h3><b>custom_attributes()</b></h3>
<pre>        my $att = $object-&gt;custom_attributes();
</pre>
<p>&quot;custom_attributes()&quot; is an alias for get_custom_attributes.</p> <h3><b>raw_attributes()</b></h3>
<pre>        my $att = $object-&gt;raw_attributes();
</pre>
<p>Return all set attributes on this object (graph, node, group or edge) as an anonymous hash ref. Thus you get all the locally active attributes for this object.</p>
<p>Inheritance is respected, e.g. attributes that have the value &quot;inherit&quot; and are inheritable, will be inherited from the base class.</p>
<p>But default values for unset attributes are skipped. Here is an example:</p>

<pre>        node { color: red; }
        [ A ] { class: foo; color: inherit; }
</pre>
<p>This will return:</p>

<pre>        { class =&gt; foo, color =&gt; red }
</pre>
<p>As you can see, attributes like &quot;background&quot; etc. are not included, while the color value was inherited properly.</p>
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
<p>See also <b>raw_attribute()</b>.</p> <h3><b>raw_attribute()</b></h3>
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
<p>If the attribute is not set on the object, returns &quot;undef&quot;.</p> <h3><b>raw_attributes()</b></h3>
<pre>        my $att = $object-&gt;raw_attributes();
</pre>
<p>Returns a hash with all the raw attributes of that object. Attributes that are no set on the object itself, but on the class this object belongs to are <b>not</b> included.</p>
<p>This method respects inheritance, so an attribute value of 'inherit' on an object will make the method return the inherited value.</p> <h3><b>set_attribute()</b></h3>
<pre>        # Set the attribute on the given class.
        $graph-&gt;set_attribute( $class, $name, $val );
        # Set the attribute on the graph itself. This is synonymous
        # to using 'graph' as class in the form above.
        $graph-&gt;set_attribute( $name, $val );
</pre>
<p>Sets a given attribute named $name to the new value $val in the class specified in $class.</p>
<p>Example:</p>

<pre>        $graph-&gt;set_attribute( 'graph', 'gid', '123' );
</pre>
<p>The class can be one of &quot;graph&quot;, &quot;edge&quot;, &quot;node&quot; or &quot;group&quot;. The last three can also have subclasses like in &quot;node.subclassname&quot;.</p>
<p>You can also call the various attribute related methods on members of the graph directly, for instance:</p>

<pre>        $node-&gt;set_attribute('label', 'my node');
        $edge-&gt;set_attribute('color', 'red');
        $group-&gt;set_attribute('fill', 'green');
</pre> <h3><b>set_attributes()</b></h3>
<pre>        $graph-&gt;set_attributes( $class, $att );
</pre>
<p>Given a class name in $class and a hash of mappings between attribute names and values in $att, will set all these attributes.</p>
<p>The class can be one of &quot;graph&quot;, &quot;edge&quot;, &quot;node&quot; or &quot;group&quot;. The last three can also have subclasses like in &quot;node.subclassname&quot;.</p>
<p>Example:</p>

<pre>        $graph-&gt;set_attributes( 'node', { color =&gt; 'red', background =&gt; 'none' } );
</pre> <h3><b>del_attribute()</b></h3>
<pre>        $graph-&gt;del_attribute('border');
</pre>
<p>Delete the attribute with the given name from the object.</p>
<p>You can also call the various attribute related methods on members of the graph directly, for instance:</p>

<pre>        $node-&gt;del_attribute('label');
        $edge-&gt;del_attribute('color');
        $group-&gt;del_attribute('fill');
</pre> <h3><b>unquote_attribute()</b></h3>
<pre>        # returns '&quot;Hello World!&quot;'
        my $value = $self-&gt;unquote_attribute('node','label','&quot;Hello World!&quot;');
        # returns 'red'
        my $color = $self-&gt;unquote_attribute('node','color','&quot;red&quot;');
</pre>
<p>Return the attribute unquoted except for labels and titles, that is it removes double quotes at the start and the end of the string, unless these are escaped with a backslash.</p> <h3><b>border_attribute()</b></h3>
<pre>        my $border = $graph-&gt;border_attribute();
</pre>
<p>Return the combined border attribute like &quot;1px solid red&quot; from the border(style|color|width) attributes.</p> <h3><b>split_border_attributes()</b></h3>
<pre>        my ($style,$width,$color) = $graph-&gt;split_border_attribute($border);
</pre>
<p>Split the border attribute (like &quot;1px solid red&quot;) into the three different parts.</p> <h3><b>quoted_comment()</b></h3>
<pre>        my $cmt = $node-&gt;comment();
</pre>
<p>Comment of this object, quoted suitable as to be embedded into HTML/SVG. Returns the empty string if this object doesn't have a comment set.</p> <h3><b>flow()</b></h3>
<pre>        my $flow = $graph-&gt;flow();
</pre>
<p>Returns the flow of the graph, as absolute number in degress.</p> <h3><b>source_nodes()</b></h3>
<pre>        my @roots = $graph-&gt;source_nodes();
</pre>
<p>Returns all nodes that have only outgoing edges, e.g. are the root of a tree, in no particular order.</p>
<p>Isolated nodes (no edges at all) will <b>not</b> be included, see <b>predecessorless_nodes()</b> to get these, too.</p>
<p>In scalar context, returns the number of source nodes.</p> <h3><b>predecessorless_nodes()</b></h3>
<pre>        my @roots = $graph-&gt;predecessorless_nodes();
</pre>
<p>Returns all nodes that have no incoming edges, regardless of whether they have outgoing edges or not, in no particular order.</p>
<p>Isolated nodes (no edges at all) <b>will</b> be included in the list.</p>
<p>See also <b>source_nodes()</b>.</p>
<p>In scalar context, returns the number of predecessorless nodes.</p> <h3><b>root_node()</b></h3>
<pre>        my $root = $graph-&gt;root_node();
</pre>
<p>Return the root node as Graph::Easy::Node object, if it was set with the 'root' attribute.</p> <h3><b>timeout()</b></h3>
<pre>        print $graph-&gt;timeout(), &quot; seconds timeout for layouts.\n&quot;;
        $graph-&gt;timeout(12);
</pre>
<p>Get/set the timeout for layouts in seconds. If the layout process did not finish after that time, it will be stopped and a warning will be printed.</p>
<p>The default timeout is 5 seconds.</p> <h3><b>strict()</b></h3>
<pre>        print &quot;Graph has strict checking\n&quot; if $graph-&gt;strict();
        $graph-&gt;strict(undef);          # disable strict attribute checks
</pre>
<p>Get/set the strict option. When set to a true value, all attribute names and values will be strictly checked and unknown/invalid one will be rejected.</p>
<p>This option is on by default.</p> <h3><b>type()</b></h3>
<pre>        print &quot;Graph is &quot; . $graph-&gt;type() . &quot;\n&quot;;
</pre>
<p>Returns the type of the graph as string, either &quot;directed&quot; or &quot;undirected&quot;.</p> <h3><b>layout()</b></h3>
<pre>        $graph-&gt;layout();
        $graph-&gt;layout( type =&gt; 'force', timeout =&gt; 60 );
</pre>
<p>Creates the internal structures to layout the graph.</p>
<p>This method will be called automatically when you call any of the &quot;as_FOO&quot; methods or &quot;output()&quot; as described below.</p>
<p>The options are:</p>

<pre>        type            the type of the layout, possible values:
                        'force'         - force based layouter
                        'adhoc'         - the default layouter
        timeout         timeout in seconds
</pre>
<p>See also: <b>timeout()</b>.</p> <h3><b>output_format()</b></h3>
<pre>        $graph-&gt;output_format('html');
</pre>
<p>Set the outputformat. One of 'html', 'ascii', 'graphviz', 'svg' or 'txt'. See also <b>output()</b>.</p> <h3><b>output()</b></h3>
<pre>        my $out = $graph-&gt;output();
</pre>
<p>Output the graph in the format set by &quot;output_format()&quot;.</p> <h3><b>as_ascii()</b></h3>
<pre>        print $graph-&gt;as_ascii();
</pre>
<p>Return the graph layout in ASCII art, in utf-8.</p> <h3><b>as_ascii_file()</b></h3>
<pre>        print $graph-&gt;as_ascii_file();
</pre>
<p>Is an alias for as_ascii.</p> <h3><b>as_ascii_html()</b></h3>
<pre>        print $graph-&gt;as_ascii_html();
</pre>
<p>Return the graph layout in ASCII art, suitable to be embedded into an HTML page. Basically it wraps the output from <b>as_ascii()</b> into &quot;&lt;pre&gt; &lt;/pre&gt;&quot; and inserts real HTML links. The returned string is in utf-8.</p> <h3><b>as_boxart()</b></h3>
<pre>        print $graph-&gt;as_box();
</pre>
<p>Return the graph layout as box drawing using Unicode characters (in utf-8, as always).</p> <h3><b>as_boxart_file()</b></h3>
<pre>        print $graph-&gt;as_boxart_file();
</pre>
<p>Is an alias for &quot;as_box&quot;.</p> <h3><b>as_boxart_html()</b></h3>
<pre>        print $graph-&gt;as_boxart_html();
</pre>
<p>Return the graph layout as box drawing using Unicode characters, as chunk that can be embedded into an HTML page.</p>
<p>Basically it wraps the output from <b>as_boxart()</b> into &quot;&lt;pre&gt; &lt;/pre&gt;&quot; and inserts real HTML links. The returned string is in utf-8.</p> <h3><b>as_boxart_html_file()</b></h3>
<pre>        print $graph-&gt;as_boxart_html_file();
</pre>
<p>Return the graph layout as box drawing using Unicode characters, as a full HTML page complete with header and footer.</p> <h3><b>as_html()</b></h3>
<pre>        print $graph-&gt;as_html();
</pre>
<p>Return the graph layout as HTML section. See <b>css()</b> to get the CSS section to go with that HTML code. If you want a complete HTML page then use <b>as_html_file()</b>.</p> <h3><b>as_html_page()</b></h3>
<pre>        print $graph-&gt;as_html_page();
</pre>
<p>Is an alias for &quot;as_html_file&quot;.</p> <h3><b>as_html_file()</b></h3>
<pre>        print $graph-&gt;as_html_file();
</pre>
<p>Return the graph layout as HTML complete with headers, CSS section and footer. Can be viewed in the browser of your choice.</p> <h3><b>add_group()</b></h3>
<pre>        my $group = $graph-&gt;add_group('Group name');
</pre>
<p>Add a group to the graph and return it as Graph::Easy::Group object.</p> <h3><b>group()</b></h3>
<pre>        my $group = $graph-&gt;group('Name');
</pre>
<p>Returns the group with the name &quot;Name&quot; as Graph::Easy::Group object.</p> <h3><b>rename_group()</b></h3>
<pre>        $group = $graph-&gt;rename_group($group, $new_name);
</pre>
<p>Changes the name of the given group. If the passed group is not part of this graph or just a string, it will be added with the new name to this graph.</p>
<p>If the group was part of another graph, it will be deleted there and added to this graph with the new name, effectively moving the group from the old to the new graph and renaming it at the same time.</p> <h3><b>groups()</b></h3>
<pre>        my @groups = $graph-&gt;groups();
</pre>
<p>Returns the groups of the graph as Graph::Easy::Group objects, in arbitrary order.</p> <h3><b>groups_within()</b></h3>
<pre>        # equivalent to $graph-&gt;groups():
        my @groups = $graph-&gt;groups_within();           # all
        my @toplevel_groups = $graph-&gt;groups_within(0); # level 0 only
</pre>
<p>Return the groups that are inside this graph, up to the specified level, in arbitrary order.</p>
<p>The default level is -1, indicating no bounds and thus all contained groups are returned.</p>
<p>A level of 0 means only the direct children, and hence only the toplevel groups will be returned. A level 1 means the toplevel groups and their toplevel children, and so on.</p> <h3><b>anon_groups()</b></h3>
<pre>        my $anon_groups = $graph-&gt;anon_groups();
</pre>
<p>In scalar context, returns the number of anon groups (aka Graph::Easy::Group::Anon) the graph has.</p>
<p>In list context, returns all anon groups as objects, in arbitrary order.</p> <h3><b>del_group()</b></h3>
<pre>        $graph-&gt;del_group($name);
</pre>
<p>Delete the group with the given name.</p> <h3><b>edges()</b>, <b>edges_within()</b></h3>
<pre>        my @edges = $graph-&gt;edges();
</pre>
<p>Returns the edges of the graph as Graph::Easy::Edge objects, in arbitrary order.</p>
<p><b>edges_within()</b> is an alias for &quot;edges()&quot;.</p> <h3><b>is_simple_graph()</b>, <b>is_simple()</b></h3>
<pre>        if ($graph-&gt;is_simple())
          {
          }
</pre>
<p>Returns true if the graph does not have multiedges, e.g. if it does not have more than one edge going from any node to any other node or group.</p>
<p>Since this method has to look at all edges, it is costly in terms of both CPU and memory.</p> <h3><b>is_directed()</b></h3>
<pre>        if ($graph-&gt;is_directed())
          {
          }
</pre>
<p>Returns true if the graph is directed.</p> <h3><b>is_undirected()</b></h3>
<pre>        if ($graph-&gt;is_undirected())
          {
          }
</pre>
<p>Returns true if the graph is undirected.</p> <h3><b>parent()</b></h3>
<pre>        my $parent = $graph-&gt;parent();
</pre>
<p>Returns the parent graph, for graphs this is undef.</p> <h3><b>label()</b></h3>
<pre>        my $label = $graph-&gt;label();
</pre>
<p>Returns the label of the graph.</p> <h3><b>title()</b></h3>
<pre>        my $title = $graph-&gt;title();
</pre>
<p>Returns the (mouseover) title of the graph.</p> <h3><b>link()</b></h3>
<pre>        my $link = $graph-&gt;link();
</pre>
<p>Return a potential link (for the graphs label), build from the attributes &quot;linkbase&quot; and &quot;link&quot; (or autolink). Returns '' if there is no link.</p> <h3><b>as_graphviz()</b></h3>
<pre>        print $graph-&gt;as_graphviz();
</pre>
<p>Return the graph as graphviz code, suitable to be feed to a program like &quot;dot&quot; etc.</p> <h3><b>as_graphviz_file()</b></h3>
<pre>        print $graph-&gt;as_graphviz_file();
</pre>
<p>Is an alias for <b>as_graphviz()</b>.</p> <h3><b>angle()</b></h3>
<pre>        my $degrees = Graph::Easy-&gt;angle( 'south' );
        my $degrees = Graph::Easy-&gt;angle( 120 );
</pre>
<p>Check an angle for being valid and return a value between -359 and 359 degrees. The special values &quot;south&quot;, &quot;north&quot;, &quot;west&quot;, &quot;east&quot;, &quot;up&quot; and &quot;down&quot; are also valid and converted to degrees.</p> <h3><b>nodes()</b></h3>
<pre>        my $nodes = $graph-&gt;nodes();
</pre>
<p>In scalar context, returns the number of nodes/vertices the graph has.</p>
<p>In list context, returns all nodes as objects, in arbitrary order.</p> <h3><b>anon_nodes()</b></h3>
<pre>        my $anon_nodes = $graph-&gt;anon_nodes();
</pre>
<p>In scalar context, returns the number of anon nodes (aka Graph::Easy::Node::Anon) the graph has.</p>
<p>In list context, returns all anon nodes as objects, in arbitrary order.</p> <h3><b>html_page_header()</b></h3>
<pre>        my $header = $graph-&gt;html_page_header();
        my $header = $graph-&gt;html_page_header($css);
</pre>
<p>Return the header of an HTML page. Used together with html_page_footer by as_html_page to construct a complete HTML page.</p>
<p>Takes an optional parameter with the CSS styles to be inserted into the header. If $css is not defined, embedds the result of &quot;$self-&gt;css()&quot;.</p> <h3><b>html_page_footer()</b></h3>
<pre>        my $footer = $graph-&gt;html_page_footer();
</pre>
<p>Return the footer of an HTML page. Used together with html_page_header by as_html_page to construct a complete HTML page.</p> <h3><b>css()</b></h3>
<pre>        my $css = $graph-&gt;css();
</pre>
<p>Return CSS code for that graph. See <b>as_html()</b>.</p> <h3><b>as_txt()</b></h3>
<pre>        print $graph-&gt;as_txt();
</pre>
<p>Return the graph as a normalized textual representation, that can be parsed with Graph::Easy::Parser back to the same graph.</p>
<p>This does not call <b>layout()</b> since the actual text representation is just a dump of the graph.</p> <h3><b>as_txt_file()</b></h3>
<pre>        print $graph-&gt;as_txt_file();
</pre>
<p>Is an alias for <b>as_txt()</b>.</p> <h3><b>as_svg()</b></h3>
<pre>        print $graph-&gt;as_svg();
</pre>
<p>Return the graph as SVG (Scalable Vector Graphics), which can be embedded into HTML pages. You need to install Graph::Easy::As_svg first to make this work.</p>
<p>See also <b>as_svg_file()</b>.</p>
<p><b>Note:</b> You need Graph::Easy::As_svg installed for this to work!</p> <h3><b>as_svg_file()</b></h3>
<pre>        print $graph-&gt;as_svg_file();
</pre>
<p>Returns SVG just like &quot;as_svg()&quot;, but this time as standalone SVG, suitable for storing it in a file and referencing it externally.</p>
<p>After calling &quot;as_svg_file()&quot; or &quot;as_svg()&quot;, you can retrieve some SVG information, notable &quot;width&quot; and &quot;height&quot; via &quot;svg_information&quot;.</p>
<p><b>Note:</b> You need Graph::Easy::As_svg installed for this to work!</p> <h3><b>svg_information()</b></h3>
<pre>        my $info = $graph-&gt;svg_information();
        print &quot;Size: $info-&gt;{width}, $info-&gt;{height}\n&quot;;
</pre>
<p>Return information about the graph created by the last &quot;as_svg()&quot; or &quot;as_svg_file()&quot; call.</p>
<p>The following fields are set:</p>

<pre>        width           width of the SVG in pixels
        height          height of the SVG in pixels
</pre>
<p><b>Note:</b> You need Graph::Easy::As_svg installed for this to work!</p> <h3><b>as_vcg()</b></h3>
<pre>        print $graph-&gt;as_vcg();
</pre>
<p>Return the graph as VCG text. VCG is a subset of GDL (Graph Description Language).</p>
<p>This does not call <b>layout()</b> since the actual text representation is just a dump of the graph.</p> <h3><b>as_vcg_file()</b></h3>
<pre>        print $graph-&gt;as_vcg_file();
</pre>
<p>Is an alias for <b>as_vcg()</b>.</p> <h3><b>as_gdl()</b></h3>
<pre>        print $graph-&gt;as_gdl();
</pre>
<p>Return the graph as GDL (Graph Description Language) text. GDL is a superset of VCG.</p>
<p>This does not call <b>layout()</b> since the actual text representation is just a dump of the graph.</p> <h3><b>as_gdl_file()</b></h3>
<pre>        print $graph-&gt;as_gdl_file();
</pre>
<p>Is an alias for <b>as_gdl()</b>.</p> <h3><b>as_graphml()</b></h3>
<pre>        print $graph-&gt;as_graphml();
</pre>
<p>Return the graph as a GraphML representation.</p>
<p>This does not call <b>layout()</b> since the actual text representation is just a dump of the graph.</p>
<p>The output contains only the set attributes, e.g. default attribute values are not specifically mentioned. The attribute names and values are the in the format that &quot;Graph::Easy&quot; defines.</p> <h3><b>as_graphml_file()</b></h3>
<pre>        print $graph-&gt;as_graphml_file();
</pre>
<p>Is an alias for <b>as_graphml()</b>.</p> <h3><b>sorted_nodes()</b></h3>
<pre>        my $nodes =
         $graph-&gt;sorted_nodes( );               # default sort on 'id'
        my $nodes =
         $graph-&gt;sorted_nodes( 'name' );        # sort on 'name'
        my $nodes =
         $graph-&gt;sorted_nodes( 'layer', 'id' ); # sort on 'layer', then on 'id'
</pre>
<p>In scalar context, returns the number of nodes/vertices the graph has. In list context returns a list of all the node objects (as reference), sorted by their attribute(s) given as arguments. The default is 'id', e.g. their internal ID number, which amounts more or less to the order they have been inserted.</p>
<p>This routine will sort the nodes by their group first, so the requested sort order will be only valid if there are no groups or inside each group.</p> <h3><b>as_debug()</b></h3>
<pre>        print $graph-&gt;as_debug();
</pre>
<p>Return debugging information like version numbers of used modules, and a textual representation of the graph.</p>
<p>This does not call <b>layout()</b> since the actual text representation is more a dump of the graph, than a certain layout.</p> <h3><b>node()</b></h3>
<pre>        my $node = $graph-&gt;node('node name');
</pre>
<p>Return node by unique name (case sensitive). Returns undef if the node does not exist in the graph.</p> <h3><b>edge()</b></h3>
<pre>        my $edge = $graph-&gt;edge( $x, $y );
</pre>
<p>Returns the edge objects between nodes $x and $y. Both $x and $y can be either scalars with names or &quot;Graph::Easy::Node&quot; objects.</p>
<p>Returns undef if the edge does not yet exist.</p>
<p>In list context it will return all edges from $x to $y, in scalar context it will return only one (arbitrary) edge.</p> <h3><b>id()</b></h3>
<pre>        my $graph_id = $graph-&gt;id();
        $graph-&gt;id('123');
</pre>
<p>Returns the id of the graph. You can also set a new ID with this routine. The default is ''.</p>
<p>The graph's ID is used to generate unique CSS classes for each graph, in the case you want to have more than one graph in an HTML page.</p> <h3><b>seed()</b></h3>
<pre>        my $seed = $graph-&gt;seed();
        $graph-&gt;seed(2);
</pre>
<p>Get/set the random seed for the graph object. See <b>randomize()</b> for a method to set a random seed.</p>
<p>The seed is used to create random numbers for the layouter. For the same graph, the same seed will always lead to the same layout.</p> <h3><b>randomize()</b></h3>
<pre>        $graph-&gt;randomize();
</pre>
<p>Set a random seed for the graph object. See <b>seed()</b>.</p> <h3><b>debug()</b></h3>
<pre>        my $debug = $graph-&gt;debug();    # get
        $graph-&gt;debug(1);               # enable
        $graph-&gt;debug(0);               # disable
</pre>
<p>Enable, disable or read out the debug status. When the debug status is true, additional debug messages will be printed on STDERR.</p> <h3><b>score()</b></h3>
<pre>        my $score = $graph-&gt;score();
</pre>
<p>Returns the score of the graph, or undef if <b>layout()</b> has not yet been called.</p>
<p>Higher scores are better, although you cannot compare scores for different graphs. The score should only be used to compare different layouts of the same graph against each other:</p>

<pre>        my $max = undef;
        $graph-&gt;randomize();
        my $seed = $graph-&gt;seed();
        $graph-&gt;layout();
        $max = $graph-&gt;score();
        for (1..10)
          {
          $graph-&gt;randomize();                  # select random seed
          $graph-&gt;layout();                     # layout with that seed
          if ($graph-&gt;score() &gt; $max)
            {
            $max = $graph-&gt;score();             # store the new max store
            $seed = $graph-&gt;seed();             # and it's seed
            }
          }
        # redo the best layout
        if ($seed ne $graph-&gt;seed())
          {
          $graph-&gt;seed($seed);
          $graph-&gt;layout();
          }
        # output graph:
        print $graph-&gt;as_ascii();               # or as_html() etc
</pre> <h3><b>valid_attribute()</b></h3>
<pre>        my $graph = Graph::Easy-&gt;new();
        my $new_value =
          $graph-&gt;valid_attribute( $name, $value, $class );
        if (ref($new_value) eq 'ARRAY' &amp;&amp; @$new_value == 0)
          {
          # throw error
          die (&quot;'$name' is not a valid attribute name for '$class'&quot;)
                if $self-&gt;{_warn_on_unused_attributes};
          }
        elsif (!defined $new_value)
          {
          # throw error
          die (&quot;'$value' is no valid '$name' for '$class'&quot;);
          }
</pre>
<p>Deprecated, please use <b>validate_attribute()</b>.</p>
<p>Check that a &quot;$name,$value&quot; pair is a valid attribute in class $class, and returns a new value.</p>
<p>It returns an array ref if the attribute name is invalid, and undef if the value is invalid.</p>
<p>The return value can differ from the passed in value, f.i.:</p>

<pre>        print $graph-&gt;valid_attribute( 'color', 'red' );
</pre>
<p>This would print '#ff0000';</p> <h3><b>validate_attribute()</b></h3>
<pre>        my $graph = Graph::Easy-&gt;new();
        my ($rc,$new_name, $new_value) =
          $graph-&gt;validate_attribute( $name, $value, $class );
</pre>
<p>Checks a given attribute name and value (or values, in case of a value like &quot;red|green&quot;) for being valid. It returns a new attribute name (in case of &quot;font-color&quot; =&gt; &quot;fontcolor&quot;) and either a single new attribute, or a list of attribute values as array ref.</p>
<p>If $rc is defined, it is the error number:</p>

<pre>        1                       unknown attribute name
        2                       invalid attribute value
        4                       found multiple attributes, but these arent
                                allowed at this place
</pre> <h3><b>color_as_hex()</b></h3>
<pre>        my $hexred   = Graph::Easy-&gt;color_as_hex( 'red' );
        my $hexblue  = Graph::Easy-&gt;color_as_hex( '#0000ff' );
        my $hexcyan  = Graph::Easy-&gt;color_as_hex( '#f0f' );
        my $hexgreen = Graph::Easy-&gt;color_as_hex( 'rgb(0,255,0)' );
</pre>
<p>Takes a valid color name or definition (hex, short hex, or RGB) and returns the color in hex like &quot;#ff00ff&quot;.</p> <h3>color_value($color_name, $color_scheme)</h3>
<pre>        my $color = Graph::Easy-&gt;color_name( 'red' );   # #ff0000
        print Graph::Easy-&gt;color_name( '#ff0000' );     # #ff0000
        print Graph::Easy-&gt;color_name( 'snow', 'x11' );
</pre>
<p>Given a color name, returns the color in hex. See color_name for a list of possible values for the optional $color_scheme parameter.</p> <h3>color_name($color_value, $color_scheme)</h3>
<pre>        my $color = Graph::Easy-&gt;color_name( 'red' );   # red
        print Graph::Easy-&gt;color_name( '#ff0000' );     # red
        print Graph::Easy-&gt;color_name( 'snow', 'x11' );
</pre>
<p>Takes a hex color value and returns the name of the color.</p>
<p>The optional parameter is the color scheme, where the following values are possible:</p>

<pre> w3c                    (the default)
 x11                    (what graphviz uses as default)
</pre>
<p>Plus the following ColorBrewer schemes are supported, see the online manual for examples and their usage:</p>

<pre> accent3 accent4 accent5 accent6 accent7 accent8
 blues3 blues4 blues5 blues6 blues7 blues8 blues9
 brbg3 brbg4 brbg5 brbg6 brbg7 brbg8 brbg9 brbg10 brbg11
 bugn3 bugn4 bugn5 bugn6 bugn7 bugn8 bugn9 bupu3 bupu4 bupu5 bupu6 bupu7
 bupu8 bupu9
 dark23 dark24 dark25 dark26 dark27 dark28
 gnbu3 gnbu4 gnbu5 gnbu6 gnbu7 gnbu8 gnbu9
 greens3 greens4 greens5 greens6 greens7 greens8 greens9
 greys3 greys4 greys5 greys6 greys7 greys8 greys9
 oranges3 oranges4 oranges5 oranges6 oranges7 oranges8 oranges9
 orrd3 orrd4 orrd5 orrd6 orrd7 orrd8 orrd9
 paired3 paired4 paired5 paired6 paired7 paired8 paired9 paired10 paired11
 paired12
 pastel13 pastel14 pastel15 pastel16 pastel17 pastel18 pastel19
 pastel23 pastel24 pastel25 pastel26 pastel27 pastel28
 piyg3 piyg4 piyg5 piyg6 piyg7 piyg8 piyg9 piyg10 piyg11
 prgn3 prgn4 prgn5 prgn6 prgn7 prgn8 prgn9 prgn10 prgn11
 pubu3 pubu4 pubu5 pubu6 pubu7 pubu8 pubu9
 pubugn3 pubugn4 pubugn5 pubugn6 pubugn7 pubugn8 pubugn9
 puor3 puor4 puor5 puor6 puor7 puor8 puor9 puor10 puor11
 purd3 purd4 purd5 purd6 purd7 purd8 purd9
 purples3 purples4 purples5 purples6 purples7 purples8 purples9
 rdbu3 rdbu4 rdbu5 rdbu6 rdbu7 rdbu8 rdbu9 rdbu10 rdbu11
 rdgy3 rdgy4 rdgy5 rdgy6 rdgy7 rdgy8 rdgy9
 rdpu3 rdpu4 rdpu5 rdpu6 rdpu7 rdpu8 rdpu9 rdgy10 rdgy11
 rdylbu3 rdylbu4 rdylbu5 rdylbu6 rdylbu7 rdylbu8 rdylbu9 rdylbu10 rdylbu11
 rdylgn3 rdylgn4 rdylgn5 rdylgn6 rdylgn7 rdylgn8 rdylgn9 rdylgn10 rdylgn11
 reds3 reds4 reds5 reds6 reds7 reds8 reds9
 set13 set14 set15 set16 set17 set18 set19
 set23 set24 set25 set26 set27 set28
 set33 set34 set35 set36 set37 set38 set39 set310 set311 set312
 spectral3 spectral4 spectral5 spectral6 spectral7 spectral8 spectral9
 spectral10 spectral11
 ylgn3 ylgn4 ylgn5 ylgn6 ylgn7 ylgn8 ylgn9
 ylgnbu3 ylgnbu4 ylgnbu5 ylgnbu6 ylgnbu7 ylgnbu8 ylgnbu9
 ylorbr3 ylorbr4 ylorbr5 ylorbr6 ylorbr7 ylorbr8 ylorbr9
 ylorrd3 ylorrd4 ylorrd5 ylorrd6 ylorrd7 ylorrd8 ylorrd9
</pre> <h3><b>color_names()</b></h3>
<pre>        my $names = Graph::Easy-&gt;color_names();
</pre>
<p>Return a hash with name =&gt; value mapping for all known colors.</p> <h3><b>text_style()</b></h3>
<pre>        if ($graph-&gt;text_style('bold, italic'))
          {
          ...
          }
</pre>
<p>Checks the given style list for being valid.</p> <h3><b>text_styles()</b></h3>
<pre>        my $styles = $graph-&gt;text_styles();     # or $edge-&gt;text_styles() etc.
        if ($styles-&gt;{'italic'})
          {
          print 'is italic\n';
          }
</pre>
<p>Return a hash with the given text-style properties, aka 'underline', 'bold' etc.</p> <h3><b>text_styles_as_css()</b></h3>
<pre>        my $styles = $graph-&gt;text_styles_as_css();      # or $edge-&gt;...() etc.
</pre>
<p>Return the text styles as a chunk of CSS styling that can be embedded into a &quot; style=&quot;&quot; &quot; parameter.</p> <h3><b>use_class()</b></h3>
<pre>        $graph-&gt;use_class('node', 'Graph::Easy::MyNode');
</pre>
<p>Override the class to be used to constructs objects when calling &quot;add_edge()&quot;, &quot;add_group()&quot; or &quot;add_node()&quot;.</p>
<p>The first parameter can be one of the following:</p>

<pre>        node
        edge
        group
</pre>
<p>Please see the documentation about &quot;use_class()&quot; in &quot;Graph::Easy::Parser&quot; for examples and details.</p> <h3><b>animation_as_graph()</b></h3>
<pre>        my $graph_2 = $graph-&gt;animation_as_graph();
        print $graph_2-&gt;as_ascii();
</pre>
<p>Returns the animation of $graph as a graph describing the flow of the animation. Useful for debugging animation flows.</p> <h3><b>add_cycle()</b></h3>
<pre>        $graph-&gt;add_cycle('A','B','C');         # A -&gt; B -&gt; C -&gt; A
</pre>
<p>Compatibility method for Graph, adds the edges between each node and back from the last node to the first. Returns the graph.</p> <h3><b>add_path()</b></h3>
<pre>        $graph-&gt;add_path('A','B','C');          # A -&gt; B -&gt; C
</pre>
<p>Compatibility method for Graph, adds the edges between each node. Returns the graph.</p> <h3><b>add_vertex()</b></h3>
<pre>        $graph-&gt;add_vertex('A');
</pre>
<p>Compatibility method for Graph, adds the node and returns the graph.</p> <h3><b>add_vertices()</b></h3>
<pre>        $graph-&gt;add_vertices('A','B');
</pre>
<p>Compatibility method for Graph, adds these nodes and returns the graph.</p> <h3><b>has_edge()</b></h3>
<pre>        $graph-&gt;has_edge('A','B');
</pre>
<p>Compatibility method for Graph, returns true if at least one edge between A and B exists.</p> <h3><b>vertices()</b></h3>
<p>Compatibility method for Graph, returns in scalar context the number of nodes this graph has, in list context a (arbitrarily sorted) list of node objects.</p> <h3><b>set_vertex_attribute()</b></h3>
<pre>        $graph-&gt;set_vertex_attribute( 'A', 'fill', '#deadff' );
</pre>
<p>Compatibility method for Graph, set the named vertex attribute.</p>
<p>Please note that this routine will only accept Graph::Easy attribute names and values. If you want to attach custom attributes, you need to start their name with 'x-':</p>

<pre>        $graph-&gt;set_vertex_attribute( 'A', 'x-foo', 'bar' );
</pre> <h3><b>get_vertex_attribute()</b></h3>
<pre>        my $fill = $graph-&gt;get_vertex_attribute( 'A', 'fill' );
</pre>
<p>Compatibility method for Graph, get the named vertex attribute.</p>
<p>Please note that this routine will only accept Graph::Easy attribute names. See <b>set_vertex_attribute()</b>.</p> <h2>EXPORT</h2>
<p>Exports nothing.</p> <h2>SEE ALSO</h2>
<p>Graph, Graph::Convert, Graph::Easy::As_svg, Graph::Easy::Manual and Graph::Easy::Parser.</p> <h3>Related Projects</h3>
<p>Graph::Layout::Aesthetic, Graph and Text::Flowchart.</p>
<p>There is also an very old, unrelated project from ca. 1995, which does something similar. See &lt;http://rw4.cs.uni-sb.de/users/sander/html/gsvcg1.html&gt;.</p>
<p>Testcases and more examples under:</p>
<p>&lt;http://bloodgate.com/perl/graph/&gt;.</p> <h2>LIMITATIONS</h2>
<p>This module is now quite complete, but there are still some limitations. Hopefully further development will lift these.</p> <h3>Scoring</h3>
<p>Scoring is not yet implemented, each generated graph will be the same regardless of the random seed.</p> <h3>Layouter</h3>
<p>The layouter can not yet handle links between groups (or between a group and a node, or vice versa). These links will thus only appear in <b>as_graphviz()</b> or <b>as_txt()</b> output.</p> <h3>Paths</h3>
<dl> 
<dt>No optimizations</dt> 
<dd>In complex graphs, non-optimal layout part like this one might appear:  <pre>        +------+     +--------+
        | Bonn | --&gt; | Berlin | --&gt; ...
        +------+     +--------+
                       ^
                       |
                       |
        +---------+    |
        | Kassel  | ---+
        +---------+
    </pre> <p>A second-stage optimizer that simplifies these layouts is not yet implemented.</p> <p>In addition the general placement/processing strategy as well as the local strategy might be improved.</p> </dd> 
<dt>attributes</dt> 
<dd>The following attributes are currently ignored by the layouter:  <pre>        undirected graphs
        autosplit/autojoin for edges
        tail/head label/title/link for edges
    </pre> </dd> 
<dt>groups</dt> 
<dd>The layouter is not fully recursive yet, so groups do not properly nest. <p>In addition, links to/from groups are missing, too.</p> </dd>
</dl> <h3>Output formats</h3>
<p>Some output formats are not yet complete in their implementation. Please see the online manual at &lt;http://bloodgate.com/perl/graph/manual&gt; under &quot;Output&quot; for details.</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GPL 2.0 or a later version.</p>
<p>See the LICENSE file for a copy of the GPL.</p>
<p>This product includes color specifications and designs developed by Cynthia Brewer (http://colorbrewer.org/). See the LICENSE file for the full license text that applies to these color schemes.</p> <h2>NAME CHANGE</h2>
<p>The package was formerly known as &quot;Graph::Simple&quot;. The name was changed for two reasons:</p>
<ul> <li>In graph theory, a &quot;simple&quot; graph is a special type of graph. This software, however, supports more than simple graphs.</li> <li>Creating graphs should be easy even when the graphs are quite complex.</li>
</ul> <h2>AUTHOR</h2>
<p>Copyright (C) 2004 - 2008 by Tels &lt;http://bloodgate.com&gt;</p>
