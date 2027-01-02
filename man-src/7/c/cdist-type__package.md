---
title: "cdist-type__package(7)"
name: "cdist-type__package"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__package/"
description: "cdist-type__package – Manage packages"
---

<p>cdist-type__package – Manage packages</p> <h2>DESCRIPTION</h2>
<p>This cdist type allows you to install or uninstall packages on the target. It dispatches the actual work to the package system dependent types.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>name</b></dt> 
<dd>The name of the package to install. Default is to use the object_id as the package name.</dd> 
<dt><b>version</b></dt> 
<dd>The version of the package to install. Default is to install the version chosen by the local package manager.</dd> 
<dt><b>type</b></dt> 
<dd>The package type to use. Default is determined based on the $os explorer variable. e.g. * __package_apt for Debian * __package_emerge for Gentoo</dd> 
<dt><b>state</b></dt> 
<dd>Either &quot;present&quot; or &quot;absent&quot;, defaults to &quot;present&quot;</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Install the package vim on the target
__package vim --state present
# Same but install specific version
__package vim --state present --version 7.3.50
# Force use of a specific package type
__package vim --state present --type __package_apt
</pre>
<h2>AUTHORS</h2>
<p>Steven Armstrong &lt;&lt;steven-cdist--@--armstrong.cc&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2011 Steven Armstrong. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
