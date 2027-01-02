---
title: "cdist-type__package_update_index(7)"
name: "cdist-type__package_update_index"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__package_update_index/"
description: "cdist-type__update_index – Update the package index"
---

<p>cdist-type__update_index – Update the package index</p> <h2>DESCRIPTION</h2>
<p>This cdist type allows you to update the package index on the target. It will automatically use the appropriate package manager.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>type</b></dt> 
<dd>The package manager to use. Default is determined based on the $os explorer variable. e.g. * apt for Debian * yum for Red Hat * pacman for Arch Linux</dd> 
<dt><b>maxage</b></dt> 
<dd>Available for package manager apt and pacman, max time in seconds since last update. Repo update is skipped if maxage is not reached yet.</dd>
</dl><h2>MESSAGES</h2> <dl> 
<dt><b>apt-cache updated (age was: currage)</b></dt> 
<dd>apt-cache was updated (run of <i>apt-get update</i>). <i>currage</i> is the time in seconds since the previous run.</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Update the package index on the target
__package_update_index
# Force use of a specific package manager
__package_update_index --type apt
# Only update every hour:
__package_update_index --maxage 3600 --type apt
# same as above (on apt-type systems):
__package_update_index --maxage 3600
</pre>
<h2>AUTHORS</h2>
<pre>Ricardo Catalinas Jiménez &lt;&lt;jimenezrick--@--gmail.com&gt;&gt;
Thomas Eckert &lt;&lt;tom--@--it-eckert.de&gt;&gt;
Stu Zhao &lt;&lt;z12y12l12--@--gmail.com&gt;&gt;</pre>
 <h2>COPYING</h2>
<p>Copyright (C) 2014 Ricardo Catalinas Jiménez. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
