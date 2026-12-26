---
title: "deb-src-rules(5)"
name: "deb-src-rules"
section: "5"
letter: "d"
url: "/docs/linux/man/5-deb-src-rules/"
description: "deb-src-rules – Debian source package rules file"
---

<p>deb-src-rules – Debian source package rules file</p> <h2>SYNOPSIS</h2>
<pre><code>debian/rules</code></pre><h2>DESCRIPTION</h2>
<p>This file contains the instructions necessary to build the binary packages from the source package.</p>
<p>The <i>debian/rules</i> file is an executable Makefile, with a shebang that is usually set to &quot;#!/usr/bin/make -f&quot;.</p>
<p>It must support the following make targets:</p>
<dl> 
<dt><b>clean</b></dt> 
<dd>Clean up the source tree, by undoing any change done by any of the build and binary targets. This target will be called with root privileges.</dd> 
<dt><b>build-indep</b></dt> 
<dd>Build architecture independent files required to build any architecture independent binary package. If there are no architecture independent binary packages to generate, the target must still exist but do nothing. This target must not require root privileges.</dd> 
<dt><b>build-arch</b></dt> 
<dd>Build architecture dependent files required to build any architecture dependent binary package. If there are no architecture dependent binary packages to generate, the target must still exist but do nothing. This target must not require root privileges.</dd> 
<dt><b>build</b></dt> 
<dd>Build architecture independent and dependent files, either by depending (at least transitively) on <b>build-indep</b> and/or <b>build-arch</b> or by inlining what those targets would do. This target must not require root privileges.</dd> 
<dt><b>binary-indep</b></dt> 
<dd>Build architecture independent binary packages. This target must depend (at least transitively) on either <b>build-indep</b> or <b>build</b>. This target will be called with root privileges.</dd> 
<dt><b>binary-arch</b></dt> 
<dd>Build architecture dependent binary packages. This target must depend (at least transitively) on either <b>build-arch</b> or <b>build</b>. This target will be called with root privileges.</dd> 
<dt><b>binary</b></dt> 
<dd>Build architecture independent and dependent binary packages, either by depending (at least transitively) on <b>binary-indep</b> and/or <b>binary-arch</b> or by inlining what those targets would do. This target will be called with root privileges.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dpkg-architecture/">dpkg-architecture</a></b>(1), <b><a href="/docs/linux/man/1-dpkg-vendor/">dpkg-vendor</a></b>(1), <b><a href="/docs/linux/man/1-dpkg-buildflags/">dpkg-buildflags</a></b>(1), <b><a href="/docs/linux/man/1-dpkg-parsechangelog/">dpkg-parsechangelog</a></b>(1), <b><a href="/docs/linux/man/1-dpkg-shlibdeps/">dpkg-shlibdeps</a></b>(1), <b><a href="/docs/linux/man/1-dpkg-gencontrol/">dpkg-gencontrol</a></b>(1), <b><a href="/docs/linux/man/1-dpkg-deb/">dpkg-deb</a></b>(1), <b><a href="/docs/linux/man/1-dpkg-distaddfile/">dpkg-distaddfile</a></b>(1).</p>
