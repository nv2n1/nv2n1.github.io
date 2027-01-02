---
title: "GraphViz2::Parse::Regexp(3)"
name: "graphviz2-parse-regexp"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphviz2-parse-regexp/"
description: "GraphViz2::Parse::Regexp – Visualize a Perl regular expression as a graph"
---

<p>GraphViz2::Parse::Regexp – Visualize a Perl regular expression as a graph</p> <h2>SYNOPSIS</h2>
<pre><code>    use GraphViz2::Parse::Regexp;
    # no objects - quicker
    my $gd = GraphViz2::Parse::Regexp::to_graph('(([abcd0-9])|(foo))');
    # populate a GraphViz2 object with a Graph::Directed of a regexp
    my $gv = GraphViz2-&gt;from_graph(GraphViz2::Parse::Regexp::graphvizify($gd));
    # OO interface, using lazy-built attributes
    my $gvre = GraphViz2::Parse::Regexp-&gt;new(regexp =&gt; $regexp);
    my $gd = $gvre-&gt;as_graph; # Graph::Directed object
    # or supply a suitable Graph::Directed object
    my $gvre = GraphViz2::Parse::Regexp-&gt;new(as_graph =&gt; $gd);
    # then get the GraphViz2 object
    my $gv = $gvre-&gt;graph;
    # DEPRECATED ways to get $gvre with populated $gv
    my $gvre = GraphViz2::Parse::Regexp-&gt;new;
    $gvre-&gt;create(regexp =&gt; '(([abcd0-9])|(foo))');
    my $gv = $gvre-&gt;graph;
    # or give it a pre-set-up GraphViz2 object
    my $gv = GraphViz2-&gt;new(...);
    my $gvre = GraphViz2::Parse::Regexp-&gt;new(graph =&gt; $gv);
    # call -&gt;create as above
    # produce a visualisation
    my $format = shift || 'svg';
    my $output_file = shift || "output.$format";
    $gv-&gt;run(format =&gt; $format, output_file =&gt; $output_file);</code></pre><p>See t/gen.parse.regexp.t.</p><h2>DESCRIPTION</h2>
<p>Takes a Perl regular expression and converts it into a Graph::Directed object, or directly into a GraphViz2 object.</p> <h2>FUNCTIONS</h2>
<p>This is the recommended interface.</p> <h3>to_graph</h3>
<pre>    my $gd = GraphViz2::Parse::Regexp::to_graph('(([abcd0-9])|(foo))');
</pre>
<p>Given a Perl regular expression, returns a Graph::Directed object describing the finite state machine for it.</p> <h3>graphvizify</h3>
<pre>    my $gv = GraphViz2-&gt;from_graph(GraphViz2::Parse::Regexp::graphvizify($gd));
</pre>
<p>Mutates the given graph object to add to it the &quot;graphviz&quot; attributes visualisation &quot;hints&quot; that will make the &quot;from_graph&quot; in GraphViz2 method visualise this regular expression in the most meaningful way, including labels and groupings.</p>
<p>It is idempotent as it simply sets the &quot;graphviz&quot; attribute of the relevant graph entities.</p>
<p>Returns the graph object for convenience.</p> <h2>METHODS</h2>
<p>This is a Moo class, but with a recommended functional interface.</p> <h3>Constructor attributes</h3>
<p><i>regexp</i></p>
<p>The regular expression to use.</p>
<p>This key is optional. You need to provide it by the time you access either the &quot;as_graph&quot; or &quot;graph&quot;.</p>
<p><i>as_graph</i></p>
<p>The Graph::Directed object to use. If not given, will be lazily built on access, from the &quot;regexp&quot;.</p>
<p><i>graph</i></p>
<p>The GraphViz2 object to use. This allows you to configure it as desired.</p>
<p>This key is optional. If provided, the &quot;create&quot; method will populate it. If not, it will have these defaults, lazy-built and populated from the &quot;as_graph&quot;.</p>

<pre>    my $gv = GraphViz2-&gt;new(
            edge   =&gt; {color =&gt; 'grey'},
            global =&gt; {directed =&gt; 1},
            graph  =&gt; {rankdir =&gt; 'TB'},
            node   =&gt; {color =&gt; 'blue', shape =&gt; 'oval'},
    );
</pre> <h3>create(regexp =&gt; $regexp)</h3>
<p>DEPRECATED. Mutates the object to set the &quot;regexp&quot; attribute, then accesses the &quot;as_graph&quot; attribute (possibly lazy-building it), then &quot;graphvizify&quot;s its &quot;as_graph&quot; attribute with that information, then &quot;from_graph&quot;s its &quot;graph&quot;.</p>
<p>Returns $self for method chaining.</p> <h2>THANKS</h2>
<p>Many thanks are due to the people who chose to make Graphviz &lt;http://www.graphviz.org/&gt; Open Source.</p>
<p>And thanks to Leon Brocard &lt;http://search.cpan.org/~lbrocard/&gt;, who wrote GraphViz, and kindly gave me co-maint of the module.</p> <h2>AUTHOR</h2>
<p>GraphViz2 was written by Ron Savage <i>&lt;ron@savage.net.au&gt;</i> in 2011.</p>
<p>Home page: &lt;http://savage.net.au/index.html&gt;.</p> <h2>COPYRIGHT</h2>
<p>Australian copyright (c) 2011, Ron Savage.</p>
<p>All Programs of mine are 'OSI Certified Open Source Software'; you can redistribute them and/or modify them under the terms of The Perl License, a copy of which is available at: http://dev.perl.org/licenses/</p>
