---
title: "cdist-type__xymon_client(7)"
name: "cdist-type__xymon_client"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__xymon_client/"
description: "cdist-type__xymon_client – Install the Xymon client"
---

<p>cdist-type__xymon_client – Install the Xymon client</p> <h2>DESCRIPTION</h2>
<p>This cdist type installs the Xymon client and configures it to report with FQDN.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd>'present', 'absent', defaults to 'present'.</dd> 
<dt><b>servers</b></dt> 
<dd>One or more IP addresses (space separated) of the Xymon server(s) to report to. While DNS-names are ok it is discouraged, defaults to 127.0.0.1.</dd>
</dl><h2>BOOLEAN PARAMETERS</h2> <dl> 
<dt><b>msgcache</b></dt> 
<dd>Enable xymon <i>msgcache</i>. Note: XYMONSERVER has to be <i>127.0.0.1</i> for using <i>msgcache</i> (see <i>msgcache (8)</i> of the xymon documentation for details).</dd>
</dl><h2>EXAMPLES</h2> 
<pre># minimal, report to 127.0.0.1
__xymon_client
# specify server:
__xymon_client --servers &quot;192.168.1.1&quot;
# activate `msgcache` for passive client:
__xymon_client --msgcache
</pre>
<h2>SEE ALSO</h2>
<p><b>cdist__xymon_server</b>(7), <b>xymon</b>(7), <b>msgcache</b>(8)</p> <h2>AUTHORS</h2>
<p>Thomas Eckert &lt;&lt;tom--@--it-eckert.de&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2018-2019 Thomas Eckert. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
