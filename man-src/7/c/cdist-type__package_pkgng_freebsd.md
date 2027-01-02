---
title: "cdist-type__package_pkgng_freebsd(7)"
name: "cdist-type__package_pkgng_freebsd"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__package_pkgng_freebsd/"
description: "cdist-type__package_pkgng_freebsd – Manage FreeBSD packages with pkg-ng"
---

<p>cdist-type__package_pkgng_freebsd – Manage FreeBSD packages with pkg-ng</p> <h2>DESCRIPTION</h2>
<p>This type is usually used on FreeBSD to manage packages.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>name</b></dt> 
<dd>If supplied, use the name and not the object id as the package name.</dd> 
<dt><b>flavor</b></dt> 
<dd>If supplied, use to avoid ambiguity.</dd> 
<dt><b>version</b></dt> 
<dd>If supplied, use to install a specific version of the package named.</dd> 
<dt><b>repo</b></dt> 
<dd>If supplied, use to install the package named from a particular repo.</dd> 
<dt><b>state</b></dt> 
<dd>Either &quot;present&quot; or &quot;absent&quot;, defaults to &quot;present&quot;</dd>
</dl><h2>BOOLEAN PARAMETERS</h2> <dl> 
<dt><b>upgrade</b></dt> 
<dd>If supplied, allow upgrading to the latest version of a package.</dd>
</dl><h2>CAVEATS</h2>
<p>This type requires that repository definitions already exist in /etc/pkg/*.conf. Ensure that they exist prior to use of this type with __file.</p>
<p>pkg-ng can't upgrade a package to a specific version. If this type needs to upgrade a package, it can only ugprade to the latest available version. If the &quot;upgrade&quot; parameter is not given and an upgrade needs to occur, an error will result.</p> <h2>MESSAGES</h2> <dl> 
<dt><b>install</b></dt> 
<dd>The package was installed</dd> 
<dt><b>remove</b></dt> 
<dd>The package was removed</dd> 
<dt><b>upgrade</b></dt> 
<dd>The package was upgraded</dd> 
<dt><b>exist</b></dt> 
<dd>The package was already present and thus not installed</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Ensure zsh is installed
__package_pkgng_freebsd zsh --state present
# Ensure vim is installed, use flavor no_x11
__package_pkgng_freebsd vim --state present --flavor no_x11
# If you don't want to follow pythonX packages, but always use python
__package_pkgng_freebsd python --state present --name python2
# Install a package from a particular repository when multiples exist
__package_pkgng_freebsd bash --state present --repo myrepo
# Remove obsolete package
__package_pkgng_freebsd puppet --state absent
</pre>
<h2>SEE ALSO</h2>
<p><b>cdist-type__package</b>(7)</p> <h2>AUTHORS</h2>
<p>Jake Guffey &lt;&lt;jake.guffey--@--eprotex.com&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2014 Jake Guffey. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
