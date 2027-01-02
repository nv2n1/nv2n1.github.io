---
title: "cdist-type__ufw(7)"
name: "cdist-type__ufw"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__ufw/"
description: "cdist-type__ufw – Install the Uncomplicated FireWall"
---

<p>cdist-type__ufw – Install the Uncomplicated FireWall</p> <h2>DESCRIPTION</h2>
<p>Installs the Uncomplicated FireWall. Most modern distributions carry UFW in their main repositories, but on CentOS this type will automatically enable the EPEL repository.</p>
<p>Some global configuration can also be set with this type.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd>Either &quot;enabled&quot;, &quot;running&quot;, &quot;present&quot;, or &quot;absent&quot;. Defaults to &quot;enabled&quot;, which registers UFW to start on boot.</dd> 
<dt><b>logging</b></dt> 
<dd>Either &quot;off&quot;, &quot;low&quot;, &quot;medium&quot;, &quot;high&quot;, or &quot;full&quot;. Will be passed to <i>ufw logging</i>. If not specified, logging level is not modified.</dd> 
<dt><b>default_incoming</b></dt> 
<dd>Either &quot;allow&quot;, &quot;deny&quot;, or &quot;reject&quot;. The default policy for dealing with ingress packets.</dd> 
<dt><b>default_outgoing</b></dt> 
<dd>Either &quot;allow&quot;, &quot;deny&quot;, or &quot;reject&quot;. The default policy for dealing with egress packets.</dd> 
<dt><b>default_routed</b></dt> 
<dd>Either &quot;allow&quot;, &quot;deny&quot;, or &quot;reject&quot;. The default policy for dealing with routed packets (passing through this machine).</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Install UFW
__ufw
# Setup UFW with maximum logging and no restrictions on routed packets.
__ufw --logging full --default_routed allow
</pre>
<h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ufw/">ufw</a></b>(8)</p> <h2>AUTHORS</h2>
<p>Mark Polyakov &lt;&lt;mark@markasoftware.com&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2019 Mark Polyakov. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
