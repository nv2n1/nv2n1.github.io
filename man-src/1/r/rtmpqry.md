---
title: "rtmpqry(1)"
name: "rtmpqry"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rtmpqry/"
description: "rtmpqry – query AppleTalk routing information"
---

<p>rtmpqry – query AppleTalk routing information</p> <h2>Synopsis</h2>
<pre><code>rtmpqry [-a | -r] [ -A local_address ] [remote_address]</code></pre><h2>Description</h2>
<p><b>rtmpqry</b> is used to query and display the routing information that an AppleTalk router is advertising using the RTMP protocol. By default, it queries the local atalkd instance.</p> <h2>Options</h2>
<p><b>-a</b></p> <p>Query all routes, do not suppress those that would be dropped by split- horizon processing. Generally (and if this option is omitted), routers do not advertise routes where, if you sent it a packet, it would send that packet straight back out the same interface to another router, as this would be pointless. However, for visibility into the structure of the internetwork, it is sometimes useful to see all the routes.</p> <p><b>-r</b></p> <p>Request just the RTMP network metadata, not any routes.</p> <p><b>-A</b></p> <p>Bind to the local AppleTalk address given.</p> <h2>Examples</h2>
<p>Get network range and seed router for the current network:</p>
<dl> 
 
<dd> <pre>example$ rtmpqry -r 0.255
Router: 9.239
Network(s): 3 - 10
example$
</pre> </dd>
</dl>
<p>Get all routes from the router at 12.1:</p>
<dl> 
 
<dd> <pre>example$ rtmpqry -a 12.1
3 - 10 distance 0 via 12.1
11 distance 0 via 12.1
12 distance 0 via 12.1
example$
</pre> </dd>
</dl> <h2>See Also</h2>
<p><a href="/docs/linux/man/3-atalk_aton/">atalk_aton</a>(3), <a href="/docs/linux/man/8-atalkd/">atalkd</a>(8), <a href="/docs/linux/man/1-getzones/">getzones</a>(1)</p> <h2>Author</h2>
<p>Contributors to the Netatalk Project (https://netatalk.io/contributors)</p>
