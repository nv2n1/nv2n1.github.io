---
title: "cdist-type__xymon_apache(7)"
name: "cdist-type__xymon_apache"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__xymon_apache/"
description: "cdist-type__xymon_apache – Configure apache2-webserver for Xymon"
---

<p>cdist-type__xymon_apache – Configure apache2-webserver for Xymon</p> <h2>DESCRIPTION</h2>
<p>This cdist type installs and configures apache2 to be used &quot;exclusively&quot; (in the sense that no other use is taken care of) with Xymon (the systems and network monitor).</p>
<p>It depends on <i>__xymon_server</i>.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd>'present', 'absent', defaults to 'present'.</dd> 
<dt><b>ipacl</b></dt> 
<dd>IP(-ranges) that have access to the Xymon webpages and CGIs. Apache2-style syntax suitable for <i>Require ip ...</i>. Example: <i>192.168.1.0/24 10.0.0.0/8</i></dd>
</dl><h2>MESSAGES</h2> <dl> 
<dt><b>mod:rewrite enabled</b></dt> 
<dd>apache module enabled</dd> 
<dt><b>conf:xymon enabled</b></dt> 
<dd>apache config for xymon enabled</dd> 
<dt><b>apache restarted</b></dt> 
<dd>apache2.service was reloaded</dd> 
<dt><b>apache reloaded</b></dt> 
<dd>apache2.service was restarted</dd>
</dl><h2>EXPLORERS</h2> <dl> 
<dt><b>active-conf</b></dt> 
<dd>lists apache2 <i>conf-enabled</i></dd> 
<dt><b>active-modules</b></dt> 
<dd>lists active apache2-modules</dd>
</dl><h2>EXAMPLES</h2> 
<pre># minmal, only localhost-access:
__xymon_apache
# allow more IPs to access the Xymon-webinterface:
__xymon_apache --ipacl &quot;192.168.0.0/16 10.0.0.0/8&quot; --state &quot;present&quot;
</pre>
<h2>SEE ALSO</h2>
<p><b>cdist__xymon_server</b>(7)</p> <h2>AUTHORS</h2>
<p>Thomas Eckert &lt;&lt;tom--@--it-eckert.de&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2018-2019 Thomas Eckert. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
