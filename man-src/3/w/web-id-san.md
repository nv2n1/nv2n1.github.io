---
title: "Web::ID::SAN(3)"
name: "web-id-san"
section: "3"
letter: "w"
url: "/docs/linux/man/3-web-id-san/"
description: "Web::ID::SAN – represents a single name from a certificate's subjectAltName field"
---

<p>Web::ID::SAN – represents a single name from a certificate's subjectAltName field</p> <h2>DESCRIPTION</h2> <h3>Constructor</h3>
<dl> 
<dt>&quot;new&quot;</dt> 
<dd>Standard Moose-style constructor.</dd>
</dl> <h3>Attributes</h3>
<dl> 
<dt>&quot;type&quot;</dt> 
<dd>Something like 'uniformResourceIdentifier' or 'rfc822Name'. A string.</dd> 
<dt>&quot;value&quot;</dt> 
<dd>The name itself. A string.</dd> 
<dt>&quot;model&quot;</dt> 
<dd>An RDF::Trine::Model representing data about the subject identified by this name. <p>To be useful, the &quot;model&quot; needs to be buildable automatically given &quot;type&quot; and &quot;value&quot;.</p> </dd> 
<dt>&quot;key_factory&quot;</dt> 
<dd>This is similar to the &quot;san_factory&quot; found in Web::ID::Certificate. It's a coderef used to construct Web::ID::RSAKey objects.</dd>
</dl> <h3>Methods</h3>
<dl> 
<dt>&quot;uri_object&quot;</dt> 
<dd>Forces the name to take the form of a URI identifying the subject. It's not always an especially interesting URI.</dd> 
<dt>&quot;to_string&quot;</dt> 
<dd>A printable form of the name. Not always very pretty.</dd> 
<dt>&quot;associated_keys&quot;</dt> 
<dd>Finds RSA keys associated with this name in &quot;model&quot;, and returns them as a list of Web::ID::RSAKey objects.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=Web-ID&gt;.</p> <h2>SEE ALSO</h2>
<p>Web::ID, Web::ID::Certificate, Web::ID::SAN::Email, Web::ID::SAN::URI.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2012 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
