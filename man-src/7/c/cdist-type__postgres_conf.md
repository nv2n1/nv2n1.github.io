---
title: "cdist-type__postgres_conf(7)"
name: "cdist-type__postgres_conf"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__postgres_conf/"
description: "cdist-type__postgres_conf – Alter PostgreSQL configuration"
---

<p>cdist-type__postgres_conf – Alter PostgreSQL configuration</p> <h2>DESCRIPTION</h2>
<p>Configure a running PostgreSQL server using <b>ALTER SYSTEM</b>.</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>value</b></dt> 
<dd>The value to set (can be omitted if <b>--state</b> is set to <b>absent</b>).</dd>
</dl><h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd><b>present</b> or <b>absent</b>. Defaults to <b>present</b>.</dd>
</dl><h2>BOOLEAN PARAMETERS</h2>
<p>None.</p> <h2>EXAMPLES</h2> 
<pre># set timezone
__postgres_conf timezone --value Europe/Zurich
# reset maximum number of concurrent connections to default (normally 100)
__postgres_conf max_connections --state absent
</pre>
<h2>SEE ALSO</h2>
<p>None.</p> <h2>AUTHORS</h2>
<p>Beni Ruef (&lt;bernhard.ruef--@--ssrq-sds-fds.ch&gt;) Dennis Camera (&lt;dennis.camera--@--ssrq-sds-fds.ch&gt;)</p> <h2>COPYING</h2>
<p>Copyright (C) 2019-2021 SSRQ (www.ssrq-sds-fds.ch). You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
