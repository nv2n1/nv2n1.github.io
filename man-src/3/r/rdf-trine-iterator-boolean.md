---
title: "RDF::Trine::Iterator::Boolean(3)"
name: "rdf-trine-iterator-boolean"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-iterator-boolean/"
description: "RDF::Trine::Iterator::Boolean – Iterator class for boolean query results"
---

<p>RDF::Trine::Iterator::Boolean – Iterator class for boolean query results</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine::Iterator::Boolean version 1.019</p> <h2>SYNOPSIS</h2>
<pre><code> use RDF::Trine::Iterator::Boolean;
 
 my $iterator = RDF::Trine::Iterator::Boolean-&gt;new( [1] );
 my $bool = $iterator-&gt;get_boolean;
 if ($bool) {
        print "Yes.\n";
 }</code></pre><h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Trine::Iterator class.</p>
<dl> 
<dt>&quot;new ( \@results, %args )&quot;</dt> 
 
<dt>&quot;new ( \&amp;results, %args )&quot;</dt> 
<dd>Returns a new SPARQL Result interator object. Results must be either an reference to an array containing results or a CODE reference that acts as an iterator, returning successive items when called, and returning undef when the iterator is exhausted. <p>$type should be one of: bindings, boolean, graph.</p> </dd> 
<dt>&quot;is_boolean&quot;</dt> 
<dd>Returns true if the underlying result is a boolean value.</dd> 
<dt>&quot;as_string ( $max_size [, \$count] )&quot;</dt> 
<dd>Returns a string serialization of the stream data.</dd> 
<dt>&quot;as_xml ( $max_size )&quot;</dt> 
<dd>Returns an XML serialization of the stream data.</dd> 
<dt>&quot;print_xml ( $fh, $max_size )&quot;</dt> 
<dd>Prints an XML serialization of the stream data to the filehandle $fh.</dd> 
<dt>&quot;as_json ( $max_size )&quot;</dt> 
<dd>Returns a JSON serialization of the stream data.</dd> 
<dt>&quot;construct_args&quot;</dt> 
<dd>Returns the arguments necessary to pass to the stream constructor _new to re-create this stream (assuming the same closure as the first</dd>
</dl> <h2>DEPENDENCIES</h2>
<p>JSON</p>
<p>Scalar::Util</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2012 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
