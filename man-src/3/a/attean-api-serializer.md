---
title: "Attean::API::Serializer(3)"
name: "attean-api-serializer"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attean-api-serializer/"
description: "Attean::API::Serializer – Serializer role"
---

<p>Attean::API::Serializer – Serializer role</p> <h2>VERSION</h2>
<p>This document describes Attean::API::Serializer version 0.035</p> <h2>DESCRIPTION</h2>
<p>The Attean::API::Serializer role defines a common API for all serializers of typed objects to data (either a byte string or printed to a filehandle).</p> <h2>REQUIRED METHODS</h2>
<p>The following methods are required by the Attean::API::Serializer role:</p>
<dl> 
<dt>&quot;canonical_media_type&quot;</dt> 
<dd>Returns the canonical media type string for the format of this serializer.</dd> 
<dt>&quot;media_types&quot;</dt> 
<dd>Returns an ARRAY reference of media type strings that also identify the format produced by this serializer.</dd> 
<dt>&quot;handled_type&quot;</dt> 
<dd>Returns a Type::Tiny object representing the type of items that are consumed during serialization.</dd> 
<dt>&quot;file_extensions&quot;</dt> 
<dd>Returns an ARRAY reference of file extensions commonly associated with the media types supported by the serializer (and returned by &quot;media_types&quot;). File extensions should NOT include a leading dot.</dd> 
<dt>&quot;serialize_iter_to_io( $fh, $iterator )&quot;</dt> 
<dd>Serializes the elements from the Attean::API::Iterator $iterator to the IO::Handle object $fh.</dd> 
<dt>serialize_iter_to_bytes( $fh )</dt> 
<dd>Serializes the elements from the Attean::API::Iterator $iterator and returns the serialization as a UTF-8 encoded byte string.</dd>
</dl> <h2>METHODS</h2>
<p>This role provides default implementations of the following methods:</p>
<dl> 
<dt>&quot;serialize_list_to_io( $fh, @elements )&quot;</dt> 
<dd>Serializes the objects in @elements to the IO::Handle object $fh.</dd> 
<dt>serialize_list_to_bytes( @elements )</dt> 
<dd>Serializes the objects in @elements and returns the serialization as a UTF-8 encoded byte string.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
