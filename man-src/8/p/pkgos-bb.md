---
title: "pkgos-bb(8)"
name: "pkgos-bb"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pkgos-bb/"
description: "pkgos-bb – backport package from defined distribution."
---

<p>pkgos-bb – backport package from defined distribution.</p>
 <h2>SYNOPSIS</h2>
<pre><code>pkgos-bb [-u] [-d &lt;DISTRO&gt;] PACKAGE_NAME</code></pre><h2>DESCRIPTION</h2>
<p><b>pkgos-bb</b> backports package from defined distribution.</p>
 <h2>OPTIONS</h2>
<p>-u			upload to the defined Debian repository.</p>
<p>-d DISTRO		define fron which distro to backport.</p>
 <h2>FILES</h2>
<p>/var/lib/jenkins/backports/ - the root backport directory for building by jenkins user</p>
<p>~/src/os-bpo	- the root backport directory for building by other users</p>
 <h2>BUGS</h2>
<p>No known bugs.</p>
 <h2>AUTHOR</h2>
<p>Script is written by Thomas Goirand &lt;zigo@debian.org&gt;</p>
<dl> 
<dt>Man page is written by Andrii Kroshchenko &lt;akroshchenko@mirantis.com&gt;</dt> 

</dl>
