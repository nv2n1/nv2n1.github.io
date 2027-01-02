---
title: "mkcmake(1)"
name: "mkcmake"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkcmake/"
description: "mkcmake – wrapper for bmake using mk-configure's Mk files and sys.mk"
---

<p>mkcmake – wrapper for bmake using mk-configure's Mk files and sys.mk</p> <h2>SYNOPSIS</h2>
<pre><code>mkcmake [bmake options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mkcmake</b> is a trivial wrapper for NetBSD make (<b>bmake</b>) that uses mk-configure's Mk files and sys.mk. In all other aspects it is full equivalent of <b>bmake</b>.</p> <h2>OPTIONS</h2>
<p>See <b>bmake</b>.</p> <h2>EXAMPLES</h2>
<pre>mkcmake
mkcmake all
mkcmake -f makefile cleandir
</pre> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>MKC_BMAKE</dt> 
<dd>Path to <b>bmake</b> overriding compile-time default.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-bmake/">bmake</a>(1)</b>, <b>mk-configure(7)</b></p> <h2>AUTHOR</h2>
<p>Aleksey Cheusov &lt;vle@gmx.net&gt;</p>
