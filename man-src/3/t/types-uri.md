---
title: "Types::URI(3)"
name: "types-uri"
section: "3"
letter: "t"
url: "/docs/linux/man/3-types-uri/"
description: "Types::URI – type constraints and coercions for URIs"
---

<p>Types::URI – type constraints and coercions for URIs</p> <h2>SYNOPSIS</h2>
<pre><code>   package FroobleDocument;
   
   use Moose;
   use Types::URI -all;
   
   has source =&gt; (
      is      =&gt; 'ro',
      isa     =&gt; Uri,
      coerce  =&gt; 1,
   );</code></pre><h2>DESCRIPTION</h2>
<p>Types::URI is a type constraint library suitable for use with Moo/Moose attributes, Kavorka sub signatures, and so forth.</p> <h3>Types</h3>
<p>This module provides some type constraints broadly compatible with those provided by MooseX::Types::URI, plus a couple of extra type constraints.</p>
<dl> 
<dt>&quot;Uri&quot;</dt> 
<dd>A class type for URI/URI::WithBase. Coercions from:</dd>
</dl> <dl> 
<dt>from &quot;Uuid&quot;</dt> 
<dd>Coerces to a URI in the &quot;urn:uuid:&quot; schema. (See Types::UUID.)</dd> 
<dt>from &quot;Str&quot;</dt> 
<dd>Uses &quot;new&quot; in URI.</dd> 
<dt>from &quot;Path&quot;</dt> 
<dd>Uses &quot;new&quot; in URI::file. (See Types::Path::Tiny.)</dd> 
<dt>from &quot;ScalarRef&quot;</dt> 
<dd>Uses &quot;new&quot; in URI::data.</dd> 
<dt>from &quot;HashRef&quot;</dt> 
<dd>Coerces using URI::FromHash.</dd> 
<dt>from &quot;Iri&quot;</dt> 
<dd>Uses &quot;new&quot; in URI.</dd> 
<dt>from RDF::Trine::Node::Resource, RDF::Trine::Namespace, XML::Namespace</dt> 
<dd>Uses &quot;new&quot; in URI.</dd>
</dl> 
<dl> 
<dt>&quot;FileUri&quot;</dt> 
<dd>A subtype of &quot;Uri&quot; covering URI::file. Coercions from:</dd>
</dl> <dl> 
<dt>from &quot;Str&quot;</dt> 
<dd>Uses &quot;new&quot; in URI::file.</dd> 
<dt>from &quot;Path&quot;</dt> 
<dd>Uses &quot;new&quot; in URI::file. (See Types::Path::Tiny.)</dd> 
<dt>from &quot;HashRef&quot;</dt> 
<dd>Coerces using URI::FromHash.</dd> 
<dt>from &quot;Iri&quot;</dt> 
<dd>Uses &quot;new&quot; in URI.</dd> 
<dt>from RDF::Trine::Node::Resource, RDF::Trine::Namespace, XML::Namespace</dt> 
<dd>Uses &quot;new&quot; in URI.</dd>
</dl> 
<dl> 
<dt>&quot;DataUri&quot;</dt> 
<dd>A subtype of &quot;Uri&quot; covering URI::data. Coercions from:</dd>
</dl> <dl> 
<dt>from &quot;Str&quot;</dt> 
<dd>Uses &quot;new&quot; in URI::data.</dd> 
<dt>from &quot;ScalarRef&quot;</dt> 
<dd>Uses &quot;new&quot; in URI::data.</dd> 
<dt>from &quot;HashRef&quot;</dt> 
<dd>Coerces using URI::FromHash.</dd> 
<dt>from &quot;Iri&quot;</dt> 
<dd>Uses &quot;new&quot; in URI.</dd> 
<dt>from RDF::Trine::Node::Resource, RDF::Trine::Namespace, XML::Namespace</dt> 
<dd>Uses &quot;new&quot; in URI.</dd>
</dl> 
<dl> 
<dt>&quot;Iri&quot;</dt> 
<dd>A class type for IRI. Coercions as per &quot;Uri&quot; above, plus can coerce from &quot;Uri&quot;.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=Types-URI&gt;.</p> <h2>SEE ALSO</h2>
<p>MooseX::Types::URI, Type::Tiny::Manual, URI, URI::file, URI::data, URI::FromHash, RDF::Trine::Node::Resource, IRI.</p>
<p>Types::UUID, Types::Path::Tiny, Types::Standard.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2014 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
