---
title: "cdist-type__package_emerge(7)"
name: "cdist-type__package_emerge"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__package_emerge/"
description: "cdist-type__package_emerge – Manage packages with portage"
---

<p>cdist-type__package_emerge – Manage packages with portage</p> <h2>DESCRIPTION</h2>
<p>Portage is usually used on the gentoo distribution to manage packages. This type requires app-portage/gentoolkit installed on the target host. cdist-type__package_emerge_dependencies is supposed to install the needed packages on the target host.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>name</b></dt> 
<dd>If supplied, use the name and not the object id as the package name.</dd> 
<dt><b>state</b></dt> 
<dd>Either &quot;present&quot; or &quot;absent&quot;, defaults to &quot;present&quot;.</dd> 
<dt><b>version</b></dt> 
<dd>If supplied, use to install or uninstall a specific version of the package named.</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Ensure sys-devel/gcc is installed
__package_emerge sys-devel/gcc --state present
# If you want a specific version of a package
__package_emerge app-portage/gentoolkit --state present --version 0.3.0.8-r2
# Remove package
__package_emerge sys-devel/gcc --state absent
</pre>
<h2>SEE ALSO</h2>
<p><b>cdist-type__package</b>(7), <b>cdist-type__package_emerge_dependencies</b>(7)</p> <h2>AUTHORS</h2>
<p>Thomas Oettli &lt;&lt;otho--@--sfs.biz&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2013 Thomas Oettli. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
