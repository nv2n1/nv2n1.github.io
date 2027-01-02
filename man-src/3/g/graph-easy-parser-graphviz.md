---
title: "Graph::Easy::Parser::Graphviz(3)"
name: "graph-easy-parser-graphviz"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-easy-parser-graphviz/"
description: "Graph::Easy::Parser::Graphviz – Parse Graphviz text into Graph::Easy"
---

<p>Graph::Easy::Parser::Graphviz – Parse Graphviz text into Graph::Easy</p> <h2>SYNOPSIS</h2>
<pre><code>        # creating a graph from a textual description
        use Graph::Easy::Parser::Graphviz;
        my $parser = Graph::Easy::Parser::Graphviz-&gt;new();
        my $graph = $parser-&gt;from_text(
                "digraph MyGraph { \n" .
                "       Bonn -&gt; \"Berlin\" \n }"
        );
        print $graph-&gt;as_ascii();
        print $parser-&gt;from_file('mygraph.dot')-&gt;as_ascii();</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Graph::Easy::Parser::Graphviz&quot; parses the text format from the DOT language use by Graphviz and constructs a &quot;Graph::Easy&quot; object from it.</p>
<p>The resulting object can than be used to layout and output the graph in various formats.</p>
<p>Please see the Graphviz manual for a full description of the syntax rules of the DOT language.</p> <h3>Output</h3>
<p>The output will be a Graph::Easy object (unless overridden with &quot;use_class()&quot;), see the documentation for Graph::Easy what you can do with it.</p> <h3>Attributes</h3>
<p>Attributes will be remapped to the proper Graph::Easy attribute names and values, as much as possible.</p>
<p>Anything else will be converted to custom attributes starting with &quot;x-dot-&quot;. So &quot;ranksep: 2&quot; will become &quot;x-dot-ranksep: 2&quot;.</p> <h2>METHODS</h2>
<p>&quot;Graph::Easy::Parser::Graphviz&quot; supports the same methods as its parent class &quot;Graph::Easy::Parser&quot;:</p> <h3><b>new()</b></h3>
<pre>        use Graph::Easy::Parser::Graphviz;
        my $parser = Graph::Easy::Parser::Graphviz-&gt;new();
</pre>
<p>Creates a new parser object. There are two valid parameters:</p>

<pre>        debug
        fatal_errors
</pre>
<p>Both take either a false or a true value.</p>

<pre>        my $parser = Graph::Easy::Parser::Graphviz-&gt;new( debug =&gt; 1 );
        $parser-&gt;from_text('digraph G { A -&gt; B }');
</pre> <h3><b>reset()</b></h3>
<pre>        $parser-&gt;reset();
</pre>
<p>Reset the status of the parser, clear errors etc. Automatically called when you call any of the &quot;from_XXX()&quot; methods below.</p> <h3><b>use_class()</b></h3>
<pre>        $parser-&gt;use_class('node', 'Graph::Easy::MyNode');
</pre>
<p>Override the class to be used to constructs objects while parsing.</p>
<p>See Graph::Easy::Parser for further information.</p> <h3><b>from_text()</b></h3>
<pre>        my $graph = $parser-&gt;from_text( $text );
</pre>
<p>Create a Graph::Easy object from the textual description in $text.</p>
<p>Returns undef for error, you can find out what the error was with <b>error()</b>.</p>
<p>This method will reset any previous error, and thus the $parser object can be re-used to parse different texts by just calling &quot;from_text()&quot; multiple times.</p> <h3><b>from_file()</b></h3>
<pre>        my $graph = $parser-&gt;from_file( $filename );
        my $graph = Graph::Easy::Parser-&gt;from_file( $filename );
</pre>
<p>Creates a Graph::Easy object from the textual description in the file $filename.</p>
<p>The second calling style will create a temporary parser object, parse the file and return the resulting &quot;Graph::Easy&quot; object.</p>
<p>Returns undef for error, you can find out what the error was with <b>error()</b> when using the first calling style.</p> <h3><b>error()</b></h3>
<pre>        my $error = $parser-&gt;error();
</pre>
<p>Returns the last error, or the empty string if no error occurred.</p> <h3><b>parse_error()</b></h3>
<pre>        $parser-&gt;parse_error( $msg_nr, @params);
</pre>
<p>Sets an error message from a message number and replaces embedded templates like &quot;##param1##&quot; with the passed parameters.</p> <h2>CAVEATS</h2>
<p>The parser has problems with the following things:</p>
<dl> 
<dt>encoding and charset attribute</dt> 
<dd>The parser assumes the input to be &quot;utf-8&quot;. Input files in &lt;code&gt;Latin1&lt;/code&gt; are not parsed properly, even when they have the charset attribute set.</dd> 
<dt>shape=record</dt> 
<dd>Nodes with shape record are only parsed properly when the label does not contain groups delimited by &quot;{&quot; and &quot;}&quot;, so the following is parsed wrongly:  <pre>        node1 [ shape=record, label=&quot;A|{B|C}&quot; ]
    </pre> </dd> 
<dt>default shape</dt> 
<dd>The default shape for a node is 'rect', opposed to 'circle' as dot renders nodes.</dd> 
<dt>attributes</dt> 
<dd>Some attributes are <b>not</b> remapped properly to what Graph::Easy expects, thus losing information, either because Graph::Easy doesn't support this feature yet, or because the mapping is incomplete. <p>Some attributes meant only for nodes or edges etc. might be incorrectly applied to other objects, resulting in unnec. warnings while parsing.</p> <p>Attributes not valid in the original DOT language are silently ignored by dot, but result in a warning when parsing under Graph::Easy. This helps catching all these pesky misspellings, but it's not yet possible to disable these warnings.</p> </dd> 
<dt>comments</dt> 
<dd>Comments written in the source code itself are discarded. If you want to have comments on the graph, clusters, nodes or edges, use the attribute &quot;comment&quot;. These are correctly read in and stored, and then output into the different formats, too.</dd>
</dl> <h2>EXPORT</h2>
<p>Exports nothing.</p> <h2>SEE ALSO</h2>
<p>Graph::Easy, Graph::Reader::Dot.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2005 - 2007 by Tels &lt;http://bloodgate.com&gt;</p>
<p>See the LICENSE file for information.</p>
