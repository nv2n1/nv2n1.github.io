---
title: "HTML::Display::Win32(3)"
name: "html-display-win32"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-display-win32/"
description: "HTML::Display::Win32 – display an URL through the default application for HTML"
---

<p>HTML::Display::Win32 – display an URL through the default application for HTML</p> <h2>SYNOPSIS</h2>
<pre><code>  my $browser = HTML::Display-&gt;new();
  $browser-&gt;display("&lt;html&gt;&lt;body&gt;&lt;h1&gt;Hello world!&lt;/h1&gt;&lt;/body&gt;&lt;/html&gt;");</code></pre><h2>BUGS</h2>
<p>Currently does not work.</p>
<p>Making it work will need either munging the tempfilename to become &quot;.html&quot;, or looking through the registry whether we find a suitable application there.</p> <h2>AUTHOR</h2>
<p>Copyright (c) 2004-2013 Max Maischein &quot;&lt;corion@cpan.org&gt;&quot;</p> <h2>LICENSE</h2>
<p>This module is released under the same terms as Perl itself.</p>
