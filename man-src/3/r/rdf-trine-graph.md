---
title: "RDF::Trine::Graph(3)"
name: "rdf-trine-graph"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-graph/"
description: "RDF::Trine::Graph – Materialized RDF Graphs for testing isomorphism"
---

<p>RDF::Trine::Graph – Materialized RDF Graphs for testing isomorphism</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine::Graph version 1.019</p> <h2>SYNOPSIS</h2>
<pre><code>  use RDF::Trine::Graph;
  my $a = RDF::Trine::Graph-&gt;new( $model_a );
  my $b = RDF::Trine::Graph-&gt;new( $model_b );
  print "graphs are " . ($a-&gt;equals( $b ) ? "the same" : "different");</code></pre><h2>DESCRIPTION</h2>
<p>RDF::Trine::Graph provdes a mechanism for testing graph isomorphism based on graph triples from either a RDF::Trine::Model or a RDF::Trine::Iterator. Isomorphism testing requires materializing all of a graph's triples in memory, and so should be used carefully in situations with large graphs.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;new ( $model )&quot;</dt> 
 
<dt>&quot;new ( $iterator )&quot;</dt> 
<dd>Returns a new graph from the given RDF::Trine::Model or RDF::Trine::Iterator::Graph object.</dd> 
<dt>&quot;equals ( $graph )&quot;</dt> 
<dd>Returns true if the invocant and $graph represent two equal RDF graphs (e.g. there exists a bijection between the RDF statements of the invocant and $graph).</dd> 
<dt>&quot;is_subgraph_of ( $graph )&quot;</dt> 
<dd>Returns true if the invocant is a subgraph of $graph. (i.e. there exists an injection of RDF statements from the invocant to $graph.)</dd> 
<dt>&quot;injection_map ( $graph )&quot;</dt> 
<dd>If the invocant is a subgraph of $graph, returns a mapping of blank node identifiers from the invocant graph to $graph as a hashref. Otherwise returns false. The solution is not always unique; where there exist multiple solutions, the solution returned is arbitrary.</dd> 
<dt>&quot;split_blank_statements&quot;</dt> 
<dd>Returns two array refs, containing triples with blank nodes and triples without any blank nodes, respectively.</dd> 
<dt>&quot;get_statements&quot;</dt> 
<dd>Returns a RDF::Trine::Iterator::Graph object for the statements in this graph.</dd> 
<dt>&quot;error&quot;</dt> 
<dd>Returns an error string explaining the last failed &quot;equal&quot; call.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2012 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
