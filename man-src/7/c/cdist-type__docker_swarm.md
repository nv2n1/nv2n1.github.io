---
title: "cdist-type__docker_swarm(7)"
name: "cdist-type__docker_swarm"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__docker_swarm/"
description: "cdist-type__docker_swarm – Manage Swarm"
---

<p>cdist-type__docker_swarm – Manage Swarm</p> <h2>DESCRIPTION</h2>
<p>This type can initialize Docker swarm mode. For more information about swarm mode, see Swarm mode overview &lt;https://docs.docker.com/engine/swarm/&gt;.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd>'present' or 'absent', defaults to 'present' where:</dd>
</dl> <dl> 
<dt><b>present</b></dt> 
<dd>Swarm is initialized</dd> 
<dt><b>absent</b></dt> 
<dd>Swarm is left</dd>
</dl>
<h2>EXAMPLES</h2> 
<pre># Initializes a swarm
__docker_swarm
# Leaves a swarm
__docker_swarm --state absent
</pre>
<h2>AUTHORS</h2>
<p>Ľubomír Kučera &lt;lubomir.kucera.jr at gmail.com&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2018 Ľubomír Kučera. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
