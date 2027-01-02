---
title: "cdist-type__package_zypper(7)"
name: "cdist-type__package_zypper"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__package_zypper/"
description: "cdist-type__package_zypper – Manage packages with zypper"
---

<p>cdist-type__package_zypper – Manage packages with zypper</p> <h2>DESCRIPTION</h2>
<p>Zypper is usually used on the SuSE distribution to manage packages.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>name</b></dt> 
<dd>If supplied, use the name and not the object id as the package name.</dd> 
<dt><b>state</b></dt> 
<dd>Either &quot;present&quot; or &quot;absent&quot;, defaults to &quot;present&quot;</dd> 
<dt><b>version</b></dt> 
<dd>The version of the package to install. Default is to install the version chosen by the local package manager. For a list of available versions, have a look at the output of &quot;zypper se -s packagename&quot;</dd> 
<dt><b>ptype</b></dt> 
<dd>Either &quot;package&quot;, &quot;patch&quot;, &quot;pattern&quot;, &quot;product&quot; or &quot;srcpackage&quot;, defaults to &quot;package&quot;. For a description see man zypper.</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Ensure zsh is installed
__package_zypper zsh --state present
# If you don't want to follow pythonX packages, but always use python
__package_zypper python --state present --name python2
# Ensure binutils is installed and the version is forced to be 2.23.1-0.19.2
__package_zypper binutils --state present --version 2.23.1-0.19.2
# Remove package
__package_zypper cfengine --state absent
# install all packages which belongs to pattern x11
__package_zypper x11 --ptype pattern --state present
</pre>
<h2>SEE ALSO</h2>
<p><b>cdist-type__package</b>(7)</p> <h2>AUTHORS</h2>
<p>Daniel Heule &lt;&lt;hda--@--sfs.biz&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2012 Nico Schottelius. Copyright (C) 2013 Daniel Heule. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
