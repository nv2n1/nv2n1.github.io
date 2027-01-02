---
title: "RDF::Trine::Serializer::RDFa(3)"
name: "rdf-trine-serializer-rdfa"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-serializer-rdfa/"
description: "RDF::Trine::Serializer::RDFa – RDFa Serializer for RDF::Trine"
---

<p>RDF::Trine::Serializer::RDFa – RDFa Serializer for RDF::Trine</p> <h2>SYNOPSIS</h2>
<pre><code> use RDF::Trine::Serializer;
 my $s = RDF::Trine::Serializer-&gt;new('RDFa', style =&gt; 'HTML::Hidden');
 my $string = $s-&gt;serialize_model_to_string($model);</code></pre><h2>DESCRIPTION</h2>
<p>The RDF::Trine::Serializer class provides an API for serializing RDF graphs to strings and files. This subclass provides RDFa serialization via RDF::RDFa::Generator.</p>
<p>It is intended that this module will replace the RDF::Trine compatibility methods in RDF::RDFa::Generator, which are now deprecated. This is done to allow both RDF::Trine and Attean to use it, but not require them as dependencies.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Trine::Serializer class.</p>
<dl> 
<dt>&quot;new&quot;</dt> 
<dd>Returns a new RDFa serializer object. It can any arguments are passed on to RDF::RDFa::Generator, see it's documentation for details. This includes a &quot;style&quot; argument that names a module that formats the output. In addition, a &quot;generator_options&quot; argument may be passed. This is passed to the generator's &quot;create_document&quot; methods as options, and are typically used for style-specific configuration.</dd> 
<dt>&quot;serialize_model_to_file ( $fh, $model )&quot;</dt> 
<dd>Serializes the $model to RDFa, printing the results to the supplied filehandle &quot;&lt;$fh&quot;&gt;.</dd> 
<dt>&quot;serialize_model_to_string ( $model )&quot;</dt> 
<dd>Serializes the $model to RDFa, returning the result as a string.</dd> 
<dt>&quot;serialize_iterator_to_file ( $file, $iter )&quot;</dt> 
<dd>Serializes the iterator to RDFa, printing the results to the supplied filehandle &quot;&lt;$fh&quot;&gt;.</dd> 
<dt>&quot;serialize_iterator_to_string ( $iter )&quot;</dt> 
<dd>Serializes the iterator to RDFa, returning the result as a string.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/kjetilk/p5-rdf-trine-serializer-rdfa/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>RDF::RDFa::Generator, RDF::Trine, Attean</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>This module is mostly a straightforward port with substantial cutnpaste from RDF::RDFa::Generator and RDF::Trine by Toby Inkster and Gregory Todd Williams respectively.</p> <h2>AUTHOR</h2>
<p>Kjetil Kjernsmo &lt;kjetilk@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2017, 2018, 2019 by Kjetil Kjernsmo.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
