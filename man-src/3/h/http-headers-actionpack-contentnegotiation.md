---
title: "HTTP::Headers::ActionPack::ContentNegotiation(3)"
name: "http-headers-actionpack-contentnegotiation"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-headers-actionpack-contentnegotiation/"
description: "HTTP::Headers::ActionPack::ContentNegotiation – A class to handle content negotiation"
---

<p>HTTP::Headers::ActionPack::ContentNegotiation – A class to handle content negotiation</p> <h2>VERSION</h2>
<p>version 0.09</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTTP::Headers::ActionPack;
  my $n = HTTP::Headers::ActionPack-&gt;new-&gt;get_content_negotiator;
  # matches text/html; charset="iso8859-1"
  $n-&gt;choose_media_type(
      ["text/html", "text/html;charset=iso8859-1" ],
      "text/html;charset=iso8859-1, application/xml"
  );
  # matches en-US
  $n-&gt;choose_language(
      ['en-US', 'es'],
      "da, en-gb;q=0.8, en;q=0.7"
  );
  # matches US-ASCII
  $n-&gt;choose_charset(
      [ "UTF-8", "US-ASCII" ],
      "US-ASCII, UTF-8"
  );
  # matches gzip
  $n-&gt;choose_encoding(
      [ "gzip", "identity" },
      "gzip, identity;q=0.7"
  );</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a set of methods used for content negotiation. It makes full use of all the header objects, such as HTTP::Headers::ActionPack::MediaType, HTTP::Headers::ActionPack::MediaTypeList and HTTP::Headers::ActionPack::PriorityList.</p>
<p>Content negotiation is a tricky business, it needs to account for such things as the quality rating, order of elements (both in the header and in the list of provided items) and in the case of media types it gets even messier. This module does it's best to figure things out and do what is expected on it. We have included a number of examples from the RFC documents in our test suite as well.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;choose_media_type ( $provided, $header )&quot;</dt> 
<dd>Given an ARRAY ref of media type strings and an HTTP header, this will return the appropriately matching HTTP::Headers::ActionPack::MediaType instance.</dd> 
<dt>&quot;choose_language ( $provided, $header )&quot;</dt> 
<dd>Given a list of language codes and an HTTP header value, this will attempt to negotiate the best language match. It will return the language string that best matched.</dd> 
<dt>&quot;choose_charset ( $provided, $header )&quot;</dt> 
<dd>Given a list of charset names and an HTTP header value, this will attempt to negotiate the best charset match. It will return the name of the charset that best matched.</dd> 
<dt>&quot;choose_encoding ( $provided, $header )&quot;</dt> 
<dd>Given a list of encoding names and an HTTP header value, this will attempt to negotiate the best encoding match. It will return the name of the encoding which best matched.</dd>
</dl> <h2>SEE ALSO</h2>
<p>HTTP::Negotiate</p>
<p>There is nothing wrong with this module, however it attempts to answer all the negotiation questions at once, whereas this module allows you to do it one thing at a time.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan.little@iinteractive.com&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Andrew Nelson &lt;anelson@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Jesse Luehrs &lt;doy@tozt.net&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Infinity Interactive, Inc..</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
