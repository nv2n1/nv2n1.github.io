---
title: "GraphViz2(3)"
name: "graphviz2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphviz2/"
description: "GraphViz2 – A wrapper for AT&T's Graphviz"
---

<p>GraphViz2 – A wrapper for AT&amp;T's Graphviz</p> <h2>Synopsis</h2>
<h3>Sample output</h3><p>See &lt;https://graphviz-perl.github.io/&gt;.</p><h3>Perl code</h3><p>Typical Usage</p><pre><code>        use strict;
        use warnings;
        use File::Spec;
        use GraphViz2;
        use Log::Handler;
        my $logger = Log::Handler-&gt;new;
        $logger-&gt;add(screen =&gt; {
                maxlevel =&gt; 'debug', message_layout =&gt; '%m', minlevel =&gt; 'error'
        });
        my $graph = GraphViz2-&gt;new(
                edge   =&gt; {color =&gt; 'grey'},
                global =&gt; {directed =&gt; 1},
                graph  =&gt; {label =&gt; 'Adult', rankdir =&gt; 'TB'},
                logger =&gt; $logger,
                node   =&gt; {shape =&gt; 'oval'},
        );
        $graph-&gt;add_node(name =&gt; 'Carnegie', shape =&gt; 'circle');
        $graph-&gt;add_node(name =&gt; 'Murrumbeena', shape =&gt; 'box', color =&gt; 'green');
        $graph-&gt;add_node(name =&gt; 'Oakleigh',    color =&gt; 'blue');
        $graph-&gt;add_edge(from =&gt; 'Murrumbeena', to    =&gt; 'Carnegie', arrowsize =&gt; 2);
        $graph-&gt;add_edge(from =&gt; 'Murrumbeena', to    =&gt; 'Oakleigh', color =&gt; 'brown');
        $graph-&gt;push_subgraph(
                name  =&gt; 'cluster_1',
                graph =&gt; {label =&gt; 'Child'},
                node  =&gt; {color =&gt; 'magenta', shape =&gt; 'diamond'},
        );
        $graph-&gt;add_node(name =&gt; 'Chadstone', shape =&gt; 'hexagon');
        $graph-&gt;add_node(name =&gt; 'Waverley', color =&gt; 'orange');
        $graph-&gt;add_edge(from =&gt; 'Chadstone', to =&gt; 'Waverley');
        $graph-&gt;pop_subgraph;
        $graph-&gt;default_node(color =&gt; 'cyan');
        $graph-&gt;add_node(name =&gt; 'Malvern');
        $graph-&gt;add_node(name =&gt; 'Prahran', shape =&gt; 'trapezium');
        $graph-&gt;add_edge(from =&gt; 'Malvern', to =&gt; 'Prahran');
        $graph-&gt;add_edge(from =&gt; 'Malvern', to =&gt; 'Murrumbeena');
        my $format      = shift || 'svg';
        my $output_file = shift || File::Spec-&gt;catfile('html', "sub.graph.$format");
        $graph-&gt;run(format =&gt; $format, output_file =&gt; $output_file);</code></pre><h2>Description</h2> <h3>Overview</h3>
<p>This module provides a Perl interface to the amazing Graphviz &lt;http://www.graphviz.org/&gt;, an open source graph visualization tool from AT&amp;T.</p>
<p>It is called GraphViz2 so that pre-existing code using (the Perl module) GraphViz continues to work.</p>
<p>To avoid confusion, when I use GraphViz2 (note the capital V), I'm referring to this Perl module, and when I use Graphviz &lt;http://www.graphviz.org/&gt; (lower-case v) I'm referring to the underlying tool (which is in fact a set of programs).</p>
<p>Version 1.00 of GraphViz2 is a complete re-write, by Ron Savage, of GraphViz V 2, which was written by Leon Brocard. The point of the re-write is to provide access to all the latest options available to users of Graphviz &lt;http://www.graphviz.org/&gt;.</p>
<p>GraphViz2 V 1 is not backwards compatible with GraphViz V 2, despite the considerable similarity. It was not possible to maintain compatibility while extending support to all the latest features of Graphviz &lt;http://www.graphviz.org/&gt;.</p>
<p>To ensure GraphViz2 is a light-weight module, Moo has been used to provide getters and setters, rather than Moose.</p>
<p>As of V 2.43, &quot;GraphViz2&quot; supports image maps, both client and server side.</p>
<p>See &quot;Image Maps&quot; below.</p> <h3>What is a Graph?</h3>
<p>An undirected graph is a collection of nodes optionally linked together with edges.</p>
<p>A directed graph is the same, except that the edges have a direction, normally indicated by an arrow head.</p>
<p>A quick inspection of Graphviz &lt;http://www.graphviz.org/&gt;'s gallery &lt;http://www.graphviz.org/gallery/&gt; will show better than words just how good Graphviz &lt;http://www.graphviz.org/&gt; is, and will reinforce the point that humans are very visual creatures.</p> <h2>Installation</h2>
<p>Of course you need to install AT&amp;T's Graphviz before using this module. See &lt;http://www.graphviz.org/download/&gt;.</p> <h2>Constructor and Initialization</h2> <h3>Calling <b>new()</b></h3>
<p>&quot;new()&quot; is called as &quot;my($obj) = GraphViz2 -&gt; new(k1 =&gt; v1, k2 =&gt; v2, ...)&quot;.</p>
<p>It returns a new object of type &quot;GraphViz2&quot;.</p>
<p>Key-value pairs accepted in the parameter list:</p>
<p><i>edge =&gt; </i><i>$hashref</i><i></i></p>
<p>The <i>edge</i> key points to a hashref which is used to set default attributes for edges.</p>
<p>Hence, allowable keys and values within that hashref are anything supported by Graphviz &lt;http://www.graphviz.org/&gt;.</p>
<p>The default is {}.</p>
<p>This key is optional.</p>
<p><i>global =&gt; </i><i>$hashref</i><i></i></p>
<p>The <i>global</i> key points to a hashref which is used to set attributes for the output stream.</p>
<p>This key is optional.</p>
<p>Valid keys within this hashref are:</p>
<p>combine_node_and_port</p>
<p>New in 2.58. It defaults to true, but in due course (currently planned May 2021) it will default to false. When true, &quot;add_node&quot; and &quot;add_edge&quot; will escape only some characters in the label and names, and in particular the &quot;from&quot; and &quot;to&quot; parameters on edges will combine the node name and port in one string, with a &quot;:&quot; in the middle (except for special treatment of double-colons).</p>
<p>When the option is false, any name may be given to nodes, and edges can be created between them. To specify ports, give the additional parameter of &quot;tailport&quot; or &quot;headport&quot;. To specify a compass point in addition, give array-refs with two values for these parameters. Also, &quot;add_node&quot;'s treatment of labels is more DWIM, with &quot;{&quot; etc being transparently quoted.</p>
<p>directed =&gt; $Boolean</p>
<p>This option affects the content of the output stream.</p>
<p>directed =&gt; 1 outputs 'digraph name {...}', while directed =&gt; 0 outputs 'graph name {...}'.</p>
<p>At the Perl level, directed graphs have edges with arrow heads, such as '-&gt;', while undirected graphs have unadorned edges, such as '--'.</p>
<p>The default is 0.</p>
<p>This key is optional.</p>
<p>driver =&gt; $program_name</p>
<p>This option specifies which external program to run to process the output stream.</p>
<p>The default is to use File::Which's <b>which()</b> method to find the 'dot' program.</p>
<p>This key is optional.</p>
<p>format =&gt; $string</p>
<p>This option specifies what type of output file to create.</p>
<p>The default is 'svg'.</p>
<p>Output formats of the form 'png:gd' etc are also supported, but only the component before the first ':' is validated by GraphViz2.</p>
<p>This key is optional.</p>
<p>label =&gt; $string</p>
<p>This option specifies what an edge looks like: '-&gt;' for directed graphs and '--' for undirected graphs.</p>
<p>You wouldn't normally need to use this option.</p>
<p>The default is '-&gt;' if directed is 1, and '--' if directed is 0.</p>
<p>This key is optional.</p>
<p>name =&gt; $string</p>
<p>This option affects the content of the output stream.</p>
<p>name =&gt; 'G666' outputs 'digraph G666 {...}'.</p>
<p>The default is 'Perl' :-).</p>
<p>This key is optional.</p>
<p>record_shape =&gt; /^(?:M?record)$/</p>
<p>This option affects the shape of records. The value must be 'Mrecord' or 'record'.</p>
<p>Mrecords have nice, rounded corners, whereas plain old records have square corners.</p>
<p>The default is 'Mrecord'.</p>
<p>See Record shapes &lt;http://www.graphviz.org/doc/info/shapes.html#record&gt; for details.</p>
<p>strict =&gt; $Boolean</p>
<p>This option affects the content of the output stream.</p>
<p>strict =&gt; 1 outputs 'strict digraph name {...}', while strict =&gt; 0 outputs 'digraph name {...}'.</p>
<p>The default is 0.</p>
<p>This key is optional.</p>
<p>timeout =&gt; $integer</p>
<p>This option specifies how long to wait for the external program before exiting with an error.</p>
<p>The default is 10 (seconds).</p>
<p>This key is optional.</p>
<p><i>graph =&gt; </i><i>$hashref</i><i></i></p>
<p>The <i>graph</i> key points to a hashref which is used to set default attributes for graphs.</p>
<p>Hence, allowable keys and values within that hashref are anything supported by Graphviz &lt;http://www.graphviz.org/&gt;.</p>
<p>The default is {}.</p>
<p>This key is optional.</p>
<p><i>logger =&gt; </i><i>$logger_object</i><i></i></p>
<p>Provides a logger object so $logger_object -&gt; $level($message) can be called at certain times. Any object with &quot;debug&quot; and &quot;error&quot; methods will do, since these are the only levels emitted by this module. One option is a Log::Handler object.</p>
<p>Retrieve and update the value with the <b>logger()</b> method.</p>
<p>By default (i.e. without a logger object), GraphViz2 prints warning and debug messages to STDOUT, and dies upon errors.</p>
<p>However, by supplying a log object, you can capture these events.</p>
<p>Not only that, you can change the behaviour of your log object at any time, by calling &quot;logger($logger_object)&quot;.</p>
<p>See also the verbose option, which can interact with the logger option.</p>
<p>This key is optional.</p>
<p><i>node =&gt; </i><i>$hashref</i><i></i></p>
<p>The <i>node</i> key points to a hashref which is used to set default attributes for nodes.</p>
<p>Hence, allowable keys and values within that hashref are anything supported by Graphviz &lt;http://www.graphviz.org/&gt;.</p>
<p>The default is {}.</p>
<p>This key is optional.</p>
<p><i>subgraph =&gt; </i><i>$hashref</i><i></i></p>
<p>The <i>subgraph</i> key points to a hashref which is used to set attributes for all subgraphs, unless overridden for specific subgraphs in a call of the form push_subgraph(subgraph =&gt; {$attribute =&gt; $string}).</p>
<p>Valid keys within this hashref are:</p>
<dl> 
<dt>•</dt> 
<dd>rank =&gt; $string <p>This option affects the content of all subgraphs, unless overridden later.</p> <p>A typical usage would be new(subgraph =&gt; {rank =&gt; 'same'}) so that all nodes mentioned within each subgraph are constrained to be horizontally aligned.</p> <p>See scripts/rank.sub.graph.1.pl for sample code.</p> <p>Possible values for $string are: max, min, same, sink and source.</p> <p>See the Graphviz 'rank' docs &lt;http://www.graphviz.org/doc/info/attrs.html#d:rank&gt; for details.</p> </dd>
</dl>
<p>The default is {}.</p>
<p>This key is optional.</p>
<p><i>verbose =&gt; </i><i>$Boolean</i><i></i></p>
<p>Provides a way to control the amount of output when a logger is not specified.</p>
<p>Setting verbose to 0 means print nothing.</p>
<p>Setting verbose to 1 means print the log level and the message to STDOUT, when a logger is not specified.</p>
<p>Retrieve and update the value with the <b>verbose()</b> method.</p>
<p>The default is 0.</p>
<p>See also the logger option, which can interact with the verbose option.</p>
<p>This key is optional.</p> <h3>Validating Parameters</h3>
<p>The secondary keys (under the primary keys 'edge|graph|node') are checked against lists of valid attributes (stored at the end of this module, after the __DATA__ token, and made available using Data::Section::Simple).</p>
<p>This mechanism has the effect of hard-coding Graphviz &lt;http://www.graphviz.org/&gt; options in the source code of GraphViz2.</p>
<p>Nevertheless, the implementation of these lists is handled differently from the way it was done in V 2.</p>
<p>V 2 ships with a set of scripts, scripts/extract.*.pl, which retrieve pages from the Graphviz &lt;http://www.graphviz.org/&gt; web site and extract the current lists of valid attributes.</p>
<p>These are then copied manually into the source code of GraphViz2, meaning any time those lists change on the Graphviz &lt;http://www.graphviz.org/&gt; web site, it's a trivial matter to update the lists stored within this module.</p>
<p>See &quot;Scripts Shipped with this Module&quot; in GraphViz2.</p> <h3>Alternate constructor and object method</h3>
<p><i>from_graph</i></p>

<pre>        my $gv = GraphViz2-&gt;from_graph($g);
        # alternatively
        my $gv = GraphViz2-&gt;new;
        $gv-&gt;from_graph($g);
        # for handy debugging of arbitrary graphs:
        GraphViz2-&gt;from_graph($g)-&gt;run(format =&gt; 'svg', output_file =&gt; 'output.svg');
</pre>
<p>Takes a Graph object. This module will figure out various defaults from it, including whether it is directed or not.</p>
<p>Will also use any node-, edge-, and graph-level attributes named &quot;graphviz&quot; as a hash-ref for setting attributes on the corresponding entities in the constructed GraphViz2 object. These will override the figured-out defaults referred to above.</p>
<p>For a &quot;multivertexed&quot; graph, will only create one node per vertex, but will search all the multi-IDs for a &quot;graphviz&quot; attribute, taking the first one it finds (sorted alphabetically).</p>
<p>For a &quot;multiedged&quot; graph, will create one edge per multi-edge.</p>
<p>Will only set the &quot;global&quot; attribute if called as a constructor. This will be dropped from any passed-in graph-level &quot;graphviz&quot; attribute when called as an object method.</p>
<p>A special graph-level attribute (under &quot;graphviz&quot;) called &quot;groups&quot; will be given further special meaning: it is an array-ref of hash-refs. Those will have keys, used to create subgraphs:</p>
<ul> <li>attributes <p>Hash-ref of arguments to supply to &quot;push_subgraph&quot; for this subgraph.</p> </li> <li>nodes <p>Array-ref of node names to put in this subgraph.</p> </li>
</ul>
<p>Example:</p>

<pre>        $g-&gt;set_graph_attribute(graphviz =&gt; {
                groups =&gt; [
                        {nodes =&gt; [1, 2], attributes =&gt; {subgraph=&gt;{rank =&gt; 'same'}}},
                ],
                # other graph-level attributes...
        });
</pre> <h2>Attribute Scope</h2> <h3>Graph Scope</h3>
<p>The graphical elements graph, node and edge, have attributes. Attributes can be set when calling <b>new()</b>.</p>
<p>Within <b>new()</b>, the defaults are graph =&gt; {}, node =&gt; {}, and edge =&gt; {}.</p>
<p>You override these with code such as new(edge =&gt; {color =&gt; 'red'}).</p>
<p>These attributes are pushed onto a scope stack during <b>new()</b>'s processing of its parameters, and they apply thereafter until changed. They are the 'current' attributes. They live at scope level 0 (zero).</p>
<p>You change the 'current' attributes by calling any of the methods default_edge(%hash), default_graph(%hash) and default_node(%hash).</p>
<p>See scripts/trivial.pl (&quot;Scripts Shipped with this Module&quot; in GraphViz2) for an example.</p> <h3>Subgraph Scope</h3>
<p>When you wish to create a subgraph, you call push_subgraph(%hash). The word push emphasises that you are moving into a new scope, and that the default attributes for the new scope are pushed onto the scope stack.</p>
<p>This module, as with Graphviz &lt;http://www.graphviz.org/&gt;, defaults to using inheritance of attributes.</p>
<p>That means the parent's 'current' attributes are combined with the parameters to push_subgraph(%hash) to generate a new set of 'current' attributes for each of the graphical elements, graph, node and edge.</p>
<p>After a single call to push_subgraph(%hash), these 'current' attributes will live a level 1 in the scope stack.</p>
<p>See scripts/sub.graph.pl (&quot;Scripts Shipped with this Module&quot; in GraphViz2) for an example.</p>
<p>Another call to push_subgraph(%hash), <i>without</i> an intervening call to <b>pop_subgraph()</b>, will repeat the process, leaving you with a set of attributes at level 2 in the scope stack.</p>
<p>Both GraphViz2 and Graphviz &lt;http://www.graphviz.org/&gt; handle this situation properly.</p>
<p>See scripts/sub.sub.graph.pl (&quot;Scripts Shipped with this Module&quot; in GraphViz2) for an example.</p>
<p>At the moment, due to design defects (IMHO) in the underlying Graphviz &lt;http://www.graphviz.org/&gt; logic, there are some tiny problems with this:</p>
<ul> <li>A global frame <p>I can't see how to make the graph as a whole (at level 0 in the scope stack) have a frame.</p> </li> <li>Frame color <p>When you specify graph =&gt; {color =&gt; 'red'} at the parent level, the subgraph has a red frame.</p> <p>I think a subgraph should control its own frame.</p> </li> <li>Parent and child frames <p>When you specify graph =&gt; {color =&gt; 'red'} at the subgraph level, both that subgraph and it children have red frames.</p> <p>This contradicts what happens at the global level, in that specifying color there does not given the whole graph a frame.</p> </li> <li>Frame visibility <p>A subgraph whose name starts with 'cluster' is currently forced to have a frame, unless you rig it by specifying a color the same as the background.</p> <p>For sample code, see scripts/sub.graph.frames.pl.</p> </li>
</ul>
<p>Also, check the pencolor docs &lt;http://www.graphviz.org/doc/info/attrs.html#d:pencolor&gt; for how the color of the frame is chosen by cascading thru a set of options.</p>
<p>I've posted an email to the Graphviz &lt;http://www.graphviz.org/&gt; mailing list suggesting a new option, framecolor, so deal with this issue, including a special color of 'invisible'.</p> <h2>Image Maps</h2>
<p>As of V 2.43, &quot;GraphViz2&quot; supports image maps, both client and server side. For web use, note that these options also take effect when generating SVGs, for a much lighter-weight solution to hyperlinking graph nodes and edges.</p> <h3>The Default URL</h3>
<p>See the Graphviz docs for 'cmapx' &lt;http://www.graphviz.org/doc/info/output.html#d:cmapx&gt;.</p>
<p>Their sample code has a dot file - x.gv - containing this line:</p>

<pre>        URL=&quot;http://www.research.att.com/base.html&quot;;
</pre>
<p>The way you set such a url in &quot;GraphViz2&quot; is via a new parameter to &quot;new()&quot;. This parameter is called &quot;im_meta&quot; and it takes a hashref as a value. Currently the only key used within that hashref is the case-sensitive &quot;URL&quot;.</p>
<p>Thus you must do this to set a URL:</p>

<pre>        my($graph) = GraphViz2 -&gt; new
                     (
                        ...
                        im_meta =&gt;
                        {
                            URL =&gt; 'http://savage.net.au/maps/demo.3.1.html', # Note: URL must be in caps.
                        },
                     );
</pre>
<p>See maps/demo.3.pl and maps/demo.4.pl for sample code.</p> <h3>Typical Code</h3>
<p>Normally you would call &quot;run()&quot; as:</p>

<pre>        $graph -&gt; run
        (
            format      =&gt; $format,
            output_file =&gt; $output_file
        );
</pre>
<p>That line was copied from scripts/cluster.pl.</p>
<p>To trigger image map processing, you must include 2 new parameters:</p>

<pre>        $graph -&gt; run
        (
            format         =&gt; $format,
            output_file    =&gt; $output_file,
            im_format      =&gt; $im_format,
            im_output_file =&gt; $im_output_file
        );
</pre>
<p>That line was copied from maps/demo.3.pl, and there is an identical line in maps/demo.4.pl.</p> <h3>The New Parameters to <b>run()</b></h3>
<ul> <li>im_format =&gt; $str <p>Expected values: 'imap' (server-side) and 'cmapx' (client-side).</p> <p>Default value: 'cmapx'.</p> </li> <li>im_output_file =&gt; $file_name <p>The name of the output map file.</p> <p>Default: ''.</p> <p>If you do not set it to anything, the new image maps code is ignored.</p> </li>
</ul> <h3>Sample Code</h3>
<p>Various demos are shipped in the new maps/ directory:</p>
<p>Each demo, when FTPed to your web server displays some text with an image in the middle. In each case you can click on the upper oval to jump to one page, or click on the lower oval to jump to a different page, or click anywhere else in the image to jump to a third page.</p>
<ul> <li>demo.1.* <p>This set demonstrates a server-side image map but does not use &quot;GraphViz2&quot;.</p> <p>You have to run demo.1.sh which generates demo.1.map, and then you FTP the whole dir maps/ to your web server.</p> <p>URL: your.domain.name/maps/demo.1.html.</p> </li> <li>demo.2.* <p>This set demonstrates a client-side image map but does not use &quot;GraphViz2&quot;.</p> <p>You have to run demo.2.sh which generates demo.2.map, and then you manually copy demo.2.map into demo.2.html, replacing any version of the map already present. After that you FTP the whole dir maps/ to your web server.</p> <p>URL: your.domain.name/maps/demo.2.html.</p> </li> <li>demo.3.* <p>This set demonstrates a server-side image map using &quot;GraphViz2&quot; via demo.3.pl.</p> <p>Note line 54 of demo.3.pl which sets the default &quot;im_format&quot; to 'imap'.</p> <p>URL: your.domain.name/maps/demo.3.html.</p> </li> <li>demo.4.* <p>This set demonstrates a client-side image map using &quot;GraphViz2&quot; via demo.4.pl.</p> <p>As with demo.2.* there is some manually editing to be done.</p> <p>Note line 54 of demo.4.pl which sets the default &quot;im_format&quot; to 'cmapx'. This is the only important difference between this demo and the previous one.</p> <p>There are other minor differences, in that one uses 'svg' and the other 'png'. And of course the urls of the web pages embedded in the code and in those web pages differs, just to demonstate that the maps do indeed lead to different pages.</p> <p>URL: your.domain.name/maps/demo.4.html.</p> </li>
</ul> <h2>Methods</h2> <h3>add_edge(from =&gt; $from_node_name, to =&gt; $to_node_name, [label =&gt; $label, %hash])</h3>
<p>Adds an edge to the graph.</p>
<p>Returns $self to allow method chaining.</p>
<p>Here, [] indicate optional parameters.</p>
<p>Add a edge from 1 node to another.</p>
<p>$from_node_name and $to_node_name default to ''.</p>
<p>%hash is any edge attributes accepted as Graphviz attributes &lt;https://www.graphviz.org/doc/info/attrs.html&gt;. These are validated in exactly the same way as the edge parameters in the calls to default_edge(%hash), new(edge =&gt; {}) and push_subgraph(edge =&gt; {}).</p>
<p>To make the edge start or finish on a port, see &quot;combine_node_and_port&quot;.</p> <h3>add_node(name =&gt; $node_name, [%hash])</h3>
<pre>        my $graph = GraphViz2-&gt;new(global =&gt; {combine_node_and_port =&gt; 0});
        $graph-&gt;add_node(name =&gt; 'struct3', shape =&gt; 'record', label =&gt; [
                { text =&gt; &quot;hello\\nworld&quot; },
                [
                        { text =&gt; 'b' },
                        [
                                { text =&gt; 'c{}' }, # reproduced literally
                                { text =&gt; 'd', port =&gt; 'here' },
                                { text =&gt; 'e' },
                        ]
                        { text =&gt; 'f' },
                ],
                { text =&gt; 'g' },
                { text =&gt; 'h' },
        ]);
</pre>
<p>Adds a node to the graph.</p>
<p>Returns $self to allow method chaining.</p>
<p>If you want to embed newlines or double-quotes in node names or labels, see scripts/quote.pl in &quot;Scripts Shipped with this Module&quot; in GraphViz2.</p>
<p>If you want anonymous nodes, see scripts/anonymous.pl in &quot;Scripts Shipped with this Module&quot; in GraphViz2.</p>
<p>Here, [] indicates an optional parameter.</p>
<p>%hash is any node attributes accepted as Graphviz attributes &lt;https://www.graphviz.org/doc/info/attrs.html&gt;. These are validated in exactly the same way as the node parameters in the calls to default_node(%hash), new(node =&gt; {}) and push_subgraph(node =&gt; {}).</p>
<p>The attribute name 'label' may point to a string or an arrayref.</p>
<p><i>If it is a string...</i></p>
<p>The string is the label. If the &quot;shape&quot; is a record, you can give any text and it will be passed for interpretation by Graphviz. This means you will need to quote &lt; and &gt; (port specifiers), &quot;|&quot; (cell separator) and &quot;{&quot; &quot;}&quot; (structure depth) with &quot;\&quot; to make them appear literally.</p>
<p>For records, the cells start horizontal. Each additional layer of structure will switch the orientation between horizontal and vertical.</p>
<p><i>If it is an arrayref of strings...</i></p>
<ul> <li>The node is forced to be a record <p>The actual shape, 'record' or 'Mrecord', is set globally, with:</p>  <pre>        my($graph) = GraphViz2 -&gt; new
        (
                global =&gt; {record_shape =&gt; 'record'}, # Override default 'Mrecord'.
                ...
        );
    </pre> <p>Or set locally with:</p>  <pre>        $graph -&gt; add_node(name =&gt; 'Three', label =&gt; ['Good', 'Bad'], shape =&gt; 'record');
    </pre> </li> <li>Each element in the array defines a field in the record <p>These fields are combined into a single node</p> </li> <li>Each element is treated as a label</li> <li>Each label is given a port name (1 .. N) of the form &quot;port$port_count&quot;</li> <li>Judicious use of '{' and '}' in the label can make this record appear horizontally or vertically, and even nested</li>
</ul>
<p><i>If it is an arrayref of hashrefs...</i></p>
<ul> <li>The node is forced to be a record <p>The actual shape, 'record' or 'Mrecord', can be set globally or locally, as explained just above.</p> </li> <li>Each element in the array defines a field in the record</li> <li>Each element is treated as a hashref with keys 'text' and 'port' <p>The 'port' key is optional.</p> </li> <li>The value of the 'text' key is the label</li> <li>The value of the 'port' key is the port</li> <li>Judicious use of '{' and '}' in the label can make this record appear horizontally or vertically, and even nested</li>
</ul>
<p>See scripts/html.labels.*.pl and scripts/record.*.pl for sample code.</p>
<p>See also &quot;How labels interact with ports&quot;.</p>
<p>For more details on this complex topic, see Records &lt;http://www.graphviz.org/doc/info/shapes.html#record&gt; and Ports &lt;http://www.graphviz.org/doc/info/attrs.html#k:portPos&gt;.</p> <h3>default_edge(%hash)</h3>
<p>Sets defaults attributes for edges added subsequently.</p>
<p>Returns $self to allow method chaining.</p>
<p>%hash is any edge attributes accepted as Graphviz attributes &lt;https://www.graphviz.org/doc/info/attrs.html&gt;. These are validated in exactly the same way as the edge parameters in the calls to new(edge =&gt; {}) and push_subgraph(edge =&gt; {}).</p> <h3>default_graph(%hash)</h3>
<p>Sets defaults attributes for the graph.</p>
<p>Returns $self to allow method chaining.</p>
<p>%hash is any graph attributes accepted as Graphviz attributes &lt;https://www.graphviz.org/doc/info/attrs.html&gt;. These are validated in exactly the same way as the graph parameter in the calls to new(graph =&gt; {}) and push_subgraph(graph =&gt; {}).</p> <h3>default_node(%hash)</h3>
<p>Sets defaults attributes for nodes added subsequently.</p>
<p>Returns $self to allow method chaining.</p>
<p>%hash is any node attributes accepted as Graphviz attributes &lt;https://www.graphviz.org/doc/info/attrs.html&gt;. These are validated in exactly the same way as the node parameters in the calls to new(node =&gt; {}) and push_subgraph(node =&gt; {}).</p> <h3>default_subgraph(%hash)</h3>
<p>Sets defaults attributes for clusters and subgraphs.</p>
<p>Returns $self to allow method chaining.</p>
<p>%hash is any cluster or subgraph attribute accepted as Graphviz attributes &lt;https://www.graphviz.org/doc/info/attrs.html&gt;. These are validated in exactly the same way as the subgraph parameter in the calls to new(subgraph =&gt; {}) and push_subgraph(subgraph =&gt; {}).</p> <h3><b>dot_input()</b></h3>
<p>Returns the output stream, formatted nicely, to be passed to the external program (e.g. dot).</p> <h3><b>dot_output()</b></h3>
<p>Returns the output from calling the external program (e.g. dot).</p>
<p>You <i>must</i> call <b>run()</b> before calling <b>dot_output()</b>, since it is only during the call to <b>run()</b> that the output of the external program is stored in the buffer controlled by <b>dot_output()</b>.</p>
<p>This output is available even if <b>run()</b> does not write the output to a file.</p> <h3><b>edge_hash()</b></h3>
<p>Returns, at the end of the run, a hashref keyed by node name, specifically the node at the arrow<i>tail</i> end of the hash, i.e. where the edge starts from.</p>
<p>Use this to get a list of all nodes and the edges which leave those nodes, the corresponding destination nodes, and the attributes of each edge.</p>

<pre>        my($node_hash) = $graph -&gt; node_hash;
        my($edge_hash) = $graph -&gt; edge_hash;
        for my $from (sort keys %$node_hash)
        {
                my($attr) = $$node_hash{$from}{attributes};
                my($s)    = join(', ', map{&quot;$_ =&gt; $$attr{$_}&quot;} sort keys %$attr);
                print &quot;Node: $from\n&quot;;
                print &quot;\tAttributes: $s\n&quot;;
                for my $to (sort keys %{$$edge_hash{$from} })
                {
                        for my $edge (@{$$edge_hash{$from}{$to} })
                        {
                                $attr = $$edge{attributes};
                                $s    = join(', ', map{&quot;$_ =&gt; $$attr{$_}&quot;} sort keys %$attr);
                                print &quot;\tEdge: $from$$edge{from_port} -&gt; $to$$edge{to_port}\n&quot;;
                                print &quot;\t\tAttributes: $s\n&quot;;
                        }
                }
        }
</pre>
<p>If the caller adds the same edge two (or more) times, the attributes from each call are <i>not</i> coalesced (unlike &quot;<b>node_hash()</b>&quot;), but rather the attributes from each call are stored separately in an arrayref.</p>
<p>A bit more formally then, $$edge_hash{$from_node}{$to_node} is an arrayref where each element describes one edge, and which defaults to:</p>

<pre>        {
                attributes =&gt; {},
                from_port  =&gt; $from_port,
                to_port    =&gt; $to_port,
        }
</pre>
<p>If <i>from_port</i> is not provided by the caller, it defaults to '' (the empty string). If it is provided, it contains a leading ':'. Likewise for <i>to_port</i>.</p>
<p>See scripts/report.nodes.and.edges.pl (a version of scripts/html.labels.1.pl) for a complete example.</p> <h3>log([$level, $message])</h3>
<p>Logs the message at the given log level.</p>
<p>Returns $self to allow method chaining.</p>
<p>Here, [] indicate optional parameters.</p>
<p>$level defaults to 'debug', and $message defaults to ''.</p>
<p>If called with $level eq 'error', it dies with $message.</p> <h3>logger($logger_object)</h3>
<p>Gets or sets the log object.</p>
<p>Here, [] indicates an optional parameter.</p> <h3><b>node_hash()</b></h3>
<p>Returns, at the end of the run, a hashref keyed by node name. Use this to get a list of all nodes and their attributes.</p>

<pre>        my($node_hash) = $graph -&gt; node_hash;
        for my $name (sort keys %$node_hash)
        {
                my($attr) = $$node_hash{$name}{attributes};
                my($s)    = join(', ', map{&quot;$_ =&gt; $$attr{$_}&quot;} sort keys %$attr);
                print &quot;Node: $name\n&quot;;
                print &quot;\tAttributes: $s\n&quot;;
        }
</pre>
<p>If the caller adds the same node two (or more) times, the attributes from each call are <i>coalesced</i> (unlike &quot;<b>edge_hash()</b>&quot;), meaning all attributes from all calls are combined under the <i>attributes</i> sub-key.</p>
<p>A bit more formally then, $$node_hash{$node_name} is a hashref where each element describes one node, and which defaults to:</p>

<pre>        {
                attributes =&gt; {},
        }
</pre>
<p>See scripts/report.nodes.and.edges.pl (a version of scripts/html.labels.1.pl) for a complete example, including usage of the corresponding &quot;<b>edge_hash()</b>&quot; method.</p> <h3><b>pop_subgraph()</b></h3>
<p>Pop off and discard the top element of the scope stack.</p>
<p>Returns $self to allow method chaining.</p> <h3>push_subgraph([name =&gt; $name, edge =&gt; {...}, graph =&gt; {...}, node =&gt; {...}, subgraph =&gt; {...}])</h3>
<p>Sets up a new subgraph environment.</p>
<p>Returns $self to allow method chaining.</p>
<p>Here, [] indicate optional parameters.</p>
<p>name =&gt; $name is the name to assign to the subgraph. Name defaults to ''.</p>
<p>So, without $name, 'subgraph {' is written to the output stream.</p>
<p>With $name, 'subgraph &quot;$name&quot; {' is written to the output stream.</p>
<p>Note that subgraph names beginning with 'cluster' are special to Graphviz &lt;http://www.graphviz.org/doc/info/attrs.html#d:clusterrank&gt;.</p>
<p>See scripts/rank.sub.graph.[1234].pl for the effect of various values for $name.</p>
<p>edge =&gt; {...} is any edge attributes accepted as Graphviz attributes &lt;https://www.graphviz.org/doc/info/attrs.html&gt;. These are validated in exactly the same way as the edge parameters in the calls to default_edge(%hash), new(edge =&gt; {}) and push_subgraph(edge =&gt; {}).</p>
<p>graph =&gt; {...} is any graph attributes accepted as Graphviz attributes &lt;https://www.graphviz.org/doc/info/attrs.html&gt;. These are validated in exactly the same way as the graph parameters in the calls to default_graph(%hash), new(graph =&gt; {}) and push_subgraph(graph =&gt; {}).</p>
<p>node =&gt; {...} is any node attributes accepted as Graphviz attributes &lt;https://www.graphviz.org/doc/info/attrs.html&gt;. These are validated in exactly the same way as the node parameters in the calls to default_node(%hash), new(node =&gt; {}) and push_subgraph(node =&gt; {}).</p>
<p>subgraph =&gt; {..} is for setting attributes applicable to clusters and subgraphs.</p>
<p>Currently the only subgraph attribute is &quot;rank&quot;, but clusters have many attributes available.</p>
<p>See the second column of the Graphviz attribute docs &lt;https://www.graphviz.org/doc/info/attrs.html&gt; for details.</p>
<p>A typical usage would be push_subgraph(subgraph =&gt; {rank =&gt; 'same'}) so that all nodes mentioned within the subgraph are constrained to be horizontally aligned.</p>
<p>See scripts/rank.sub.graph.[12].pl and scripts/sub.graph.frames.pl for sample code.</p> <h3><b>valid_attributes()</b></h3>
<p>Returns a hashref of all attributes known to this module, keyed by type to hashrefs to true values.</p>
<p>Stored in this module, using Data::Section::Simple.</p>
<p>These attributes are used to validate attributes in many situations.</p>
<p>You wouldn't normally need to use this method.</p>
<p>See scripts/report.valid.attributes.pl. See &quot;Scripts Shipped with this Module&quot; in GraphViz2.</p> <h3>run([driver =&gt; $exe, format =&gt; $string, timeout =&gt; $integer, output_file =&gt; $output_file])</h3>
<p>Runs the given program to process the output stream.</p>
<p>Returns $self to allow method chaining.</p>
<p>Here, [] indicate optional parameters.</p>
<p>$driver is the name of the external program to run.</p>
<p>It defaults to the value supplied in the call to new(global =&gt; {driver =&gt; '...'}), which in turn defaults to File::Which's which('dot') return value.</p>
<p>$format is the type of output file to write.</p>
<p>It defaults to the value supplied in the call to new(global =&gt; {format =&gt; '...'}), which in turn defaults to 'svg'.</p>
<p>$timeout is the time in seconds to wait while the external program runs, before dieing with an error.</p>
<p>It defaults to the value supplied in the call to new(global =&gt; {timeout =&gt; '...'}), which in turn defaults to 10.</p>
<p>$output_file is the name of the file into which the output from the external program is written.</p>
<p>There is no default value for $output_file. If a value is not supplied for $output_file, the only way to recover the output of the external program is to call <b>dot_output()</b>.</p>
<p>This method performs a series of tasks:</p>
<ul> <li>Run the chosen external program on the &quot;dot_input&quot;</li> <li>Capture STDOUT and STDERR from that program</li> <li>Die if STDERR contains anything</li> <li>Copies STDOUT to the buffer controlled by the <b>dot_output()</b> method</li> <li>Write the captured contents of STDOUT to $output_file, if $output_file has a value</li>
</ul> <h3>stringify_attributes($context, $option)</h3>
<p>Returns a string suitable to writing to the output stream.</p>
<p>$context is one of 'edge', 'graph', 'node', or a special string. See the code for details.</p>
<p>You wouldn't normally need to use this method.</p> <h3>validate_params($context, \%attributes)</h3>
<p>Validate the given attributes within the given context.</p>
<p>Also, if $context is 'subgraph', attributes are allowed to be in the 'cluster' context.</p>
<p>Returns $self to allow method chaining.</p>
<p>$context is one of 'edge', 'global', 'graph', or 'node'.</p>
<p>You wouldn't normally need to use this method.</p> <h3>verbose([$integer])</h3>
<p>Gets or sets the verbosity level, for when a logging object is not used.</p>
<p>Here, [] indicates an optional parameter.</p> <h2>MISC</h2> <h3>Graphviz version supported</h3>
<p>GraphViz2 targets V 2.34.0 of Graphviz &lt;http://www.graphviz.org/&gt;.</p>
<p>This affects the list of available attributes per graph item (node, edge, cluster, etc) available.</p>
<p>See the second column of the Graphviz attribute docs &lt;https://www.graphviz.org/doc/info/attrs.html&gt; for details.</p> <h3>Supported file formats</h3>
<p>Parses the output of &quot;dot -T?&quot;, so depends on local installation.</p> <h3>Special characters in node names and labels</h3>
<p>GraphViz2 escapes these 2 characters in those contexts: [].</p>
<p>Escaping the 2 chars [] started with V 2.10. Previously, all of []{} were escaped, but {} are used in records to control the orientation of fields, so they should not have been escaped in the first place.</p>
<p>It would be nice to also escape | and &lt;, but these characters are used in specifying fields and ports in records.</p>
<p>See the next couple of points for details.</p> <h3>Ports</h3>
<p>Ports are what Graphviz &lt;http://www.graphviz.org/&gt; calls those places on the outline of a node where edges leave and terminate.</p>
<p>The Graphviz &lt;http://www.graphviz.org/&gt; syntax for ports is a bit unusual:</p>
<ul> <li>This works: &quot;node_name&quot;:port5</li> <li>This doesn't: &quot;node_name:port5&quot;</li>
</ul>
<p>Let me repeat - that is Graphviz syntax, not GraphViz2 syntax. In Perl, you must do this:</p>

<pre>        $graph -&gt; add_edge(from =&gt; 'struct1:f1', to =&gt; 'struct2:f0', color =&gt; 'blue');
</pre>
<p>You don't have to quote all node names in Graphviz &lt;http://www.graphviz.org/&gt;, but some, such as digits, must be quoted, so I've decided to quote them all.</p> <h3>How labels interact with ports</h3>
<p>You can specify labels with ports in these ways:</p>
<ul> <li>As a string  <pre>        $graph -&gt; add_node(name =&gt; 'struct3', label =&gt; &quot;hello\nworld |{ b |{c|&lt;here&gt; d|e}| f}| g | h&quot;);
    </pre> <p>Here, the string contains a port (&lt;here&gt;), field markers (|), and orientation markers ({}).</p> <p>Clearly, you must specify the field separator character '|' explicitly. In the next 2 cases, it is implicit.</p> <p>Then you use $graph -&gt; add_edge(...) to refer to those ports, if desired:</p>  <pre>        $graph -&gt; add_edge(from =&gt; 'struct1:f2', to =&gt; 'struct3:here', color =&gt; 'red');
    </pre> <p>The same label is specified in the next case.</p> </li> <li>As an arrayref of hashrefs <p>From scripts/record.2.pl:</p>  <pre>        $graph -&gt; add_node(name =&gt; 'struct3', label =&gt;
        [
                {
                        text =&gt; &quot;hello\nworld&quot;,
                },
                {
                        text =&gt; '{b',
                },
                {
                        text =&gt; '{c',
                },
                {
                        port =&gt; '&lt;here&gt;',
                        text =&gt; 'd',
                },
                {
                        text =&gt; 'e}',
                },
                {
                        text =&gt; 'f}',
                },
                {
                        text =&gt; 'g',
                },
                {
                        text =&gt; 'h',
                },
        ]);
    </pre> <p>Each hashref is a field, and hence you do not specify the field separator character '|'.</p> <p>Then you use $graph -&gt; add_edge(...) to refer to those ports, if desired. Again, from scripts/record.2.pl:</p>  <pre>        $graph -&gt; add_edge(from =&gt; 'struct1:f2', to =&gt; 'struct3:here', color =&gt; 'red');
    </pre> <p>The same label is specified in the previous case.</p> </li> <li>As an arrayref of strings <p>From scripts/html.labels.1.pl:</p>  <pre>        $graph -&gt; add_node(name =&gt; 'Oakleigh', shape =&gt; 'record', color =&gt; 'blue',
                label =&gt; ['West Oakleigh', 'East Oakleigh']);
    </pre> <p>Here, again, you do not specify the field separator character '|'.</p> <p>What happens is that each string is taken to be the label of a field, and each field is given an auto-generated port name of the form &quot;&lt;port$n&gt;&quot;, where $n starts from 1.</p> <p>Here's how you refer to those ports, again from scripts/html.labels.1.pl:</p>  <pre>        $graph -&gt; add_edge(from =&gt; 'Murrumbeena', to =&gt; 'Oakleigh:port2',
                color =&gt; 'green', label =&gt; '&lt;Drive&lt;br/&gt;Run&lt;br/&gt;Sprint&gt;');
    </pre> </li>
</ul>
<p>See also the docs for the &quot;add_node(name =&gt; $node_name, [%hash])&quot; method.</p> <h3>Attributes for clusters</h3>
<p>Just use subgraph =&gt; {...}, because the code (as of V 2.22) accepts attributes belonging to either clusters or subgraphs.</p>
<p>An example attribute is &quot;pencolor&quot;, which is used for clusters but not for subgraphs:</p>

<pre>        $graph-&gt;push_subgraph(
                graph    =&gt; {label =&gt; 'Child the Second'},
                name     =&gt; 'cluster Second subgraph',
                node     =&gt; {color =&gt; 'magenta', shape =&gt; 'diamond'},
                subgraph =&gt; {pencolor =&gt; 'white'}, # White hides the cluster's frame.
        );
        # other nodes or edges can be added within it...
        $graph-&gt;pop_subgraph;
</pre> <h2>TODO</h2>
<ul> <li>Handle edges such as 1 -&gt; 2 -&gt; {A B}, as seen in Graphviz &lt;http://www.graphviz.org/&gt;'s graphs/directed/switch.gv <p>But how?</p> </li> <li>Validate parameters more carefully, e.g. to reject non-hashref arguments where appropriate <p>Some method parameter lists take keys whose value must be a hashref.</p> </li>
</ul> <h2>A Extremely Short List of Other Graphing Software</h2>
<p>Axis Maps &lt;http://www.axismaps.com/&gt;.</p>
<p>Polygon Map Generation &lt;http://www-cs-students.stanford.edu/~amitp/game-programming/polygon-map-generation/&gt;. Read more on that here &lt;http://blogs.perl.org/users/max_maischein/2011/06/display-your-data---randompoissondisc.html&gt;.</p>
<p>Voronoi Applications &lt;http://www.voronoi.com/wiki/index.php?title=Voronoi_Applications&gt;.</p> <h2>Thanks</h2>
<p>Many thanks are due to the people who chose to make Graphviz &lt;http://www.graphviz.org/&gt; Open Source.</p>
<p>And thanks to Leon Brocard &lt;http://search.cpan.org/~lbrocard/&gt;, who wrote GraphViz, and kindly gave me co-maint of the module.</p> <h2>Version Numbers</h2>
<p>Version numbers &lt; 1.00 represent development versions. From 1.00 up, they are production versions.</p> <h2>Repository</h2>
<p>&lt;https://github.com/ronsavage/GraphViz2.git&gt;</p> <h2>Author</h2>
<p>GraphViz2 was written by Ron Savage <i>&lt;ron@savage.net.au&gt;</i> in 2011.</p>
<p>Home page: &lt;http://savage.net.au/index.html&gt;.</p> <h2>Copyright</h2>
<p>Australian copyright (c) 2011, Ron Savage.</p>

<pre>        All Programs of mine are 'OSI Certified Open Source Software';
        you can redistribute them and/or modify them under the terms of
        The Perl License, a copy of which is available at:
        http://dev.perl.org/licenses/
</pre>
