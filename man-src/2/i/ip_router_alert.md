---
title: "IP_ROUTER_ALERT(2)"
name: "ip_router_alert"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ip_router_alert/"
description: "ip_router_alert – pass all to-be forwarded packets"
---

<p>IP_ROUTER_ALERT – pass all to-be forwarded packets</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;  /* Definition of IP* constants */
#include &lt;sys/socket.h&gt;
int setsockopt(int sockfd, IPPROTO_IP, IP_ROUTER_ALERT,
               const int *enable, sizeof(int));</code></pre><h2>DESCRIPTION</h2>
<p>Pass all to-be forwarded packets with the IP Router Alert option set to this socket.</p>
<p>Valid only for raw sockets.</p>
<p>This is useful, for instance, for user-space RSVP daemons.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const). See <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2). See <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7).</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.2.</p> <h2>CAVEATS</h2>
<p>The tapped packets are not forwarded by the kernel; it is the user's responsibility to send them out again.</p>
<p>Socket binding is ignored, such packets are filtered only by protocol.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7)</p>
