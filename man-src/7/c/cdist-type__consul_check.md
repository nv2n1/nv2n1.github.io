---
title: "cdist-type__consul_check(7)"
name: "cdist-type__consul_check"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__consul_check/"
description: "cdist-type__consul_check – Manages consul checks"
---

<p>cdist-type__consul_check – Manages consul checks</p> <h2>DESCRIPTION</h2>
<p>Generate and deploy check definitions for a consul agent. See &lt;http://www.consul.io/docs/agent/checks.html&gt; for parameter documentation.</p>
<p>Use either script together with interval, or use ttl.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>docker-container-id</b></dt> 
<dd>the id of the docker container to run</dd> 
<dt><b>http</b></dt> 
<dd>the url to check</dd> 
<dt><b>id</b></dt> 
<dd>The id of this check.</dd> 
<dt><b>interval</b></dt> 
<dd>the interval in which the check should run</dd> 
<dt><b>name</b></dt> 
<dd>The name of this check. Defaults to __object_id</dd> 
<dt><b>notes</b></dt> 
<dd>human readable description</dd> 
<dt><b>script</b></dt> 
<dd>the shell command to run</dd> 
<dt><b>service-id</b></dt> 
<dd>the id of the service this check is bound to</dd> 
<dt><b>shell</b></dt> 
<dd>the shell to run inside the docker container</dd> 
<dt><b>state</b></dt> 
<dd>if this check is 'present' or 'absent'. Defaults to 'present'.</dd> 
<dt><b>status</b></dt> 
<dd>specify the initial state of this health check</dd> 
<dt><b>tcp</b></dt> 
<dd>the host and port to check</dd> 
<dt><b>timeout</b></dt> 
<dd>after how long to timeout checks which take to long</dd> 
<dt><b>token</b></dt> 
<dd>ACL token to use for interacting with the catalog</dd> 
<dt><b>ttl</b></dt> 
<dd>how long a TTL check is considered healthy without being updated through the HTTP interface</dd>
</dl><h2>EXAMPLES</h2> 
<pre>__consul_check redis \
   --script /usr/local/bin/check_redis.py \
   --interval 10s
__consul_check some-object-id \
   --id web-app \
   --name &quot;Web App Status&quot; \
   --notes &quot;Web app does a curl internally every 10 seconds&quot; \
   --ttl 30s
</pre>
<h2>SEE ALSO</h2>
<p><b>cdist-type__consul_agent</b>(7)</p> <h2>AUTHORS</h2>
<p>Steven Armstrong &lt;&lt;steven-cdist--@--armstrong.cc&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2015-2016 Steven Armstrong. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
