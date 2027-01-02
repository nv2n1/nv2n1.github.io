---
title: "Debbugs::Versions::Dpkg(3)"
name: "debbugs-versions-dpkg"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debbugs-versions-dpkg/"
description: "Debbugs::Versions::Dpkg – pure-Perl dpkg-style version comparison"
---

<p>Debbugs::Versions::Dpkg – pure-Perl dpkg-style version comparison</p> <h2>DESCRIPTION</h2>
<p>The Debbugs::Versions::Dpkg module provides pure-Perl routines to compare dpkg-style version numbers, as used in Debian packages. If you have the libapt-pkg Perl bindings available (Debian package libapt-pkg-perl), they may offer better performance.</p> <h2>METHODS</h2>
<dl> 
<dt>vercmp</dt> 
<dd>Compare the two arguments as dpkg-style version numbers. Returns -1 if the first argument represents a lower version number than the second, 1 if the first argument represents a higher version number than the second, and 0 if the two arguments represent equal version numbers.</dd>
</dl> <h2>AUTHOR</h2>
<p>Don Armstrong &lt;don@donarmstrong.com&gt; and Colin Watson &lt;cjwatson@debian.org&gt;, based on the implementation in &quot;dpkg/lib/vercmp.c&quot; by Ian Jackson and others.</p>
