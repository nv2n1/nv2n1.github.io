---
title: "RDF::Trine::Serializer(3)"
name: "rdf-trine-serializer"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-serializer/"
description: "RDF::Trine::Serializer – RDF Serializer class"
---

<p>RDF::Trine::Serializer – RDF Serializer class</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine::Serializer version 1.019</p> <h2>SYNOPSIS</h2>
<pre><code> use RDF::Trine::Serializer;</code></pre><h2>DESCRIPTION</h2>
<p>The RDF::Trine::Serializer class provides an API for serializing RDF graphs (via both model objects and graph iterators) to strings and files.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;serializer_names&quot;</dt> 
<dd>Returns a list of valid serializer names for use as arguments to the serializer constructor.</dd> 
<dt>&quot;new ( $serializer_name, %options )&quot;</dt> 
<dd>Returns a new RDF::Trine::Serializer object for the serializer with the specified name (e.g. &quot;rdfxml&quot; or &quot;turtle&quot;). If no serializer with the specified name is found, throws a RDF::Trine::Error::SerializationError exception. <p>The valid key-values used in %options are specific to a particular serializer implementation. For serializers that support namespace declarations (to allow more concise serialization), use &quot;namespaces =&gt; \%namespaces&quot; in %options, where the keys of %namespaces are namespace names and the values are (partial) URIs. For serializers that support base URI declarations, use &quot;base_uri =&gt; $base_uri&quot; .</p> </dd> 
<dt>&quot;negotiate ( request_headers =&gt; $request_headers, %options )&quot;</dt> 
<dd>Returns a two-element list containing an appropriate media type and RDF::Trine::Serializer object as decided by HTTP::Negotiate. If the 'request_headers' key-value is supplied, the $request_headers is passed to &quot;HTTP::Negotiate::choose&quot;. The option 'restrict', set to a list of serializer names, can be used to limit the serializers to choose from. Finally, an &quot;&lt;'extend' &quot;&gt; option can be set to a hashref that contains MIME-types as keys and a custom variant as value. This will enable the user to use this negotiator to return a type that isn't supported by any serializers. The subsequent code will have to find out how to return a representation. The rest of %options is passed through to the serializer constructor.</dd> 
<dt>&quot;media_types&quot;</dt> 
<dd>Returns a list of media types appropriate for the format of the serializer.</dd> 
<dt>&quot;serialize_model_to_file ( $fh, $model )&quot;</dt> 
<dd>Serializes the $model, printing the results to the supplied filehandle &quot;&lt;$fh&quot;&gt;.</dd> 
<dt>&quot;serialize_model_to_string ( $model )&quot;</dt> 
<dd>Serializes the $model, returning the result as a string.</dd> 
<dt>&quot;serialize_iterator_to_file ( $file, $iterator )&quot;</dt> 
<dd>Serializes the statement objects produced by $iterator, printing the results to the supplied filehandle &quot;&lt;$fh&quot;&gt;. <p>Note that some serializers may not support the use of this method, or may require the full materialization of the iterator in order to serialize it. If materialization is required, available memeory may constrain the iterators that can be serialized.</p> </dd> 
<dt>&quot;serialize_iterator_to_string ( $iterator )&quot;</dt> 
<dd>Serializes the statement objects produced by $iterator, returning the result as a string. Note that the same constraints apply to this method as to &quot;serialize_iterator_to_file&quot;.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2012 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
