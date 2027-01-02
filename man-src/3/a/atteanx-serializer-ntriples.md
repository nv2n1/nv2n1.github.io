---
title: "AtteanX::Serializer::NTriples(3)"
name: "atteanx-serializer-ntriples"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atteanx-serializer-ntriples/"
description: "AtteanX::Serializer::NTriples – N-Triples Serializer"
---

<p>AtteanX::Serializer::NTriples – N-Triples Serializer</p> <h2>VERSION</h2>
<p>This document describes AtteanX::Serializer::NTriples version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code> use Attean;
 my $serializer = Attean-&gt;get_serializer('NTriples')-&gt;new();
 $serializer-&gt;serialize_iter_to_io( $iter, $fh );</code></pre><h2>DESCRIPTION</h2>
<p>Serializes triples into the RDF 1.1 N-Triples format.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>&quot;canonical_media_type&quot;</dt> 
 
<dt>&quot;file_extensions&quot;</dt> 

</dl> <h2>METHODS</h2>
<dl> 
<dt>&quot;serialize_iter_to_io( $fh, $iterator )&quot;</dt> 
 
<dt>serialize_iter_to_bytes( $fh )</dt> 
 
<dt>&quot;media_types&quot;</dt> 
<dd>Returns a list of media types that identify the format produced by this serializer.</dd> 
<dt>&quot;file_extensions&quot;</dt> 
<dd>Returns a list of file extensions associated with the serialized format.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>&lt;https://www.w3.org/TR/n-triples/&gt;</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
