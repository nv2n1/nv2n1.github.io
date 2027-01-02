---
title: "cdist-type__package_pkg_openbsd(7)"
name: "cdist-type__package_pkg_openbsd"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__package_pkg_openbsd/"
description: "cdist-type__package_pkg – Manage OpenBSD packages"
---

<p>cdist-type__package_pkg – Manage OpenBSD packages</p> <h2>DESCRIPTION</h2>
<p>This type is usually used on OpenBSD to manage packages.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>name</b></dt> 
<dd>If supplied, use the name and not the object id as the package name.</dd> 
<dt><b>flavor</b></dt> 
<dd>If supplied, use to avoid ambiguity.</dd> 
<dt><b>version</b></dt> 
<dd>If supplied, use to avoid ambiguity.</dd> 
<dt><b>state</b></dt> 
<dd>Either &quot;present&quot; or &quot;absent&quot;, defaults to &quot;present&quot;</dd> 
<dt><b>pkg_path</b></dt> 
<dd>Manually specify a PKG_PATH to add packages from.</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Ensure zsh is installed
__package_pkg_openbsd zsh --state present
# Ensure vim is installed, use flavor no_x11
__package_pkg_openbsd vim --state present --flavor no_x11
# If you don't want to follow pythonX packages, but always use python
__package_pkg_openbsd python --state present --name python2
# Remove obsolete package
__package_pkg_openbsd puppet --state absent
# Add a package using a particular mirror
__package_pkg_openbsd bash \
  --pkg_path http://openbsd.mirrorcatalogs.com/snapshots/packages/amd64
</pre>
<h2>SEE ALSO</h2>
<p><b>cdist-type__package</b>(7)</p> <h2>AUTHORS</h2>
<p>Andi Brönnimann &lt;&lt;andi-cdist--@--v-net.ch&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2011 Andi Brönnimann. Free use of this software is granted under the terms of the GNU General Public License version 3 (GPLv3).</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
