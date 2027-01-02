---
title: "Attean::API::Parser(3)"
name: "attean-api-parser"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attean-api-parser/"
description: "Attean::API::Parser – Parser role"
---

<p>Attean::API::Parser – Parser role</p> <h2>VERSION</h2>
<p>This document describes Attean::API::Parser version 0.035</p> <h2>DESCRIPTION</h2>
<p>The Attean::API::Parser role defines a common API for all parsers of typed objects from data (either a byte string or a filehandle).</p> <h2>ATTRIBUTES</h2>
<p>The following attributes exist:</p>
<dl> 
<dt>&quot;handler&quot;</dt> 
<dd>A code reference that will be called during callback-variant parsing methods. This attribute has a default (no-op function), so specifying it is not necessary if using iterator- or list-variant parsing methods.</dd>
</dl> <h2>REQUIRED METHODS</h2>
<p>The following methods are required by the Attean::API::Parser role:</p>
<dl> 
<dt>&quot;canonical_media_type&quot;</dt> 
<dd>Returns the canonical media type string for the format of this parser.</dd> 
<dt>&quot;media_types&quot;</dt> 
<dd>Returns an ARRAY reference of media type strings that are acceptable as input to this parser.</dd> 
<dt>&quot;handled_type&quot;</dt> 
<dd>Returns a Type::Tiny object representing the type of items that result from parsing.</dd> 
<dt>&quot;file_extensions&quot;</dt> 
<dd>Returns an ARRAY reference of file extensions commonly associated with the media types supported by the parser (and returned by &quot;media_types&quot;). File extensions should NOT include a leading dot.</dd> 
<dt>&quot;new_iri( value =&gt; $value )&quot;</dt> 
<dd>Constructs and returns a new Attean::IRI object, respecting the parser's &quot;lazy_iris&quot; attribute.</dd> 
<dt>&quot;new_literal( value =&gt; $value, [ datatype =&gt; $dt, ] [ language =&gt; $lang ])&quot;</dt> 
<dd>Constructs and returns a new Attean::Literal object.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
