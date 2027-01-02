---
title: "cdist-type__consul_watch_service(7)"
name: "cdist-type__consul_watch_service"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__consul_watch_service/"
description: "cdist-type__consul_watch_service – Manages consul service watches"
---

<p>cdist-type__consul_watch_service – Manages consul service watches</p> <h2>DESCRIPTION</h2>
<p>Generate and deploy watch definitions of type 'service' for a consul agent. See &lt;http://www.consul.io/docs/agent/watches.html&gt; for parameter documentation.</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>handler</b></dt> 
<dd>the handler to invoke when the data view updates</dd> 
<dt><b>service</b></dt> 
<dd>the service to watch for changes</dd>
</dl><h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>datacenter</b></dt> 
<dd>can be provided to override the agent's default datacenter</dd> 
<dt><b>state</b></dt> 
<dd>if this watch is 'present' or 'absent'. Defaults to 'present'.</dd> 
<dt><b>token</b></dt> 
<dd>can be provided to override the agent's default ACL token</dd> 
<dt><b>tag</b></dt> 
<dd>filter by tag</dd>
</dl><h2>BOOLEAN PARAMETERS</h2> <dl> 
<dt><b>passingonly</b></dt> 
<dd>specifies if only hosts passing all checks are displayed</dd>
</dl><h2>EXAMPLES</h2> 
<pre>__consul_watch_service some-id \
   --service consul \
   --handler /usr/bin/my-handler.sh
__consul_watch_service some-id \
   --service redis \
   --tag production \
   --handler /usr/bin/my-handler.sh
__consul_watch_service some-id \
   --service redis \
   --tag production \
   --passingonly \
   --handler /usr/bin/my-handler.sh
</pre>
<h2>SEE ALSO</h2>
<p><b>cdist-type__consul_agent</b>(7)</p>
<p>consul documentation at: &lt;&lt;http://www.consul.io/docs/agent/watches.html&gt;&gt;.</p> <h2>AUTHORS</h2>
<p>Steven Armstrong &lt;&lt;steven-cdist--@--armstrong.cc&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2015 Steven Armstrong. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
