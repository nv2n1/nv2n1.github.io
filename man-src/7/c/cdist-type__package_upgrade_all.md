---
title: "cdist-type__package_upgrade_all(7)"
name: "cdist-type__package_upgrade_all"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__package_upgrade_all/"
description: "cdist-type__package_upgrade_all – Upgrade all the installed packages"
---

<p>cdist-type__package_upgrade_all – Upgrade all the installed packages</p> <h2>DESCRIPTION</h2>
<p>This cdist type allows you to upgrade all the installed packages on the target. It will automatically use the appropriate package manager.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>type</b></dt> 
<dd>The package manager to use. Default is determined based on the $os explorer variable. e.g. * apt for Debian * yum for Red Hat * pacman for Arch Linux</dd>
</dl><h2>BOOLEAN PARAMETERS</h2> <dl> 
<dt><b>apt-dist-upgrade</b></dt> 
<dd>Do dist-upgrade instead of upgrade.</dd> 
<dt><b>apt-with-new-pkg</b></dt> 
<dd>Allow installing new packages when used in conjunction with upgrade. This is useful if the update of an installed package requires new dependencies to be installed. Instead of holding the package back upgrade will upgrade the package and install the new dependencies. Note that upgrade with this option will never remove packages, only allow adding new ones.</dd> 
<dt><b>apt-clean</b></dt> 
<dd>Clean out the local repository of retrieved package files.</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Upgrade all the installed packages on the target
__package_upgrade_all
# Force use of a specific package manager
__package_upgrade_all --type apt
</pre>
<h2>AUTHORS</h2>
<p>Ricardo Catalinas Jiménez &lt;&lt;jimenezrick--@--gmail.com&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2014 Ricardo Catalinas Jiménez. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
