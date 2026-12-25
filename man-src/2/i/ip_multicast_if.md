---
title: "IP_MULTICAST_IF(2)"
name: "ip_multicast_if"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ip_multicast_if/"
description: "ip_multicast_if – local device for a multicast socket"
---

<p>IP_MULTICAST_IF – local device for a multicast socket</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;  /* Definition of IP* constants */
#include &lt;sys/socket.h&gt;
int setsockopt(int sockfd, IPPROTO_IP, IP_MULTICAST_IF,
               const void val[size], size_t size);
int getsockopt(int sockfd, IPPROTO_IP, IP_MULTICAST_IF,
               struct in_addr *val, sizeof(struct in_addr));</code></pre><h2>DESCRIPTION</h2>
<p>Set the local device for a multicast socket.</p>
<p>The argument for <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2) is an <b><a href="/docs/linux/man/2-ip_mreqn/">ip_mreqn</a></b>(2type) or (since Linux 3.5) <b><a href="/docs/linux/man/2-ip_mreq/">ip_mreq</a></b>(2type) structure, or an <b>in_addr</b>(2type) structure. (The kernel determines which structure is being passed based on the size passed in <i>size</i>.)</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const). See <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2). See <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7).</p> <h2>HISTORY</h2>
<p>Linux 1.2.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const), <b>in_addr</b>(2type), <b><a href="/docs/linux/man/2-ip_mreqn/">ip_mreqn</a></b>(2type), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7)</p>
