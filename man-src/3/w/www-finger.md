---
title: "WWW::Finger(3)"
name: "www-finger"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-finger/"
description: "WWW::Finger – get useful data from e-mail addresses"
---

<p>WWW::Finger – get useful data from e-mail addresses</p> <h2>SYNOPSIS</h2>
<pre><code>  use WWW::Finger;
  my $finger = WWW::Finger-&gt;new("joe@example.com");
  if (defined $finger)
  {
    print $finger-&gt;name . "\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module is <i>not</i> an implementation of the finger protocol (RFC 1288). Use Net::Finger for that. Instead it is a set of implementations of <i>other</i> methods for getting information from an e-mail address, or e-mail like identifier. This package includes four such implementations, and it's pretty easy to create your own additional implementations:</p>
<ul> <li>WebFinger</li> <li>Fingerpoint</li> <li>MetaCPAN API for cpan.org addresses</li> <li>Unnamed finger protocol described on bitworking.org</li>
</ul> <h3>Constructor</h3>
<dl> 
<dt>•</dt> 
<dd>&quot;new&quot;  <pre>  $finger = WWW::Finger-&gt;new($identifier);
    </pre> <p>Creates a WWW::Finger object for a particular identifier. Will return undef if no implemetation is able to handle the identifier</p> </dd>
</dl> <h3>Object Methods</h3>
<p>Any of these methods can return undef if the appropriate information is not available. The &quot;name&quot;, &quot;mbox&quot;, &quot;homepage&quot;, &quot;weblog&quot;, &quot;image&quot; and &quot;key&quot; methods work in both scalar and list context. Depending on which implementation was used by &quot;WWW::Finger-&gt;new&quot;, the object may also have additional methods. Consult the documentation of the various implementations for details.</p>
<dl> 
<dt>&quot;name&quot;</dt> 
<dd>The person's name (or handle/nickname).</dd> 
<dt>&quot;mbox&quot;</dt> 
<dd>The person's e-mail address (including &quot;mailto:&quot;).</dd> 
<dt>&quot;homepage&quot;</dt> 
<dd>The person's personal homepage.</dd> 
<dt>&quot;weblog&quot;</dt> 
<dd>The person's blog. (There may be some overlap with &quot;homepage&quot;.)</dd> 
<dt>&quot;image&quot;</dt> 
<dd>An avatar, photo or other image depicting the person.</dd> 
<dt>&quot;key&quot;</dt> 
<dd>The URL of the person's GPG/PGP public key.</dd> 
<dt>&quot;webid&quot;</dt> 
<dd>A URI uniquely identifying the person. See &lt;http://esw.w3.org/topic/WebID&gt;.</dd> 
<dt>&quot;endpoint&quot;</dt> 
<dd>A SPARQL Protocol endpoint which may provide additional data about the person. (See RDF::Query::Client.)</dd> 
<dt>&quot;graph&quot;</dt> 
<dd>An RDF::Trine::Model object holding data about the person. (See RDF::Trine.)</dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::Finger.</p>
<p>&lt;http://code.google.com/p/webfinger/&gt;.</p>
<p>&lt;http://buzzword.org.uk/2009/fingerpoint/spec&gt;.</p>
<p>&lt;http://www.perlrdf.org/&gt;.</p>
<p>fingerw.</p> <h2>AUTHOR</h2>
<p>Toby Inkster, &lt;tobyink@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright (C) 2009-2012 by Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
