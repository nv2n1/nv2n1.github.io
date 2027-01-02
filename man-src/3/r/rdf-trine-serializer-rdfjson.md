---
title: "RDF::Trine::Serializer::RDFJSON(3)"
name: "rdf-trine-serializer-rdfjson"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-serializer-rdfjson/"
description: "RDF::Trine::Serializer::RDFJSON – RDF/JSON Serializer"
---

<p>RDF::Trine::Serializer::RDFJSON – RDF/JSON Serializer</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine::Serializer::RDF/JSON version 1.019</p> <h2>SYNOPSIS</h2>
<pre><code> use RDF::Trine::Serializer::RDFJSON;
 my $serializer = RDF::Trine::Serializer::RDFJSON-&gt;new();</code></pre><h2>DESCRIPTION</h2>
<p>The RDF::Trine::Serializer::Turtle class provides an API for serializing RDF graphs to the RDF/JSON syntax.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Trine::Serializer class.</p>
<dl> 
<dt>&quot;new&quot;</dt> 
<dd>Returns a new serializer object.</dd> 
<dt>&quot;serialize_model_to_file ( $file, $model [,\%json_options] )&quot;</dt> 
<dd>Serializes the $model to RDF/JSON, printing the results to the supplied $file handle. <p>%json_options is an options hash suitable for JSON::to_json.</p> </dd> 
<dt>&quot;serialize_model_to_string ( $model [,\%json_options] )&quot;</dt> 
<dd>Serializes the $model to RDF/JSON, returning the result as a string. <p>%json_options is an options hash suitable for JSON::to_json.</p> </dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>&lt;http://n2.talis.com/wiki/RDF_JSON_Specification&gt;</p> <h2>AUTHOR</h2>
<pre> Toby Inkster &lt;tobyink@cpan.org&gt;
 Gregory Williams &lt;gwilliams@cpan.org&gt;
</pre> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2010 Toby Inkster. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
