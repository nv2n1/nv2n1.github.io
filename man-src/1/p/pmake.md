---
title: "pmake(1)"
name: "pmake"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmake/"
description: "pmake – wrapper for bmake defaulting to NetBSD makefiles"
---

<p>pmake – wrapper for bmake defaulting to NetBSD makefiles</p> <h2>SYNOPSIS</h2>
<pre><code>pmake [bmake options] [variable=value] [target...]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmake</b> is a wrapper for <b>bmake</b>, a portable version of NetBSD <b>make</b>, providing NetBSD system makefiles by default instead of the bmake's own ones.</p>
<p>The <b>pmake</b> wrapper is meant to be used by makefiles relying on <b>bsd.prog.mk</b> and other makefiles provided on BSD systems by default.</p> <h2>FILES</h2>
<dl> 
<dt>/usr/share/bmake/mk-bmake</dt> 
<dd>bmake's makefiles</dd> 
<dt>/usr/share/bmake/mk-netbsd</dt> 
<dd>NetBSD makefiles</dd> 
<dt>/usr/share/mk</dt> 
<dd>bmake's &quot;system&quot; makefile directory; a symlink to bmake's makefiles</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-bmake/">bmake</a></b>(1)</p>
