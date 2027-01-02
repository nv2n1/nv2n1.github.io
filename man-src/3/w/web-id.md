---
title: "Web::ID(3)"
name: "web-id"
section: "3"
letter: "w"
url: "/docs/linux/man/3-web-id/"
description: "Web::ID – implementation of WebID (a.k.a. FOAF+SSL)"
---

<p>Web::ID – implementation of WebID (a.k.a. FOAF+SSL)</p> <h2>SYNOPSIS</h2>
<pre><code> my $webid = Web::ID-&gt;new(certificate =&gt; $pem_encoded_x509);
 if ($webid-&gt;valid)
 {
   say "Authenticated as: ", $webid-&gt;uri;
 }</code></pre><h2>DESCRIPTION</h2>
<p>WebID is a simple authentication protocol based on TLS (Transaction Layer Security, better known as Secure Socket Layer, SSL) and the Semantic Web. This module provides a Perl implementation for authenticating clients using WebID.</p>
<p>For more information see the Web::ID::FAQ document.</p>
<p>Bundled with this module are Plack::Middleware::Auth::WebID, a plugin for Plack to perform WebID authentication on HTTPS connections; and Web::ID::Certificate::Generator, a module that allows you to generate WebID-enabled certificates that can be installed into web browsers.</p> <h3>Constructor</h3>
<dl> 
<dt>&quot;new&quot;</dt> 
<dd>Standard Moose-style constructor.</dd>
</dl> <h3>Attributes</h3>
<dl> 
<dt>&quot;certificate&quot;</dt> 
<dd>A Web::ID::Certificate object representing and x509 certificate, though a PEM-encoded string will be coerced. <p>This is usually the only attribute you want to pass to the constructor. Allow the others to be built automatically.</p> </dd> 
<dt>&quot;first_valid_san&quot;</dt> 
<dd>Probably fairly uninteresting. This is the first subjectAltName value found in the certificate that could be successfully authenticated using Web::ID. An Web::ID::SAN object.</dd> 
<dt>&quot;uri&quot;</dt> 
<dd>The URI associated with the first valid SAN. A URI object. <p>This is a URI you can use to identify the person, organisation or robotic poodle holding the certificate.</p> </dd> 
<dt>&quot;profile&quot;</dt> 
<dd>Data about the certificate holder. An RDF::Trine::Model object. Their FOAF file (probably).</dd> 
<dt>&quot;valid&quot;</dt> 
<dd>Boolean.</dd>
</dl> <h3>Methods</h3>
<dl> 
<dt>&quot;node&quot;</dt> 
<dd>Returns the same as &quot;uri&quot;, but as an RDF::Trine::Node object.</dd> 
<dt>get(@predicates)</dt> 
<dd>Queries the &quot;profile&quot; for triples of the form:  <pre>  $self-&gt;node $predicate $x .
    </pre> <p>And returns literal and URI values for $x, as strings.</p> <p>$predicate should be an RDF::Trine::Node, or a string. If a string, it will be expanded using RDF::Trine::NamespaceMap, so you can do stuff like:</p>  <pre>  my $name   = $webid-&gt;get('foaf:name', 'rdfs:label');
  my @mboxes = $webid-&gt;get('foaf:mbox');
    </pre> </dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=Web-ID&gt;.</p> <h2>SEE ALSO</h2>
<p>Web::ID::FAQ.</p>
<p>Web::ID::Certificate, Plack::Middleware::Auth::WebID.</p>
<p>RDF::ACL provides an access control system that complements WebID.</p>
<p>CGI::Auth::FOAF_SSL is the spiritual ancestor of this module though they share very little code, and have quite different APIs.</p>
<p>General WebID information: &lt;http://webid.info/&gt;, &lt;http://www.w3.org/wiki/WebID&gt;, &lt;http://www.w3.org/2005/Incubator/webid/spec/&gt;, &lt;http://lists.foaf-project.org/mailman/listinfo/foaf-protocols&gt;.</p>
<p>Mailing list for general Perl RDF/SemWeb discussion and support: &lt;http://www.perlrdf.org/&gt;.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>THANKS</h2>
<p>Thanks to Kjetil Kjernsmo (cpan:KJETILK) for persuading me to port my old CGI-specific implementaton of this to Plack.</p>
<p>Thanks Kjetil Kjernsmo (again), Florian Ragwitz (cpan:FLORA), and Jonas Smedegaard for help with testing and advice on dependencies.</p>
<p>Thanks to Henry Story, Melvin Carvalho, Simon Reinhardt, Bruno Harbulot, Ian Jacobi and many others for developing WebID from a poorly thought out idea to a clever, yet simple and practical authentication protocol.</p>
<p>Thanks to Gregory Williams (cpan:GWILLIAMS), Tatsuhiko Miyagawa (cpan:MIYAGAWA) and the Moose Cabal for providing really good platforms (RDF::Trine, Plack and Moose respectively) to build this on.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2012 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
