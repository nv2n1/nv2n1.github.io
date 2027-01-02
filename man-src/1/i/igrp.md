---
title: "igrp(1)"
name: "igrp"
section: "1"
letter: "i"
url: "/docs/linux/man/1-igrp/"
description: "igrp – igrp route injector"
---

<p>igrp – igrp route injector</p> <h2>SYNOPSIS</h2>
<pre><code>igrp -i &lt;interface&gt; -v -f &lt;routes file&gt; -a &lt;as number&gt; -S &lt;spoofed source ip addrs&gt; -D &lt;destination router ip addrs&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>igrp</b> command. This manual page was written for the Debian distribution because the original program does not have a manual page.</p>
<p>IGRP is a tool for route injection. The routing protocol IGRP is no longer really widely used in the outside world, but for the first steps, we decided to use this one as a starting point.</p>
<p>The whole purpose is to define a routing table with all possible parameters by hand without having your system actually running any kind of dynamic routing and sending this information out to the routers. Since IGRP is a broadcast based protocol, the default behavior is to send these messages to the ip broadcast address (255.255.255.255). If you want to inject a route to a system remote from you, you have to address the 'update' accordingly and make sure that you send the packet(s) with the right source address, so the router accepts the update.</p>
<p>Before using the tool, you have to design your routing table you want to inject in the target router. It should contain data which makes your route the preferred one for the victim. The format is:</p>
<p>destination:delay:bandwidth:mtu:reliability:load:hopcount</p>
<p>where destination is the network (192.168.1.0), delay is in ms/10, bandwidth in MBit per second, MTU is the maximum transfer unit (1500 for ethernet), reliability and load are in percent (255=100%, 1=0%) and hopcount just in hops.</p>
<p>Empty lines and lines beginning with # are ignored.</p>
<p>-i &lt;interface&gt; interface</p>
<p>-v verbose</p>
<p>-f &lt;routes file&gt; file, which contains the routes (as much as you like)</p>
<p>-a &lt;autonomous system&gt; autonomous system the IGRP process is running on, use ASS to find it out or specify a range to use with -a START -b STOP to send updates to all AS from START to STOP (I highly recommend using ASS for this!!)</p>
<p>-S &lt;spoofed source IP&gt; maybe you need this</p>
<p>-D &lt;destination IP&gt; If you don't specify this, the broadcast address is used</p>
<p>If you want the routes to be persistent (after some testing around), make up a shell loop and run the program within this loop every 25-30 seconds, to keep the router believing your routes.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Vince Mulhollon &lt;vlm@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
