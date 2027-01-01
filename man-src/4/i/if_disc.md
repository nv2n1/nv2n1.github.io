---
title: "if_disc(4)"
name: "if_disc"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_disc/"
description: "disc – software discard network interface"
---

<p><code>disc</code> – software discard network interface</p> <h2>SYNOPSIS</h2>
<pre><code>device disc</code></pre><h2>DESCRIPTION</h2>
<p>The <code>disc</code> interface is a software discard mechanism which may be used for performance analysis and/or software testing. As with other network interfaces, the discard interface must have network addresses assigned for each address family with which it is to be used. These addresses may be set or changed with the <code>SIOCSIFADDR</code> <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2).</p>
<p>Each <code>disc</code> interface is created at runtime using interface cloning. This is most easily done with the <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) <code>create</code> command or using the <var>cloned_interfaces</var> variable in rc.conf(5).</p> <h2>SEE ALSO</h2>
<p>inet(4), <a href="/docs/linux/man/4-intro/">intro</a>(4)</p> <h2>HISTORY</h2>
<p>The <code>disc</code> device appears to have been derived from the lo(4) device around the time of 4.4BSD. This manpage was adapted from lo(4) and first appeared in FreeBSD 5.0.</p>
