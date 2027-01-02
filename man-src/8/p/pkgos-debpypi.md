---
title: "pkgos-debpypi(8)"
name: "pkgos-debpypi"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pkgos-debpypi/"
description: "pkgos-debpypi – create a template Debian package out of a PyPi package name."
---

<p>pkgos-debpypi – create a template Debian package out of a PyPi package name.</p>
 <h2>SYNOPSIS</h2>
<pre><code>pkgos-debpypi [-u URL] &lt;package_name&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>pkgos-debpypi</b> creates a template Debian package out of a PyPi package name. Once this script has run, make sure it did what you expected, then use the newly created source package as a template. Make sure you correct the debian/copyright file before publishing any package.</p>
 <h2>OPTIONS</h2>
<p>-u upload package from target URL</p>
 <h2>BUGS</h2>
<p>No known bugs.</p>
 <h2>AUTHOR</h2>
<p>Script is written by Thomas Goirand &lt;zigo@debian.org&gt;</p>
<dl> 
<dt>Man page is written by Andrii Kroshchenko &lt;akroshchenko@mirantis.com&gt;</dt> 

</dl>
