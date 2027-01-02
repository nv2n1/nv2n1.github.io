---
title: "cdist-type__docker_stack(7)"
name: "cdist-type__docker_stack"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__docker_stack/"
description: "cdist-type__docker_stack – Manage Docker stacks"
---

<p>cdist-type__docker_stack – Manage Docker stacks</p> <h2>DESCRIPTION</h2>
<p>This type manages service stacks.</p>
<p><b>Note:</b></p> <p>Since there is no easy way to tell whether a stack needs to be updated, <i>docker stack deploy</i> is being run every time this type is invoked. However, it does not mean this type is not idempotent. If Docker does not detect changes, the existing stack will not be updated.</p><h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>compose-file</b></dt> 
<dd>Path to the compose file. If it is '-' (dash), read standard input.</dd> 
<dt><b>state</b></dt> 
<dd>'present' or 'absent', defaults to 'present' where:</dd>
</dl> <dl> 
<dt><b>present</b></dt> 
<dd>the stack is deployed</dd> 
<dt><b>absent</b></dt> 
<dd>the stack is removed</dd>
</dl>
<h2>EXAMPLES</h2> 
<pre># Deploys 'foo' stack defined in 'docker-compose.yml' compose file
__docker_stack foo --compose-file docker-compose.yml
</pre>
<h2>AUTHORS</h2>
<p>Ľubomír Kučera &lt;lubomir.kucera.jr at gmail.com&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2018 Ľubomír Kučera. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
