---
title: "cdist-type__package_apt(7)"
name: "cdist-type__package_apt"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__package_apt/"
description: "cdist-type__package_apt – Manage packages with apt-get"
---

<p>cdist-type__package_apt – Manage packages with apt-get</p> <h2>DESCRIPTION</h2>
<p>apt-get is usually used on Debian and variants (like Ubuntu) to manage packages. The package will be installed without recommended or suggested packages. If such packages are required, install them separatly or use the parameter <b>--install-recommends</b>.</p>
<p>This type will also update package index, if it is older than one day, to avoid missing package error messages.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>name</b></dt> 
<dd>If supplied, use the name and not the object id as the package name.</dd> 
<dt><b>state</b></dt> 
<dd>Either &quot;present&quot; or &quot;absent&quot;, defaults to &quot;present&quot;</dd> 
<dt><b>target-release</b></dt> 
<dd>Passed on to apt-get install, see <a href="/docs/linux/man/8-apt-get/">apt-get</a>(8). Essentially allows you to retrieve packages from a different release</dd> 
<dt><b>version</b></dt> 
<dd>The version of the package to install. Default is to install the version chosen by the local package manager.</dd>
</dl><h2>BOOLEAN PARAMETERS</h2> <dl> 
<dt><b>install-recommends</b></dt> 
<dd>If the package will be installed, it also installs recommended packages with it. It will not install recommended packages if the original package is already installed. <p>In most cases, it is recommended to install recommended packages separatly to control which additional packages will be installed to avoid useless installed packages.</p> </dd> 
<dt><b>purge-if-absent</b></dt> 
<dd>If this parameter is given when state is <i>absent</i>, the package is purged from the system (using <i>--purge</i>).</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Ensure zsh in installed
__package_apt zsh --state present
# In case you only want *a* webserver, but don't care which one
__package_apt webserver --state present --name nginx
# Remove obsolete package
__package_apt puppet --state absent
</pre>
<h2>SEE ALSO</h2>
<p><b>cdist-type__package</b>(7)</p> <h2>AUTHORS</h2>
<p>Nico Schottelius &lt;&lt;nico-cdist--@--schottelius.org&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2011-2012 Nico Schottelius. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
