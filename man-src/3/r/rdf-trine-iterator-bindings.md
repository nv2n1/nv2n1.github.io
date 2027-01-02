---
title: "RDF::Trine::Iterator::Bindings(3)"
name: "rdf-trine-iterator-bindings"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-iterator-bindings/"
description: "RDF::Trine::Iterator::Bindings – Iterator class for bindings query results"
---

<p>RDF::Trine::Iterator::Bindings – Iterator class for bindings query results</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine::Iterator::Bindings version 1.019</p> <h2>SYNOPSIS</h2>
<pre><code> use RDF::Trine::Iterator::Bindings;
 
 my $iterator = RDF::Trine::Iterator::Bindings-&gt;new( \&amp;data, \@names );
 while (my $row = $iterator-&gt;next) {
   # $row is a HASHref containing variable name -&gt; RDF Term bindings
   my @vars = keys %$row;
   print $row-&gt;{ 'var' }-&gt;as_string;
 }</code></pre><h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Trine::Iterator class.</p>
<dl> 
<dt>&quot;new ( \@results, \@names, %args )&quot;</dt> 
 
<dt>&quot;new ( \&amp;results, \@names, %args )&quot;</dt> 
<dd>Returns a new SPARQL Result interator object. Results must be either a reference to an array containing results or a CODE reference that acts as an iterator, returning successive items when called, and returning undef when the iterator is exhausted.</dd> 
<dt>&quot;materialize&quot;</dt> 
<dd>Returns a materialized version of the current binding iterator. The materialization process will leave this iterator empty. The materialized iterator that is returned should be used for any future need for the iterator's data.</dd> 
<dt>&quot;project ( @columns )&quot;</dt> 
<dd>Returns a new stream that projects the current bindings to only the given columns.</dd> 
<dt>&quot;join_streams ( $stream, $stream )&quot;</dt> 
<dd>Performs a natural, nested loop join of the two streams, returning a new stream of joined results.</dd> 
<dt>&quot;nested_loop_join ( $outer, $inner )&quot;</dt> 
<dd>Performs a natural, nested loop join of the two streams, returning a new stream of joined results. <p>Note that the values from the $inner iterator are fully materialized for this join, and the results of the join are in the order of values from the $outer iterator. This suggests that:</p> <p>* If sorting needs to be preserved, the $outer iterator should be used to determine the result ordering.</p> <p>* If one iterator is much smaller than the other, it should likely be used as the $inner iterator since materialization will require less total memory.</p> </dd> 
<dt>&quot;sorted_by&quot;</dt> 
 
<dt>&quot;binding_value_by_name ( $name )&quot;</dt> 
<dd>Returns the binding of the named variable in the current result.</dd> 
<dt>&quot;binding_value ( $i )&quot;</dt> 
<dd>Returns the binding of the $i-th variable in the current result.</dd> 
<dt>&quot;binding_values&quot;</dt> 
<dd>Returns a list of the binding values from the current result.</dd> 
<dt>&quot;binding_names&quot;</dt> 
<dd>Returns a list of the binding names.</dd> 
<dt>&quot;binding_name ( $i )&quot;</dt> 
<dd>Returns the name of the $i-th result column.</dd> 
<dt>&quot;bindings_count&quot;</dt> 
<dd>Returns the number of variable bindings in the current result.</dd> 
<dt>&quot;is_bindings&quot;</dt> 
<dd>Returns true if the underlying result is a set of variable bindings.</dd> 
<dt>&quot;as_json ( $max_size )&quot;</dt> 
<dd>Returns a JSON serialization of the stream data.</dd> 
<dt>&quot;as_xml ( $max_size )&quot;</dt> 
<dd>Returns an XML serialization of the stream data.</dd> 
<dt>&quot;as_string ( $max_size [, \$count] )&quot;</dt> 
<dd>Returns a string table serialization of the stream data.</dd> 
<dt>&quot;as_statements ( $pattern | @names )&quot;</dt> 
<dd>Returns a RDF::Trine::Iterator::Graph with the statements of the stream. <p>If $pattern, an RDF::Trine::Pattern object, is given as an argument, each of its triples are instantiated with variable bindings from each row of the iterator, and returned as RDF::Trine::Statement objects from a new RDF::Trine::Iterator::Graph iterator.</p> <p>If 3 variable @names are supplied, their corresponding variable bindings in each row of the iterator are used (in order) as the subject, predicate, and object of new RDF::Trine::Statement objects and returned from a new RDF::Trine::Iterator::Graph iterator.</p> </dd> 
<dt>&quot;print_xml ( $fh, $max_size )&quot;</dt> 
<dd>Prints an XML serialization of the stream data to the filehandle $fh.</dd> 
<dt>&quot;construct_args&quot;</dt> 
<dd>Returns the arguments necessary to pass to the stream constructor _new to re-create this stream (assuming the same closure as the first argument).</dd>
</dl> <h2>DEPENDENCIES</h2>
<p>JSON</p>
<p>Scalar::Util</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2012 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
