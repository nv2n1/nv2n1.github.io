---
title: "pkgmaintainermangler(1)"
name: "pkgmaintainermangler"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pkgmaintainermangler/"
description: "pkgmaintainermangler – change the Debian Maintainer field in a binary package during the build"
---

<p>pkgmaintainermangler – change the Debian Maintainer field in a binary package during the build</p>
 <h2>SYNOPSIS</h2>
<pre><code>pkgmaintainermangler directory</code></pre><h2>DESCRIPTION</h2>
<p><b>pkgmaintainermangler</b> adjusts the maintainer field in binary packages to match a set of rules defined in the <b>pkgmaintainermangler</b> configuration file, found at <i>/etc/pkgbinarymangler/maintainermangler.conf.</i></p>
<p>The <i>directory</i> option tells pkgmaintainermangler where to find the build directory which contains DEBIAN/control, so it can mangle it appropriately. As pkgmaintainermangler is generally invoked from a <b><a href="/docs/linux/man/1-dpkg-deb/">dpkg-deb</a>(1)</b> wrapper, it will also accept <b>dpkg-deb's</b> command-line syntax, ignoring superfluous options.</p>
<p>By default, <b>pkgmaintainermangler</b> is inactive. To enable it, the <b>enable</b> option in the configuration file must be set to <b>true.</b></p>
 <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>NO_PKG_MANGLE</b></dt> 
<dd>If this variable is set to a nonempty value, then pkgmaintainermangler is disabled. This is most useful if source packages build nested binary packages as part of their build.  </dd>
</dl> <h2>AUTHOR</h2>
<p><b>pkgmaintainermangler</b> is developed by Adam Conrad &lt;adconrad@ubuntu.com&gt;.</p>
