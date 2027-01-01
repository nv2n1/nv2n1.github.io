---
title: "me(4)"
name: "me"
section: "4"
letter: "m"
url: "/docs/linux/man/4-me/"
description: "me – encapsulating network device"
---

<p><code>me</code> – encapsulating network device</p> <h2>SYNOPSIS</h2>
<p>To compile the driver into the kernel, place the following line in the kernel configuration file:</p><p>device me</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_me_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>me</code> network interface pseudo device encapsulates datagrams into IP. These encapsulated datagrams are routed to a destination host, where they are decapsulated and further routed to their final destination.</p>
<p><code>me</code> interfaces are dynamically created and destroyed with the <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) <code>create</code> and <code>destroy</code> subcommands.</p>
<p>This driver corresponds to RFC 2004. Datagrams are encapsulated into IP with a shorter encapsulation. The original IP header is modified and the modifications are inserted between the so modified header and the original payload. The protocol number 55 is used for outer header.</p> <h2>NOTES</h2>
<p>For correct operation, the <code>me</code> device needs a route to the decapsulating host that does not run over the tunnel, as this would be a loop.</p> <h2>SEE ALSO</h2>
<p>gif(4), gre(4), inet(4), ip(4), netintro(4), <a href="/docs/linux/man/5-protocols/">protocols</a>(5), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p> <h2>AUTHORS</h2>
<p>Andrey V. Elsukov &lt;<a href="mailto:ae@FreeBSD.org">ae@FreeBSD.org</a>&gt;</p>
