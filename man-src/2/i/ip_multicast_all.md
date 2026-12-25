---
title: "IP_MULTICAST_ALL(2)"
name: "ip_multicast_all"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ip_multicast_all/"
description: "ip_multicast_all – delivery policy of multicast messages"
---

<p>IP_MULTICAST_ALL – delivery policy of multicast messages</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;  /* Definition of IP* constants */
#include &lt;sys/socket.h&gt;
int setsockopt(int sockfd, IPPROTO_IP, IP_MULTICAST_ALL,
               const int *val, sizeof(int));</code></pre><h2>DESCRIPTION</h2>
<p>This option can be used to modify the delivery policy of multicast messages.</p>
<p>If set to 1 (default), the socket will receive messages from all the groups that have been joined globally on the whole system.</p>
<p>If set to 0, it will deliver messages only from the groups that have been explicitly joined (for example via <b><a href="/docs/linux/man/2-ip_add_membership/">IP_ADD_MEMBERSHIP</a></b>(2const)) on this particular socket.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const). See <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2). See <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7).</p> <h2>HISTORY</h2>
<p>Linux 2.6.31.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7)</p>
