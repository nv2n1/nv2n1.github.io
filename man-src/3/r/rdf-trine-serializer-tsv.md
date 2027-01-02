---
title: "RDF::Trine::Serializer::TSV(3)"
name: "rdf-trine-serializer-tsv"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-serializer-tsv/"
description: "RDF::Trine::Serializer::TSV – TSV Serializer"
---

<p>RDF::Trine::Serializer::TSV – TSV Serializer</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine::Store version 1.019</p> <h2>SYNOPSIS</h2>
<pre><code> use RDF::Trine::Serializer::TSV;
 my $serializer = RDF::Trine::Serializer::TSV-&gt;new();</code></pre><h2>DESCRIPTION</h2>
<p>The RDF::Trine::Serializer::TSV class provides an API for serializing RDF graphs to the TSV syntax.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Trine::Serializer class.</p>
<dl> 
<dt>&quot;new&quot;</dt> 
<dd>Returns a new TSV serializer object.</dd> 
<dt>&quot;serialize_model_to_file ( $fh, $model )&quot;</dt> 
<dd>Serializes the $model to TSV, printing the results to the supplied filehandle &quot;&lt;$fh&quot;&gt;.</dd> 
<dt>&quot;serialize_model_to_string ( $model )&quot;</dt> 
<dd>Serializes the $model to TSV, returning the result as a string.</dd> 
<dt>&quot;serialize_iterator_to_file ( $file, $iter )&quot;</dt> 
<dd>Serializes the iterator to TSV, printing the results to the supplied filehandle &quot;&lt;$fh&quot;&gt;.</dd> 
<dt>&quot;serialize_iterator_to_string ( $iter )&quot;</dt> 
<dd>Serializes the iterator to TSV, returning the result as a string.</dd> 
<dt>&quot;result_as_string ( $result, \@names )&quot;</dt> 
<dd>Returns a string with the bound terms of the given RDF::Trine::VariableBindings corresponding to the given @names serialized in N-Triples format, separated by tab characters.</dd> 
<dt>&quot;statement_as_string ( $st )&quot;</dt> 
<dd>Returns a string with the nodes of the given RDF::Trine::Statement serialized in N-Triples format, separated by tab characters.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>&lt;http://www.w3.org/TR/rdf-testcases/#ntriples&gt;</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2012 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
