---
title: "HTTP::Headers::ActionPack::AcceptCharset(3)"
name: "http-headers-actionpack-acceptcharset"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-headers-actionpack-acceptcharset/"
description: "HTTP::Headers::ActionPack::AcceptCharset – A Priority List customized for Media Types"
---

<p>HTTP::Headers::ActionPack::AcceptCharset – A Priority List customized for Media Types</p> <h2>VERSION</h2>
<p>version 0.09</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTTP::Headers::ActionPack::AcceptCharset;
  # normal constructor
  my $list = HTTP::Headers::ActionPack::AcceptCharset-&gt;new(
      [ 1.0 =&gt; 'UTF-8' ],
      [ 0.7 =&gt; 'ISO-8859-1' ],
  );
  # or from a string
  my $list = HTTP::Headers::ActionPack::AcceptCharsetList-&gt;new_from_string(
      'UTF-8; q=1.0, ISO-8859-1; q=0.7'
  );</code></pre><h2>DESCRIPTION</h2>
<p>This is a subclass of the HTTP::Headers::ActionPack::PriorityList class with some charset specific features.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;new_from_string&quot;</dt> 
<dd>This method overrides the default constructor to add some additional logic required by RFC-2616. If an Accept-Charset header does not explicitly define the priority for &quot;*&quot; or &quot;ISO-8859-1&quot;, then the default priority for &quot;ISO-8859-1&quot; must be set to 1.0. <p>Note that we do not override the &quot;new&quot; method. If you are passing an explicitly list of values to the constructor we assume you know what you are doing.</p> </dd> 
<dt>&quot;canonicalize_choice&quot;</dt> 
<dd>This takes a string containing a character set name and returns the canonical MIME name for the character set. For example, it transforms &quot;utf8&quot; to &quot;UTF-8&quot;.</dd>
</dl> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan.little@iinteractive.com&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Andrew Nelson &lt;anelson@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Jesse Luehrs &lt;doy@tozt.net&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Infinity Interactive, Inc..</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
