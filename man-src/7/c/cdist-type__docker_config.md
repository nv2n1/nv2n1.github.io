---
title: "cdist-type__docker_config(7)"
name: "cdist-type__docker_config"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__docker_config/"
description: "cdist-type__docker_config – Manage Docker configs"
---

<p>cdist-type__docker_config – Manage Docker configs</p> <h2>DESCRIPTION</h2>
<p>This type manages Docker configs.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>source</b></dt> 
<dd>Path to the source file. If it is '-' (dash), read standard input.</dd> 
<dt><b>state</b></dt> 
<dd>'present' or 'absent', defaults to 'present' where:</dd>
</dl> <dl> 
<dt><b>present</b></dt> 
<dd>if the config does not exist, it is created</dd> 
<dt><b>absent</b></dt> 
<dd>the config is removed</dd>
</dl>
<h2>CAVEATS</h2>
<p>Since Docker configs cannot be updated once created, this type tries removing and recreating the config if it changes. If the config is used by a service at the time of removing, then this type will fail.</p> <h2>EXAMPLES</h2> 
<pre># Creates &quot;foo&quot; config from &quot;bar&quot; source file
__docker_config foo --source bar
</pre>
<h2>AUTHORS</h2>
<p>Ľubomír Kučera &lt;lubomir.kucera.jr at gmail.com&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2018 Ľubomír Kučera. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
