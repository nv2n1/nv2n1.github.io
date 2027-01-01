---
title: "if_edsc(4)"
name: "if_edsc"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_edsc/"
description: "edsc – Ethernet discard network interface"
---

<p><code>edsc</code> – Ethernet discard network interface</p> <h2>SYNOPSIS</h2>
<pre><code>device edsc</code></pre><h2>DESCRIPTION</h2>
<p>The <code>edsc</code> interface is a software discard mechanism which may be used for performance analysis and software testing. It imitates an Ethernet device, which allows for its use in conjunction with such drivers as if_bridge(4) and vlan(4).</p>
<p>As with other network interfaces, an <code>edsc</code> interface must have network addresses assigned for each address family with which it is to be used. These addresses may be set or changed with the <code>SIOCSIFADDR</code> <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) or <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) utility.</p>
<p>Each <code>edsc</code> interface is created at runtime using interface cloning. This is most easily done with the <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) <code>create</code> command or using the <var>cloned_interfaces</var> variable in rc.conf(5).</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-ioctl/">ioctl</a>(2), arp(4), if_bridge(4), inet(4), <a href="/docs/linux/man/4-intro/">intro</a>(4), vlan(4), rc.conf(5), <a href="/docs/linux/man/8-arp/">arp</a>(8), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>edsc</code> device was derived from the disc(4) device and first appeared in FreeBSD 6.3. This manpage was adapted from disc(4).</p> <h2>CAVEATS</h2>
<p>Since outgoing packets are just discarded by <code>edsc</code>, ARP requests stay unreplied. Consequently, an IP packet cannot be sent via <code>edsc</code> until a static arp(4) entry is created for its next hop using <a href="/docs/linux/man/8-arp/">arp</a>(8).</p>
<p>Initially an <code>edsc</code> interface has a zero link level address. It can be changed with <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) <code>lladdr</code> if needed.</p>
