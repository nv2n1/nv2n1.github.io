---
title: "IP_UNBLOCK_SOURCE(2)"
name: "ip_unblock_source"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ip_unblock_source/"
description: "ip_unblock_source – unblock multicast source"
---

<p>IP_UNBLOCK_SOURCE – unblock multicast source</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;  /* Definition of IP* constants */
#include &lt;sys/socket.h&gt;
int setsockopt(int sockfd, IPPROTO_IP, IP_UNBLOCK_SOURCE,
               const struct ip_mreq_source *src,
               sizeof(struct ip_mreq_source));</code></pre><h2>DESCRIPTION</h2>
<p>Unblock previously blocked multicast source.</p>
<p>Fails with <b>EADDRNOTAVAIL</b> when given source is not being blocked.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const). See <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2). See <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7).</p> <h2>HISTORY</h2>
<p>Linux 2.4.22, Linux 2.5.68.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7)</p>
