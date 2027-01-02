---
title: "Graph::Easy::Parser(3)"
name: "graph-easy-parser"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-easy-parser/"
description: "Graph::Easy::Parser – Parse Graph::Easy from textual description"
---

<p>Graph::Easy::Parser – Parse Graph::Easy from textual description</p> <h2>SYNOPSIS</h2>
<pre><code>        # creating a graph from a textual description
        use Graph::Easy::Parser;
        my $parser = Graph::Easy::Parser-&gt;new();
        my $graph = $parser-&gt;from_text(
                '[ Bonn ] =&gt; [ Berlin ]'.
                '[ Berlin ] =&gt; [ Rostock ]'.
        );
        print $graph-&gt;as_ascii();
        print $parser-&gt;from_file('mygraph.txt')-&gt;as_ascii();
        # Also works automatically on graphviz code:
        print Graph::Easy::Parser-&gt;from_file('mygraph.dot')-&gt;as_ascii();</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Graph::Easy::Parser&quot; lets you parse simple textual descriptions of graphs, and constructs a &quot;Graph::Easy&quot; object from them.</p>
<p>The resulting object can than be used to layout and output the graph.</p> <h3>Input</h3>
<p>The input consists of text describing the graph, encoded in UTF-8.</p>
<p>Example:</p>

<pre>        [ Bonn ]      --&gt; [ Berlin ]
        [ Frankfurt ] &lt;=&gt; [ Dresden ]
        [ Bonn ]      --&gt; [ Frankfurt ]
        [ Bonn ]      = &gt; [ Frankfurt ]
</pre>
<p><i>Graphviz</i></p>
<p>In addition there is a bit of magic that detects graphviz code, so input of the following form will also work:</p>

<pre>        digraph Graph1 {
                &quot;Bonn&quot; -&gt; &quot;Berlin&quot;
        }
</pre>
<p>Note that the magic detection only works for <b>named</b> graphs or graph with &quot;digraph&quot; at their start, so the following will not be detected as graphviz code because it looks exactly like valid Graph::Easy code at the start:</p>

<pre>        graph {
                &quot;Bonn&quot; -&gt; &quot;Berlin&quot;
        }
</pre>
<p>See Graph::Easy::Parser::Graphviz for more information about parsing graphs in the DOT language.</p>
<p><i>VCG</i></p>
<p>In addition there is a bit of magic that detects VCG code, so input of the following form will also work:</p>

<pre>        graph: {
                node: { title: Bonn; }
                node: { title: Berlin; }
                edge: { sourcename: Bonn; targetname: Berlin; }
        }
</pre>
<p>See Graph::Easy::Parser::VCG for more information about parsing graphs in the VCG language.</p> <h3>Input Syntax</h3>
<p>This is a <b>very</b> brief description of the syntax for the Graph::Easy language, for a full specification, please see Graph::Easy::Manual.</p>
<dl> 
<dt>nodes</dt> 
<dd>Nodes are rendered (or &quot;quoted&quot;, if you wish) with enclosing square brackets:  <pre>        [ Single node ]
        [ Node A ] --&gt; [ Node B ]
    </pre> <p>Anonymous nodes do not have a name and cannot be referred to again:</p>  <pre>        [ ] -&gt; [ Bonn ] -&gt; [ ]
    </pre> <p>This creates three nodes, two of them anonymous.</p> </dd> 
<dt>edges</dt> 
<dd>The edges between the nodes can have the following styles:  <pre>        -&gt;              solid
        =&gt;              double
        .&gt;              dotted
        ~&gt;              wave
        - &gt;             dashed
        .-&gt;             dot-dash
        ..-&gt;            dot-dot-dash
        = &gt;             double-dash
    </pre> <p>There are also the styles &quot;bold&quot;, &quot;wide&quot; and &quot;broad&quot;. Unlike the others, these can only be set via the (optional) edge attributes:</p>  <pre>        [ AB ] --&gt; { style: bold; } [ ABC ]
    </pre> <p>You can repeat each of the style-patterns as much as you like:</p>  <pre>        ---&gt;
        ==&gt;
        =&gt;
        ~~~~~&gt;
        ..-..-..-&gt;
    </pre> <p>Note that in patterns longer than one character, the entire pattern must be repeated e.g. all characters of the pattern must be present. Thus:</p>  <pre>        ..-..-..-&gt;      # valid dot-dot-dash
        ..-..-..&gt;       # invalid!
        .-.-.-&gt;         # valid dot-dash
        .-.-&gt;           # invalid!
    </pre> <p>In addition to the styles, the following two directions are possible:</p>  <pre>         --             edge without arrow heads
         --&gt;            arrow at target node (end point)
        &lt;--&gt;            arrow on both the source and target node
                        (end and start point)
    </pre> <p>Of course you can combine all directions with all styles. However, note that edges without arrows cannot use the shortcuts for styles:</p>  <pre>        ---             # valid
        .-.-            # valid
        .-              # invalid!
        -               # invalid!
        ~               # invalid!
    </pre> <p>Just remember to use at least two repititions of the full pattern for arrow-less edges.</p> <p>You can also give edges a label, either by inlining it into the style, or by setting it via the attributes:</p>  <pre>        [ AB ] --&gt; { style: bold; label: foo; } [ ABC ]
        -- foo --&gt;
        ... baz ...&gt;
        -- solid --&gt;
        == double ==&gt;
        .. dotted ..&gt;
        ~~ wave ~~&gt;
        -  dashed - &gt;
        =  double-dash = &gt;
        .- dot-dash .-&gt;
        ..- dot-dot-dash ..-&gt;
    </pre> <p>Note that the two patterns on the left and right of the label must be the same, and that there is a space between the left pattern and the label, as well as the label and the right pattern.</p> <p>You may use inline label only with edges that have an arrow. Thus:</p>  <pre>        &lt;-- label --&gt;   # valid
        -- label --&gt;    # valid
        -- label --     # invalid!
    </pre> <p>To use a label with an edge without arrow heads, use the attributes:</p>  <pre>        [ AB ] -- { label: edgelabel; } [ CD ]
    </pre> </dd> 
<dt>groups</dt> 
<dd>Round brackets are used to group nodes together:  <pre>        ( Cities:
                [ Bonn ] -&gt; [ Berlin ]
        )
    </pre> <p>Anonymous groups do not have a name and cannot be referred to again:</p>  <pre>        ( [ Bonn ] ) -&gt; [ Berlin ]
    </pre> <p>This creates an anonymous group with the node &quot;Bonn&quot; in it, and links it to the node &quot;Berlin&quot;.</p> </dd>
</dl>
<p>Please see Graph::Easy::Manual for a full description of the syntax rules.</p> <h3>Output</h3>
<p>The output will be a Graph::Easy object (unless overridden with &quot;use_class()&quot;), see the documentation for Graph::Easy what you can do with it.</p> <h2>EXAMPLES</h2>
<p>See Graph::Easy for an extensive list of examples.</p> <h2>METHODS</h2>
<p>&quot;Graph::Easy::Parser&quot; supports the following methods:</p> <h3><b>new()</b></h3>
<pre>        use Graph::Easy::Parser;
        my $parser = Graph::Easy::Parser-&gt;new();
</pre>
<p>Creates a new parser object. The valid parameters are:</p>

<pre>        debug
        fatal_errors
</pre>
<p>The first will enable debug output to STDERR:</p>

<pre>        my $parser = Graph::Easy::Parser-&gt;new( debug =&gt; 1 );
        $parser-&gt;from_text('[A] -&gt; [ B ]');
</pre>
<p>Setting &quot;fatal_errors&quot; to 0 will make parsing errors not die, but just set an error string, which can be retrieved with <b>error()</b>.</p>

<pre>        my $parser = Graph::Easy::Parser-&gt;new( fatal_errors =&gt; 0 );
        $parser-&gt;from_text(' foo ' );
        print $parser-&gt;error();
</pre>
<p>See also <b>catch_messages()</b> for how to catch errors and warnings.</p> <h3><b>reset()</b></h3>
<pre>        $parser-&gt;reset();
</pre>
<p>Reset the status of the parser, clear errors etc. Automatically called when you call any of the &quot;from_XXX()&quot; methods below.</p> <h3><b>use_class()</b></h3>
<pre>        $parser-&gt;use_class('node', 'Graph::Easy::MyNode');
</pre>
<p>Override the class to be used to constructs objects while parsing. The first parameter can be one of the following:</p>

<pre>        node
        edge
        graph
        group
</pre>
<p>The second parameter should be a class that is a subclass of the appropriate base class:</p>

<pre>        package Graph::Easy::MyNode;
        use base qw/Graph::Easy::Node/;
        # override here methods for your node class
        ######################################################
        # when overriding nodes, we also need ::Anon
        package Graph::Easy::MyNode::Anon;
        use base qw/Graph::Easy::MyNode/;
        use base qw/Graph::Easy::Node::Anon/;
        ######################################################
        # and :::Empty
        package Graph::Easy::MyNode::Empty;
        use base qw/Graph::Easy::MyNode/;
        ######################################################
        package main;
        use Graph::Easy::Parser;
        use Graph::Easy;
        use Graph::Easy::MyNode;
        use Graph::Easy::MyNode::Anon;
        use Graph::Easy::MyNode::Empty;
        my $parser = Graph::Easy::Parser;
        $parser-&gt;use_class('node', 'Graph::Easy::MyNode');
        my $graph = $parser-&gt;from_text(...);
</pre>
<p>The object $graph will now contain nodes that are of your custom class instead of plain &quot;Graph::Easy::Node&quot;.</p>
<p>When overriding nodes, you also should provide subclasses for &quot;Graph::Easy::Node::Anon&quot; and &quot;Graph::Easy::Node::Empty&quot;, and make these subclasses of your custom node class as shown above. For edges, groups and graphs, you need just one subclass.</p> <h3><b>from_text()</b></h3>
<pre>        my $graph = $parser-&gt;from_text( $text );
</pre>
<p>Create a Graph::Easy object from the textual description in $text.</p>
<p>Returns undef for error, you can find out what the error was with <b>error()</b>.</p>
<p>This method will reset any previous error, and thus the $parser object can be re-used to parse different texts by just calling &quot;from_text()&quot; multiple times.</p> <h3><b>from_file()</b></h3>
<pre>        my $graph = $parser-&gt;from_file( $filename );
        my $graph = Graph::Easy::Parser-&gt;from_file( $filename );
</pre>
<p>Creates a Graph::Easy object from the textual description in the file $filename.</p>
<p>The second calling style will create a temporary &quot;Graph::Easy::Parser&quot; object, parse the file and return the resulting &quot;Graph::Easy&quot; object.</p>
<p>Returns undef for error, you can find out what the error was with <b>error()</b> when using the first calling style.</p> <h3><b>error()</b></h3>
<pre>        my $error = $parser-&gt;error();
</pre>
<p>Returns the last error, or the empty string if no error occurred.</p>
<p>If you want to catch warnings from the parser, enable catching of warnings or errors:</p>

<pre>        $parser-&gt;catch_messages(1);
        # Or individually:
        # $parser-&gt;catch_warnings(1);
        # $parser-&gt;catch_errors(1);
        # something which warns or throws an error:
        ...
        if ($parser-&gt;error())
          {
          my @errors = $parser-&gt;errors();
          }
        if ($parser-&gt;warning())
          {
          my @warnings = $parser-&gt;warnings();
          }
</pre>
<p>See Graph::Easy::Base for more details on error/warning message capture.</p> <h3><b>parse_error()</b></h3>
<pre>        $parser-&gt;parse_error( $msg_nr, @params);
</pre>
<p>Sets an error message from a message number and replaces embedded templates like &quot;##param1##&quot; with the passed parameters.</p> <h3><b>_parse_attributes()</b></h3>
<pre>        my $attributes = $parser-&gt;_parse_attributes( $txt, $class );
        my ($att, $multiples) = $parser-&gt;_parse_attributes( $txt, $class );
</pre>
<p><b>Internal usage only</b>. Takes a text like this:</p>

<pre>        attribute: value;  attribute2 : value2;
</pre>
<p>and returns a hash with the attributes.</p>
<p>In list context, also returns the max count of multiple attributes, e.g. 3 when it encounters something like &quot;red|green|blue&quot;. When</p> <h2>EXPORT</h2>
<p>Exports nothing.</p> <h2>SEE ALSO</h2>
<p>Graph::Easy. Graph::Easy::Parser::Graphviz and Graph::Easy::Parser::VCG.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2004 - 2007 by Tels &lt;http://bloodgate.com&gt;</p>
<p>See the LICENSE file for information.</p>
