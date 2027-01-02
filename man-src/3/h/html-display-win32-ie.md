---
title: "HTML::Display::Win32::IE(3)"
name: "html-display-win32-ie"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-display-win32-ie/"
description: "HTML::Display::Win32::IE – use IE to display HTML pages"
---

<p>HTML::Display::Win32::IE – use IE to display HTML pages</p> <h2>SYNOPSIS</h2>
<pre><code>  my $browser = HTML::Display-&gt;new(
    class =&gt; 'HTML::Display::Dump',
  );
  $browser-&gt;display("&lt;html&gt;&lt;body&gt;&lt;h1&gt;Hello world!&lt;/h1&gt;&lt;/body&gt;&lt;/html&gt;");</code></pre><p>This implementation avoids temporary files by using OLE to push the HTML directly into the browser.</p><h2>AUTHOR</h2>
<p>Copyright (c) 2004-2007 Max Maischein &quot;&lt;corion@cpan.org&gt;&quot;</p> <h2>LICENSE</h2>
<p>This module is released under the same terms as Perl itself.</p>
