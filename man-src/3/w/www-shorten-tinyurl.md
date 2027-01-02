---
title: "WWW::Shorten::TinyURL(3)"
name: "www-shorten-tinyurl"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-shorten-tinyurl/"
description: "WWW::Shorten::TinyURL – Perl interface to <https://tinyurl.com>"
---

<p>WWW::Shorten::TinyURL – Perl interface to &lt;https://tinyurl.com&gt;</p> <h2>SYNOPSIS</h2>
<pre><code>  use strict;
  use warnings;
  use WWW::Shorten::TinyURL;
  use WWW::Shorten 'TinyURL';
  my $short_url = makeashorterlink('https://www.foo.com/some/long/url');
  my $long_url  = makealongerlink($short_url);</code></pre><h2>DESCRIPTION</h2>
<p>A Perl interface to the web site &lt;https://tinyurl.com&gt;. The service simply maintains a database of long URLs, each of which has a unique identifier.</p> <h2>Functions</h2> <h3>makeashorterlink</h3>
<p>The function &quot;makeashorterlink&quot; will call the &lt;https://TinyURL.com&gt; web site passing it your long URL and will return the shorter version.</p> <h3>makealongerlink</h3>
<p>The function &quot;makealongerlink&quot; does the reverse. &quot;makealongerlink&quot; will accept as an argument either the full URL or just the identifier.</p>
<p>If anything goes wrong, then either function will return &quot;undef&quot;.</p> <h3>EXPORT</h3>
<p>makeashorterlink, makealongerlink</p> <h2>SUPPORT, LICENSE, THANKS and SUCH</h2>
<p>See the main WWW::Shorten docs.</p> <h2>AUTHOR</h2>
<p>Iain Truskett &lt;spoon@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>WWW::Shorten, &lt;https://tinyurl.com/&gt;</p>
