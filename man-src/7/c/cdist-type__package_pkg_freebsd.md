---
title: "cdist-type__package_pkg_freebsd(7)"
name: "cdist-type__package_pkg_freebsd"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__package_pkg_freebsd/"
description: "cdist-type__package_pkg_freebsd – Manage FreeBSD packages"
---

<p>cdist-type__package_pkg_freebsd – Manage FreeBSD packages</p> <h2>DESCRIPTION</h2>
<p>This type is usually used on FreeBSD to manage packages.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>name</b></dt> 
<dd>If supplied, use the name and not the object id as the package name.</dd> 
<dt><b>flavor</b></dt> 
<dd>If supplied, use to avoid ambiguity.</dd> 
<dt><b>version</b></dt> 
<dd>If supplied, use to install a specific version of the package named.</dd> 
<dt><b>pkgsite</b></dt> 
<dd>If supplied, use to install from a specific package repository.</dd> 
<dt><b>state</b></dt> 
<dd>Either &quot;present&quot; or &quot;absent&quot;, defaults to &quot;present&quot;</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Ensure zsh is installed
__package_pkg_freebsd zsh --state present
# Ensure vim is installed, use flavor no_x11
__package_pkg_freebsd vim --state present --flavor no_x11
# If you don't want to follow pythonX packages, but always use python
__package_pkg_freebsd python --state present --name python2
# Remove obsolete package
__package_pkg_freebsd puppet --state absent
</pre>
<h2>SEE ALSO</h2>
<p><b>cdist-type__package</b>(7)</p> <h2>AUTHORS</h2>
<p>Jake Guffey &lt;&lt;jake.guffey--@--eprotex.com&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2012 Jake Guffey. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
