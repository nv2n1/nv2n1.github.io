---
title: "IP_MTU(2)"
name: "ip_mtu"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ip_mtu/"
description: "ip_mtu – path maximum transmission unit size"
---

<p>IP_MTU – path maximum transmission unit size</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;  /* Definition of IP* constants */
#include &lt;sys/socket.h&gt;
int getsockopt(int sockfd, IPPROTO_IP, IP_MTU,
               int *val, sizeof(int));</code></pre><h2>DESCRIPTION</h2>
<p>Retrieve the current known path MTU of the current socket.</p>
<p><b>IP_MTU</b> is valid only for <b><a href="/docs/linux/man/2-getsockopt/">getsockopt</a></b>(2), and can be employed only when the socket has been connected.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const). See <b><a href="/docs/linux/man/2-getsockopt/">getsockopt</a></b>(2). See <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7).</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.2.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const), <b><a href="/docs/linux/man/2-getsockopt/">getsockopt</a></b>(2), <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7)</p>
