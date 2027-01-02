---
title: "RDF::Trine::Iterator::Graph(3)"
name: "rdf-trine-iterator-graph"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-iterator-graph/"
description: "RDF::Trine::Iterator::Graph – Iterator class for graph query results"
---

<p>RDF::Trine::Iterator::Graph – Iterator class for graph query results</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine::Iterator::Graph version 1.019</p> <h2>SYNOPSIS</h2>
<pre><code> use RDF::Trine::Iterator::Graph;
 
 my $iterator = RDF::Trine::Iterator::Graph-&gt;new( \&amp;data );
 while (my $st = $iterator-&gt;next) {
   # $st is a RDF::Trine::Statement object
   print $st-&gt;as_string;
 }</code></pre><h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Trine::Iterator class.</p>
<dl> 
<dt>&quot;new ( \@results, %args )&quot;</dt> 
 
<dt>&quot;new ( \&amp;results, %args )&quot;</dt> 
<dd>Returns a new SPARQL Result interator object. Results must be either an reference to an array containing results or a CODE reference that acts as an iterator, returning successive items when called, and returning undef when the iterator is exhausted. <p>$type should be one of: bindings, boolean, graph.</p> </dd> 
<dt>&quot;as_bindings ( $s, $p, $o )&quot;</dt> 
<dd>Returns the iterator as a Bindings iterator, using the supplied triple nodes to determine the variable bindings.</dd> 
<dt>&quot;materialize&quot;</dt> 
<dd>Returns a materialized version of the current graph iterator. The materialization process will leave this iterator empty. The materialized iterator that is returned should be used for any future need for the iterator's data.</dd> 
<dt>&quot;unique&quot;</dt> 
<dd>Returns a Graph iterator that ensures the returned statements are unique. While the underlying RDF graph is the same regardless of uniqueness, the iterator's serialization methods assume the results are unique, and so use this method before serialization. <p>Uniqueness is opt-in for efficiency concerns -- this method requires O(n) memory, and so may have noticeable effects on large graphs.</p> </dd> 
<dt>&quot;is_graph&quot;</dt> 
<dd>Returns true if the underlying result is an RDF graph.</dd> 
<dt>&quot;as_string ( $max_size [, \$count] )&quot;</dt> 
<dd>Returns a string table serialization of the stream data.</dd> 
<dt>&quot;as_xml ( $max_size )&quot;</dt> 
<dd>Returns an XML serialization of the stream data.</dd> 
<dt>&quot;print_xml ( $fh, $max_size )&quot;</dt> 
<dd>Prints an XML serialization of the stream data to the filehandle $fh.</dd> 
<dt>&quot;as_json ( $max_size )&quot;</dt> 
<dd>Returns a JSON serialization of the stream data.</dd> 
<dt>&quot;as_hashref&quot;</dt> 
<dd>Returns a hashref representing the model in an RDF/JSON-like manner. <p>See &quot;as_hashref&quot; at RDF::Trine::Model for full documentation of the hashref format.</p> </dd> 
<dt>&quot;construct_args&quot;</dt> 
<dd>Returns the arguments necessary to pass to the stream constructor _new to re-create this stream (assuming the same closure as the first</dd>
</dl> <h2>DEPENDENCIES</h2>
<p>JSON</p>
<p>Scalar::Util</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2012 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
