---
title: "if_epair(4)"
name: "if_epair"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_epair/"
description: "epair – A pair of virtual back-to-back connected Ethernet interfaces"
---

<p><code>epair</code> – A pair of virtual back-to-back connected Ethernet interfaces</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device epair</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_epair_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>epair</code> is a pair of Ethernet-like software interfaces, which are connected back-to-back with a virtual cross-over cable.</p>
<p>Each <code>epair</code> interface pair is created at runtime using interface cloning. This is most easily done with the <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) <code>create</code> command or using the <var>cloned_interfaces</var> variable in rc.conf(5). While for cloning you only give either epair or epair&lt;n&gt; the <code>epair</code> pair will be named like epair&lt;n&gt;[ab]. This means the names of the first <code>epair</code> interfaces will be epair0a and epair0b.</p>
<p>Like any other Ethernet interface, an <code>epair</code> needs to have a network address. Each <code>epair</code> will be assigned a locally administered address by default, that is only guaranteed to be unique within one network stack. To change the default addresses one may use the SIOCSIFADDR <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) or <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) utility.</p>
<p>The basic intent is to provide connectivity between two virtual network stack instances. When connected to an if_bridge(4), one end of the interface pair can also be part of another (virtual) LAN. As with any other Ethernet interface, <code>epair</code> can have a vlan(4) configured on top of it.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-ioctl/">ioctl</a>(2), altq(4), bpf(4), if_bridge(4), vlan(4), <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5), rc.conf(5), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>epair</code> interface first appeared in FreeBSD 8.0.</p> <h2>AUTHORS</h2>
<p>The <code>epair</code> interface was written by Bjoern A. Zeeb, CK Software GmbH, under sponsorship from the FreeBSD Foundation.</p>
