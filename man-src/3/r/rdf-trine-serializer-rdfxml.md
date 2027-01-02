---
title: "RDF::Trine::Serializer::RDFXML(3)"
name: "rdf-trine-serializer-rdfxml"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-serializer-rdfxml/"
description: "RDF::Trine::Serializer::RDFXML – RDF/XML Serializer"
---

<p>RDF::Trine::Serializer::RDFXML – RDF/XML Serializer</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine::Serializer::RDFXML version 1.019</p> <h2>SYNOPSIS</h2>
<pre><code> use RDF::Trine::Serializer::RDFXML;
 my $serializer = RDF::Trine::Serializer::RDFXML-&gt;new( namespaces =&gt; { ex =&gt; 'http://example/' } );
 print $serializer-&gt;serialize_model_to_string($model);</code></pre><h2>DESCRIPTION</h2>
<p>The RDF::Trine::Serializer::Turtle class provides an API for serializing RDF graphs to the RDF/XML syntax.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Trine::Serializer class.</p>
<dl> 
<dt>&quot;new ( namespaces =&gt; \%namespaces, base_uri =&gt; $baseuri )&quot;</dt> 
<dd>Returns a new RDF/XML serializer object.</dd> 
<dt>&quot;serialize_model_to_file ( $fh, $model )&quot;</dt> 
<dd>Serializes the $model to RDF/XML, printing the results to the supplied filehandle &quot;&lt;$fh&quot;&gt;.</dd> 
<dt>&quot;serialize_model_to_string ( $model )&quot;</dt> 
<dd>Serializes the $model to RDF/XML, returning the result as a string.</dd> 
<dt>&quot;serialize_iterator_to_file ( $file, $iter )&quot;</dt> 
<dd>Serializes the iterator to RDF/XML, printing the results to the supplied filehandle &quot;&lt;$fh&quot;&gt;.</dd> 
<dt>&quot;serialize_iterator_to_string ( $iter )&quot;</dt> 
<dd>Serializes the iterator to RDF/XML, returning the result as a string.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>&lt;http://www.w3.org/TR/rdf-syntax-grammar/&gt;</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2012 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
