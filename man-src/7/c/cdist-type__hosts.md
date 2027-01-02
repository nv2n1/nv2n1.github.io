---
title: "cdist-type__hosts(7)"
name: "cdist-type__hosts"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__hosts/"
description: "cdist-type__hosts – manage entries in /etc/hosts"
---

<p>cdist-type__hosts – manage entries in /etc/hosts</p> <h2>DESCRIPTION</h2>
<p>Add or remove entries from <i>/etc/hosts</i> file.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd>If state is <b>present</b>, make <i>object_id</i> resolve to <i>ip</i>. If state is <b>absent</b>, <i>object_id</i> will no longer resolve via <i>/etc/hosts</i>, if it was previously configured with this type. Manually inserted entries are unaffected.</dd> 
<dt><b>ip</b></dt> 
<dd>IP address, to which hostname (=<i>object_id</i>) must resolve. If state is <b>present</b>, this parameter is mandatory, if state is <b>absent</b>, this parameter is silently ignored.</dd> 
<dt><b>alias</b></dt> 
<dd>An alias for the hostname. This parameter can be specified multiple times (once per alias).</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Now `funny' resolves to 192.168.1.76,
__hosts funny --ip 192.168.1.76
# and `happy' no longer resolve via /etc/hosts if it was
# previously configured via __hosts.
__hosts happy --state absent
__hosts srv1.example.com --ip 192.168.0.42 --alias srv1
</pre>
<h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-hosts/">hosts</a></b>(5)</p> <h2>AUTHORS</h2>
<pre>Dmitry Bogatov &lt;&lt;KAction@gnu.org&gt;&gt;
Dennis Camera &lt;&lt;dennis.camera--@--ssrq-sds-fds.ch&gt;&gt;</pre>
 <h2>COPYING</h2>
<p>Copyright (C) 2015-2016 Dmitry Bogatov, 2019 Dennis Camera. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
