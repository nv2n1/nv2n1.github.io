---
title: "cdist-type__consul_watch_keyprefix(7)"
name: "cdist-type__consul_watch_keyprefix"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__consul_watch_keyprefix/"
description: "cdist-type__consul_watch_keyprefix – Manages consul keyprefix watches"
---

<p>cdist-type__consul_watch_keyprefix – Manages consul keyprefix watches</p> <h2>DESCRIPTION</h2>
<p>Generate and deploy watch definitions of type 'keyprefix' for a consul agent. See &lt;http://www.consul.io/docs/agent/watches.html&gt; for parameter documentation.</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>handler</b></dt> 
<dd>the handler to invoke when the data view updates</dd> 
<dt><b>prefix</b></dt> 
<dd>the prefix of keys to watch for changes</dd>
</dl><h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>datacenter</b></dt> 
<dd>can be provided to override the agent's default datacenter</dd> 
<dt><b>state</b></dt> 
<dd>if this watch is 'present' or 'absent'. Defaults to 'present'.</dd> 
<dt><b>token</b></dt> 
<dd>can be provided to override the agent's default ACL token</dd>
</dl><h2>EXAMPLES</h2> 
<pre>__consul_watch_keyprefix some-id \
   --prefix foo/ \
   --handler /usr/bin/my-prefix-handler.sh
</pre>
<h2>SEE ALSO</h2>
<p><b>cdist-type__consul_agent</b>(7)</p>
<p>consul documentation at: &lt;&lt;http://www.consul.io/docs/agent/watches.html&gt;&gt;.</p> <h2>AUTHORS</h2>
<p>Steven Armstrong &lt;&lt;steven-cdist--@--armstrong.cc&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2015 Steven Armstrong. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
