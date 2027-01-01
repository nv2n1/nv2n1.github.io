---
title: "WWW::Shorten::Debli(3)"
name: "www-shorten-debli"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-shorten-debli/"
description: "WWW::Shorten::Debli – Perl interface to deb.li"
---

<p>WWW::Shorten::Debli – Perl interface to deb.li</p> <h2>SYNOPSIS</h2>
<pre><code>  use WWW::Shorten 'Debli';
  $short_url = makeashorterlink($long_url);
  $long_url  = makealongerlink($short_url);</code></pre><h2>DESCRIPTION</h2>
<p>A Perl interface to the web site &lt;https://deb.li&gt;. Deb.li provides a URL shortening service primarily for Debian contributors.</p> <h2>Functions</h2>
<dl> 
<dt><b>makeashorterlink</b>(<i>URL</i>)</dt> 
<dd>The function &quot;makeashorterlink&quot; will connect to deb.li passing it the URL and will return the shortened variant.</dd> 
<dt>makealongerlink</dt> 
<dd>The function &quot;makealongerlink&quot; does the reverse. It will accept as an argument either the full deb.li URL or just the key. <p>If anything goes wrong, then either function will return &quot;undef&quot;.</p> </dd>
</dl> <h3>EXPORT</h3>
<p>makeashorterlink, makealongerlink</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (C) 2012 Damyan Ivanov dmn@debian.org</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p> <h2>SEE ALSO</h2>
<p>WWW::Shorten, &lt;https://deb.li/&gt;</p>
