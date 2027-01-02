---
title: "WWW::Finger::Webfinger(3)"
name: "www-finger-webfinger"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-finger-webfinger/"
description: "WWW::Finger::Webfinger – WWW::Finger module for Webfinger"
---

<p>WWW::Finger::Webfinger – WWW::Finger module for Webfinger</p> <h2>DESCRIPTION</h2>
<p>Webfinger is currently a very unstable specification, with implementation details changing all the time. Given this instability, it seems prudent to describe the protocol, as implemented by this package.</p>
<p>Given an e-mail-like identifier, the package will prepend &quot;acct:&quot; to it, assuming that the identifier doesn't already have a URI scheme. This identifier will now be called [ident].</p>
<p>The package looks up the host-meta file associated with the host for [ident]. It is assumed to be formatted according to the draft-hammer-hostmeta-05 Internet Draft &lt;http://tools.ietf.org/html/draft-hammer-hostmeta-05&gt; and XRD Working Draft 10 &lt;http://www.oasis-open.org/committees/download.php/35274/xrd-1.0-wd10.html&gt;. Both these drafts are dated 19 November 2009.</p>
<p>A link template will be extracted from the host-meta for the host using either of the following two relationships: &lt;http://lrdd.net/rel/descriptor&gt;, &lt;http://www.iana.org/assignments/relation/lrdd&gt;. (Neither is prioritised, so if both exist and have different templates, hilarity will ensue.)</p>
<p>The token &quot;{uri}&quot; in the link template will be replaced with the URL-encoded version of [ident] to create an account descriptor URI.</p>
<p>The account descriptor URI is fetched via HTTP GET with an Accept header asking for RDF/XML, Turtle, RDF/JSON or XRD. The result is parsed for account description data if it has status code 200 (OK).</p>
<p>The following relationships/properties are understood in the account description:</p>
<ul> <li>http://xmlns.com/foaf/0.1/name</li> <li>http://xmlns.com/foaf/0.1/homepage</li> <li>http://webfinger.net/rel/profile-page</li> <li>http://xmlns.com/foaf/0.1/weblog</li> <li>http://xmlns.com/foaf/0.1/mbox</li> <li>http://webfinger.net/rel/avatar</li> <li>http://xmlns.com/foaf/0.1/img</li> <li>http://xmlns.com/foaf/0.1/depiction</li> <li>http://ontologi.es/sparql#endpoint</li>
</ul>
<p>As well as the standard WWW::Finger methods, WWW::Finger::Webfinger provides this additional method:</p>
<dl> 
<dt>&quot;get($p1, $p2, ...)&quot;</dt> 
<dd>$p1, $p2 and are RDF predicate URIs, XRD Link@rel values, or XRD Property@type values  <pre>  # Returns phone numbers...
  $finger-&gt;get('http://xmlns.com/foaf/0.1/phone',
               'http://rdf.data-vocabulary.org/#tel');
  
  # Salmon-style magic keys
  $finger-&gt;get('magic-public-key');
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>WWW::Finger, XRD::Parser, HTTP::LRDD.</p>
<p>&lt;http://code.google.com/p/webfinger/&gt;.</p> <h2>AUTHOR</h2>
<p>Toby Inkster, &lt;tobyink@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright (C) 2009-2012 by Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
