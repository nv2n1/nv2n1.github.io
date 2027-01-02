---
title: "Web::ID::FAQ(3)"
name: "web-id-faq"
section: "3"
letter: "w"
url: "/docs/linux/man/3-web-id-faq/"
description: "Web::ID::FAQ – frequently asked questions about WebID"
---

<p>Web::ID::FAQ – frequently asked questions about WebID</p> <h2>FREQUENTLY ASKED QUESTIONS</h2> <h3>So what is WebID?</h3>
<p>Web Identification and Discovery.</p>
<p>Firstly it's the concept of identifying people with HTTP URIs. URI stands for Uniform Resource Identifier. While often used as identifiers for web pages and other digital resources, they're just string identifiers and may be used to identify anything - car parts, gorillas, abstract concepts, and, yes, people.</p>
<p>WebID is also a protocol that allows websites to discover which URI identifies you, using a secure certificate that is installed in your browser.</p> <h3>URIs can identify non-digital resources?</h3>
<p>Yes. Of course, if you type a URI which identifies a web page into a web browser, you'd expect to see that web page (or an error message explaining why you cannot), but if you type a URI which identifies a car part, don't expect that spark plug to jump out of your screen into your hands.</p>
<p>URIs that identify non-digital resouces should either be unresolvable (e.g. &quot;urn:isbn:978-0099800200&quot; which identifies a book - your browser can't do anything with that URI); should produce an error message explaining why the resource cannot be provided; or should redirect to a digital resource (e.g. &quot;http://example.com/id/alice&quot; might identify Alice, and redirect to &quot;http://example.com/data/alice&quot; which is a document with information about Alice).</p>
<p>Further reading: <i>Cool URIs for the Semantic Web</i>, &lt;http://www.w3.org/TR/cooluris/&gt;.</p> <h3>So I can use WebID to limit who has access to my site?</h3>
<p>On its own, no.</p>
<p>WebID allows a website to establish an identifier for a visitor, but what the website does with that information (whether it uses it to block access to certain resources) is beyond the scope of WebID.</p> <h3>How does WebID work?</h3>
<p>In summary, your browser establishes an HTTPS connection to a web server. As part of the SSL/TLS handshake, the server can request that the browser identifies itself with a certificate. Your browser then sends your certificate to the server. This certificate includes a URI that identifies you.</p>
<p>Behind the scenes, the server fetches that URI, and retrieves a profile document about you (this document can include as much or as little personal data about you as you like). This document uses the RDF data model, and contains data that allows the server to verify that the certificate exchanged as part of your HTTPS request really belongs to you.</p>
<p>The user experience is that a WebID user visits a WebID-enabled site; their browser prompts them to pick a certificate from the list of installed certificates; they choose; the site knows who they are.</p>
<p>No passwords are required (though many browsers do offer the option to protect the installed certificates with a password).</p> <h3>So WebID requires HTTPS?</h3>
<p>WebID could theoretically be used over other SSL/TLS protocols, such as OpenVPN, secure IMAP/POP3 connections, and so forth.</p>
<p>But yes, it only works over secure connections. Really, would you want to be identifying yourself over an insecure channel?</p> <h3>How can I use WebID in Perl?</h3>
<p>For Plack/PSGI-based websites, there exists a module Plack::Middleware::Auth::WebID to make things (relatively) easy. It stuffs the client's WebID URI into &quot;$env-&gt;{WEBID}&quot;.</p>
<p>For Catalyst-based websites, be aware that recent versions of Catalyst are built on Plack. See Catalyst::PSGI for details.</p>
<p>Otherwise, you need to use Web::ID directly. Assuming you've configured your web server to request a client certificate from the browser, and you've managed to get that client certificate into Perl in PEM format, then it's just:</p>

<pre>  my $webid  = Web::ID-&gt;new(certificate =&gt; $pem);
  my $uri    = $webid-&gt;uri;
</pre>
<p>And you have the URI.</p>
<p>What is PEM? Well, X509 certificates come in a variety of different interrelated formats. PEM is a common one, and often what web servers make available. If you have DER though, it's easy to convert it to PEM:</p>

<pre>  my $pem = &quot;\n-----BEGIN CERTIFICATE-----\n&quot;
          . encode_base64($der)
          . &quot;\n-----END CERTIFICATE-----\n&quot;;
</pre>
<p>If you have another format, then OpenSSL may be able to convert it.</p>
<p>Once you have the URI, you can use it as a plain old string identifier for the user, whenever you need to identify them in databases, etc.</p>
<p>The $webid object in the above example, or in the Plack middleware, &quot;$env-&gt;{WEBID_OBJECT}&quot;, is an object blessed into the Web::ID package and will allow you to retrieve further information about the user - their name, e-mail address, blog URL, interests, friends, etc - depending on what information they've chosen to include in their profile.</p> <h3>How does WebID compare to OpenID?</h3>
<p>Both use URIs to identify people, however the way they choose their URIs differs. In OpenID you use the same URI string to identify your blog or homepage, and to identify yourself. In WebID you use different URIs to identify different things - one URI for your blog, one for you.</p>
<p>In WebID you almost never have to type that URI - it's embedded into a certificate in your browser's certificate store.</p>
<p>WebID doesn't require typing or passwords. This makes it more suitable than OpenID for non-interactive processes (e.g. authenticated downloads run via a cron job).</p>
<p>WebID requires a secure connection.</p>
<p>WebID is built upon the architecture of the Semantic Web.</p> <h2>SEE ALSO</h2>
<p>Web::ID.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2012 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>This FAQ document is additionally available under the Creative Commons Attribution-ShareAlike 2.0 UK: England and Wales licence &lt;http://creativecommons.org/licenses/by-sa/2.0/uk/&gt;, and the GNU Free Documentation License version 1.3, or at your option any later version &lt;http://www.gnu.org/licenses/fdl&gt;.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
