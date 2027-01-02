---
title: "HTTP::Headers::ActionPack::LinkHeader(3)"
name: "http-headers-actionpack-linkheader"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-headers-actionpack-linkheader/"
description: "HTTP::Headers::ActionPack::LinkHeader – A Link"
---

<p>HTTP::Headers::ActionPack::LinkHeader – A Link</p> <h2>VERSION</h2>
<p>version 0.09</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTTP::Headers::ActionPack::LinkHeader;
  # build from string
  my $link = HTTP::Headers::ActionPack::LinkHeader-&gt;new_from_string(
      '&lt;http://example.com/TheBook/chapter2&gt;;rel="previous";title="previous chapter"'
  );
  # normal constructor
  my $link = HTTP::Headers::ActionPack::LinkHeader-&gt;new(
      '&lt;http://example.com/TheBook/chapter2&gt;' =&gt; (
          rel   =&gt; "previous",
          title =&gt; "previous chapter"
      )
  );
  # normal constructor, and &lt;&gt; around link are optional
  my $link = HTTP::Headers::ActionPack::LinkHeader-&gt;new(
      'http://example.com/TheBook/chapter2' =&gt; (
          rel   =&gt; "previous",
          title =&gt; "previous chapter"
      )
  );</code></pre><h2>DESCRIPTION</h2>
<p>This is an object which represents an HTTP Link header. It is most often used as a member of a HTTP::Headers::ActionPack::LinkList object.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;href&quot;</dt> 
 
<dt>&quot;new_from_string ( $link_header_string )&quot;</dt> 
<dd>This will take an HTTP header Link string and parse it into and object.</dd> 
<dt>&quot;as_string&quot;</dt> 
<dd>This stringifies the link respecting the parameter order. <p>NOTE: This will canonicalize the header such that it will add a space between each semicolon and quotes and unquotes all headers appropriately.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan.little@iinteractive.com&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Andrew Nelson &lt;anelson@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Jesse Luehrs &lt;doy@tozt.net&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Infinity Interactive, Inc..</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
