---
title: "RDF::Trine::Serializer::RDFPatch(3)"
name: "rdf-trine-serializer-rdfpatch"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-serializer-rdfpatch/"
description: "RDF::Trine::Serializer::RDFPatch – RDF-Patch Serializer"
---

<p>RDF::Trine::Serializer::RDFPatch – RDF-Patch Serializer</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine::Serializer::RDFPatch version 1.019</p> <h2>SYNOPSIS</h2>
<pre><code> use RDF::Trine::Serializer::RDFPatch;
 my $serializer = RDF::Trine::Serializer::RDFPatch-&gt;new();</code></pre><h2>DESCRIPTION</h2>
<p>The RDF::Trine::Serializer::RDFPatch class provides an API for serializing RDF graphs to the RDF-Patch syntax.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Trine::Serializer class.</p>
<dl> 
<dt>&quot;new&quot;</dt> 
<dd>Returns a new RDF-Patch serializer object.</dd> 
<dt>&quot;serialize_model_to_file ( $fh, $model )&quot;</dt> 
<dd>Serializes the $model to RDF-Patch, printing the results to the supplied filehandle &quot;&lt;$fh&quot;&gt;.</dd> 
<dt>&quot;serialize_model_to_string ( $model )&quot;</dt> 
<dd>Serializes the $model to RDF-Patch, returning the result as a string.</dd> 
<dt>&quot;serialize_iterator_to_file ( $file, $iter )&quot;</dt> 
<dd>Serializes the iterator to RDF-Patch, printing the results to the supplied filehandle &quot;&lt;$fh&quot;&gt;.</dd> 
<dt>&quot;serialize_iterator_to_string ( $iter )&quot;</dt> 
<dd>Serializes the iterator to RDF-Patch, returning the result as a string.</dd>
</dl> <h2>NOTES</h2>
<p>As described in &quot;as_ntriples&quot; in RDF::Trine::Node::Resource, serialization will decode any punycode &lt;http://www.ietf.org/rfc/rfc3492.txt&gt; that is included in the IRI, and serialize it using unicode codepoint escapes.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>&lt;http://afs.github.io/rdf-patch/&gt;</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2012 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
