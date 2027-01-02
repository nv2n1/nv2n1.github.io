---
title: "dwww-build-menu(8)"
name: "dwww-build-menu"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dwww-build-menu/"
description: "dwww-build-menu – builds dwww Debian Documentation Menu"
---

<p>dwww-build-menu – builds dwww Debian Documentation Menu</p> <h2>SYNOPSIS</h2>
<pre><code>dwww-build-menu</code></pre><h2>DESCRIPTION</h2>
<p><b>dwww-build-menu</b> is part of the dwww package, which provides access to on-line documentation on a Debian system via WWW.</p>
<p><b>dwww-build-menu</b> generates the Debian Documentation Menu pages (available on <i>http://localhost/dwww/menu/</i>), from files registered with doc-base program, found in the <i>/var/lib/doc-base/documents</i></p>
<p>The generated pages are stored in DWWW_DOCROOTDIR/dwww/menu directory. (Default is <i>/var/www/dwww/menu</i>.)</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/dwww/dwww.conf</i></dt> 
<dd>Configuration file for dwww.</dd> 
<dt><i>/var/www/dwww/menu</i></dt> 
<dd>Default directory for generated menu pages.</dd> 
<dt><i>/var/lib/dwww</i></dt> 
<dd>Temporary directory used while generating the pages.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dwww</b>(7), <b>dwww-build</b>(8), <b><a href="/docs/linux/man/8-install-docs/">install-docs</a></b>(8), Debian doc-base Manual in <i>/usr/share/doc/doc-base/doc-base.html/index.html</i>.</p> <h2>AUTHOR</h2>
<p>Robert Luberda &lt;robert@debian.org&gt;. See <b>dwww</b>(7) for copyrights and stuff.</p>
