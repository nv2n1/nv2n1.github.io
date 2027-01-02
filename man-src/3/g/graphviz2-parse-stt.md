---
title: "GraphViz2::Parse::STT(3)"
name: "graphviz2-parse-stt"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphviz2-parse-stt/"
description: "GraphViz2::Parse::STT – Visualize a Set::FA::Element state transition table as a graph"
---

<p>GraphViz2::Parse::STT – Visualize a Set::FA::Element state transition table as a graph</p> <h2>SYNOPSIS</h2>
<pre><code>    use GraphViz2::Parse::STT;
    use File::Slurp; # For read_file().
    my $stt = read_file('sample.stt.1.dat');
    # no objects - quicker
    my $gd = GraphViz2::Parse::STT::to_graph($stt);
    # populate a GraphViz2 object with a Graph::Directed of a parser
    my $gv = GraphViz2-&gt;from_graph(GraphViz2::Parse::STT::graphvizify($gd));
    # visualise with another mode
    $gd = GraphViz2::Parse::STT::graphvizify($gd, 're_nodes'); # or 're_edges'
    # OO interface, using lazy-built attributes
    my $gvp = GraphViz2::Parse::STT-&gt;new(stt =&gt; $stt, mode =&gt; 're_structs');
    my $gd = $gvp-&gt;as_graph; # Graph::Directed object
    # or supply a suitable Graph::Directed object
    my $gvp = GraphViz2::Parse::STT-&gt;new(as_graph =&gt; $gd);
    # then get the GraphViz2 object
    my $gv = $gvp-&gt;graph;
    # DEPRECATED ways to get $gvp with populated $gv
    my $gvp = GraphViz2::Parse::STT-&gt;new;
    $gvp-&gt;create(stt =&gt; $stt);
    my $gv = $gvp-&gt;graph;
    # or give it a pre-set-up GraphViz2 object
    my $gv = GraphViz2-&gt;new(...);
    my $gvp = GraphViz2::Parse::STT-&gt;new(graph =&gt; $gv);
    # call -&gt;create as above
    # produce a visualisation
    my $format = shift || 'svg';
    my $output_file = shift || "output.$format";
    $gv-&gt;run(format =&gt; $format, output_file =&gt; $output_file);</code></pre><p>See t/gen.parse.stt.t.</p><p>Note: t/sample.stt.2.dat is output from Graph::Easy::Marpa::DFA V 0.70, and can be used instead of t/sample.stt.1.dat in the above code.</p><h2>DESCRIPTION</h2>
<p>Takes a Set::FA::Element-style state transition table and converts it into a Graph::Directed object, or directly into a GraphViz2 object.</p> <h2>FUNCTIONS</h2>
<p>This is the recommended interface.</p> <h3>to_graph</h3>
<pre>    my $gd = GraphViz2::Parse::STT::to_graph($stt);
</pre>
<p>Given STT text, returns a Graph::Directed object describing the finite state machine for it.</p>
<p>The nodes are all states, and the edges are regular expressions that cause a transition to another state.</p> <h3>graphvizify</h3>
<pre>    my $gv = GraphViz2-&gt;from_graph(GraphViz2::Parse::STT::graphvizify($gd, $mode));
</pre>
<p>Mutates the given graph object to add to it the &quot;graphviz&quot; attributes visualisation &quot;hints&quot; that will make the &quot;from_graph&quot; in GraphViz2 method visualise this regular expression in the most meaningful way, including labels and groupings.</p>
<p>It is idempotent, but in &quot;re_nodes&quot; mode, it deletes the transition edges and replaces them with additional nodes and edges.</p>
<p>If a second argument is given, it will be the visualisation &quot;mode&quot;. The default is &quot;re_structs&quot;. Also available is &quot;re_nodes&quot;, and &quot;re_edges&quot; where the regular expressions are simply added as labels to the state-transition edges.</p>
<p>Returns the graph object for convenience.</p> <h2>METHODS</h2>
<p>This is a Moo class, but with a recommended functional interface.</p> <h3>Constructor attributes</h3>
<p><i>stt</i></p>
<p>Text with a state transition table, with a Perl-ish list of arrayrefs, each with 3 elements.</p>
<p>That is, it is the <i>contents</i> of the arrayref 'transitions', which is one of the keys in the parameter list to Set::FA::Element's <b>new()</b>.</p>
<p>A quick summary of each element of this list, where each element is an arrayref with 3 elements:</p>
<dl> 
<dt>o [0] A state name</dt> 
 
<dt>o [1] A regexp</dt> 
 
<dt>o [2] Another state name (which may be the same as the first)</dt> 

</dl>
<p>The DFA in Set::FA::Element tests the 'current' state against the state name ([0]), and for each state name which matches, tests the regexp ([1]) against the next character in the input stream. The first regexp to match causes the DFA to transition to the state named in the 3rd element of the arrayref ([2]).</p>
<p>See <i>t/sample.stt.1.dat</i> for an example.</p>
<p>This key is optional. You need to provide it by the time you access either the &quot;as_graph&quot; or &quot;graph&quot;.</p>
<p><i>as_graph</i></p>
<p>The Graph::Directed object to use. If not given, will be lazily built on access, from the &quot;stt&quot;.</p>
<p><i>graph</i></p>
<p>The GraphViz2 object to use. This allows you to configure it as desired.</p>
<p>This key is optional. If provided, the &quot;create&quot; method will populate it. If not, it will have these defaults, lazy-built and populated from the &quot;as_graph&quot;.</p>

<pre>    my $gv = GraphViz2-&gt;new(
            edge   =&gt; {color =&gt; 'grey'},
            global =&gt; {directed =&gt; 1},
            graph  =&gt; {rankdir =&gt; 'TB'},
            node   =&gt; {color =&gt; 'blue', shape =&gt; 'oval'},
    );
</pre>
<p><i>mode</i></p>
<p>The mode to be used by &quot;graphvizify&quot;.</p> <h3>create(regexp =&gt; $regexp, mode =&gt; $mode)</h3>
<p>DEPRECATED. Mutates the object to set the &quot;stt&quot; attribute, then accesses the &quot;as_graph&quot; attribute (possibly lazy-building it), then &quot;graphvizify&quot;s its &quot;as_graph&quot; attribute with that information, then &quot;from_graph&quot;s its &quot;graph&quot;.</p>
<p>Returns $self for method chaining.</p> <h2>THANKS</h2>
<p>Many thanks are due to the people who chose to make Graphviz &lt;http://www.graphviz.org/&gt; Open Source.</p>
<p>And thanks to Leon Brocard &lt;http://search.cpan.org/~lbrocard/&gt;, who wrote GraphViz, and kindly gave me co-maint of the module.</p> <h2>AUTHOR</h2>
<p>GraphViz2 was written by Ron Savage <i>&lt;ron@savage.net.au&gt;</i> in 2011.</p>
<p>Home page: &lt;http://savage.net.au/index.html&gt;.</p> <h2>COPYRIGHT</h2>
<p>Australian copyright (c) 2011, Ron Savage.</p>
<p>All Programs of mine are 'OSI Certified Open Source Software'; you can redistribute them and/or modify them under the terms of The Perl License, a copy of which is available at: http://dev.perl.org/licenses/</p>
