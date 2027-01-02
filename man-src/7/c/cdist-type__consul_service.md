---
title: "cdist-type__consul_service(7)"
name: "cdist-type__consul_service"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__consul_service/"
description: "cdist-type__consul_service – Manages consul services"
---

<p>cdist-type__consul_service – Manages consul services</p> <h2>DESCRIPTION</h2>
<p>Generate and deploy service definitions for a consul agent. See &lt;http://www.consul.io/docs/agent/services.html&gt; for parameter documentation.</p>
<p>Use either script together with interval, or use ttl.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>check-interval</b></dt> 
<dd>the interval in which the script given with --check-script should be run</dd> 
<dt><b>check-http</b></dt> 
<dd>the URL to check for HTTP 200-ish status every --check-interval</dd> 
<dt><b>check-script</b></dt> 
<dd>the shell command to run every --check-interval</dd> 
<dt><b>check-ttl</b></dt> 
<dd>how long a service is considered healthy without being updated through the HTTP interfave</dd> 
<dt><b>id</b></dt> 
<dd>Defaults to --name</dd> 
<dt><b>name</b></dt> 
<dd>The name of this service. Defaults to __object_id</dd> 
<dt><b>port</b></dt> 
<dd>the port at which this service can be reached</dd> 
<dt><b>state</b></dt> 
<dd>if this service is 'present' or 'absent'. Defaults to 'present'.</dd> 
<dt><b>tag</b></dt> 
<dd>a tag to add to this service. Can be specified multiple times.</dd>
</dl><h2>EXAMPLES</h2> 
<pre>__consul_service redis \
   --tag master \
   --tag production \
   --port 8000 \
   --check-script /usr/local/bin/check_redis.py \
   --check-interval 10s
__consul_service webapp \
   --port 80 \
   --check-ttl 10s
</pre>
<h2>SEE ALSO</h2>
<p><b>cdist-type__consul_agent</b>(7)</p> <h2>AUTHORS</h2>
<p>Steven Armstrong &lt;&lt;steven-cdist--@--armstrong.cc&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2015 Steven Armstrong. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
