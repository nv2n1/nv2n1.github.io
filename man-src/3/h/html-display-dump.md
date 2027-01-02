---
title: "HTML::Display::Dump(3)"
name: "html-display-dump"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-display-dump/"
description: "HTML::Display::Dump – dump raw HTML to the console"
---

<p>HTML::Display::Dump – dump raw HTML to the console</p> <h2>SYNOPSIS</h2>
<pre><code>  my $browser = HTML::Display-&gt;new(
    class =&gt; 'HTML::Display::Dump',
  );
  $browser-&gt;display("&lt;html&gt;&lt;body&gt;&lt;h1&gt;Hello world!&lt;/h1&gt;&lt;/body&gt;&lt;/html&gt;");</code></pre><h2>AUTHOR</h2>
<p>Copyright (c) 2004-2013 Max Maischein &quot;&lt;corion@cpan.org&gt;&quot;</p> <h2>LICENSE</h2>
<p>This module is released under the same terms as Perl itself.</p>
