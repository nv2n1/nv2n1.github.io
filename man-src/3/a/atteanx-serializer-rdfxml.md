---
title: "AtteanX::Serializer::RDFXML(3)"
name: "atteanx-serializer-rdfxml"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atteanx-serializer-rdfxml/"
description: "AtteanX::Serializer::RDFXML – RDF/XML Serializer"
---

<p>AtteanX::Serializer::RDFXML – RDF/XML Serializer</p> <h2>VERSION</h2>
<p>This document describes AtteanX::Serializer::RDFXML version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code> use Attean;
 my $s = Attean-&gt;get_serializer('RDFXML')-&gt;new();
 $s-&gt;serialize_iter_to_io( $fh, $iter );</code></pre><h2>DESCRIPTION</h2>
<p>...</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>&quot;canonical_media_type&quot;</dt> 
 
<dt>&quot;scoped_namespaces&quot;</dt> 
 
<dt>&quot;file_extensions&quot;</dt> 
 
<dt>&quot;file_extensions&quot;</dt> 
 
<dt>&quot;blank_nodes&quot;</dt> 

</dl> <h2>METHODS</h2>
<dl> 
<dt>&quot;file_extensions&quot;</dt> 
<dd>Returns a list of file extensions associated with the serialized format.</dd> 
<dt>&quot;media_types&quot;</dt> 
<dd>Returns a list of media types that identify the format produced by this serializer.</dd> 
<dt>&quot;serialize_iter_to_io( $fh, $iterator )&quot;</dt> 
<dd>Serializes the Attean::API::Triple objects from $iterator to the IO::Handle object $fh (which SHOULD be open with the UTF-8 encoding).</dd> 
<dt>serialize_iter_to_bytes( $iterator )</dt> 
<dd>Serializes the Attean::API::Triple objects from $iterator and returns the serialization as a UTF-8 encoded byte string.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>&lt;http://www.w3.org/TR/rdf-syntax-grammar/&gt;</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
