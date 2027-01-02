---
title: "HTTP::Headers::ActionPack::AcceptLanguage(3)"
name: "http-headers-actionpack-acceptlanguage"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-headers-actionpack-acceptlanguage/"
description: "HTTP::Headers::ActionPack::AcceptLanguage – A Priority List customized for Media Types"
---

<p>HTTP::Headers::ActionPack::AcceptLanguage – A Priority List customized for Media Types</p> <h2>VERSION</h2>
<p>version 0.09</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTTP::Headers::ActionPack::AcceptLanguage;
  # normal constructor
  my $list = HTTP::Headers::ActionPack::AcceptLanguage-&gt;new(
      [ 1.0 =&gt; 'en-US' ],
      [ 0.7 =&gt; 'en-GB' ],
  );
  # or from a string
  my $list = HTTP::Headers::ActionPack::AcceptLanguageList-&gt;new_from_string(
      'en-US; q=1.0, en-GB; q=0.7'
  );</code></pre><h2>DESCRIPTION</h2>
<p>This is a subclass of the HTTP::Headers::ActionPack::PriorityList class with some language specific features.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;canonicalize_choice&quot;</dt> 
<dd>This takes a string containing a locale code and returns the canonical version of that code. <p>This is incomplete, as it simply lower cases the language piece (&quot;en&quot;, &quot;zh&quot;) and upper cases the country (&quot;US&quot;, &quot;TW&quot;). It does not attempt to canonicalize scripts or variants in the locale code.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan.little@iinteractive.com&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Andrew Nelson &lt;anelson@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Jesse Luehrs &lt;doy@tozt.net&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Infinity Interactive, Inc..</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
