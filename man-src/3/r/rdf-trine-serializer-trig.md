---
title: "RDF::Trine::Serializer::TriG(3)"
name: "rdf-trine-serializer-trig"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-serializer-trig/"
description: "RDF::Trine::Serializer::TriG – TriG Serializer"
---

<p>RDF::Trine::Serializer::TriG – TriG Serializer</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine::Serializer::TriG version 1.019</p> <h2>SYNOPSIS</h2>
<pre><code> use RDF::Trine::Serializer::TriG;
 my $serializer = RDF::Trine::Serializer::TriG-&gt;new();</code></pre><h2>DESCRIPTION</h2>
<p>The RDF::Trine::Serializer::TriG class provides an API for serializing RDF graphs to the TriG syntax.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Trine::Serializer class.</p>
<dl> 
<dt>&quot;new&quot;</dt> 
<dd>Returns a new TriG serializer object.</dd> 
<dt>&quot;serialize_model_to_file ( $fh, $model )&quot;</dt> 
<dd>Serializes the $model to TriG, printing the results to the supplied filehandle &quot;&lt;$fh&quot;&gt;.</dd> 
<dt>&quot;serialize_model_to_string ( $model )&quot;</dt> 
<dd>Serializes the $model to TriG, returning the result as a string.</dd> 
<dt>&quot;serialize_iterator_to_file ( $file, $iter )&quot;</dt> 
<dd>Serializes the iterator to TriG, printing the results to the supplied filehandle &quot;&lt;$fh&quot;&gt;.</dd> 
<dt>&quot;serialize_iterator_to_string ( $iter )&quot;</dt> 
<dd>Serializes the iterator to TriG, returning the result as a string.</dd> 
<dt>&quot;statement_as_string ( $st )&quot;</dt> 
<dd>Returns a string with the supplied RDF::Trine::Statement::Quad object serialized as TriG, ending in a DOT and newline.</dd> 
<dt>&quot;node_as_concise_string&quot;</dt> 
<dd>Returns a string representation using common Turtle syntax shortcuts (e.g. for numeric literals).</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>&lt;http://sw.deri.org/2008/07/n-quads/&gt;</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2012 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
