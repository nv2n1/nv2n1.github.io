---
title: "cdist-type__git(7)"
name: "cdist-type__git"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__git/"
description: "cdist-type__git – Get and or keep git repositories up-to-date"
---

<p>cdist-type__git – Get and or keep git repositories up-to-date</p> <h2>DESCRIPTION</h2>
<p>This cdist type allows you to clone git repositories</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>source</b></dt> 
<dd>Specifies the git remote to clone from</dd>
</dl><h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd>Either &quot;present&quot; or &quot;absent&quot;, defaults to &quot;present&quot;</dd> 
<dt><b>branch</b></dt> 
<dd>Create this branch by checking out the remote branch of this name Default branch is &quot;master&quot;</dd> 
<dt><b>group</b></dt> 
<dd>Group to chgrp to.</dd> 
<dt><b>mode</b></dt> 
<dd>Unix permissions, suitable for chmod.</dd> 
<dt><b>owner</b></dt> 
<dd>User to chown to.</dd> 
<dt><b>recursive</b></dt> 
<dd>Passes the --recurse-submodules flag to git when cloning the repository.</dd> 
<dt><b>shallow</b></dt> 
<dd>Sets --depth=1 and --shallow-submodules for cloning repositories with big history.</dd>
</dl><h2>EXAMPLES</h2> 
<pre>__git /home/services/dokuwiki --source git://github.com/splitbrain/dokuwiki.git
# Checkout cdist, stay on branch 2.1
__git /home/nico/cdist --source git@code.ungleich.ch:ungleich-public/cdist.git --branch 2.1
</pre>
<h2>AUTHORS</h2>
<p>Nico Schottelius &lt;&lt;nico-cdist--@--schottelius.org&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2012 Nico Schottelius. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
