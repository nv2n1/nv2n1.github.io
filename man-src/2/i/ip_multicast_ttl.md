---
title: "IP_MULTICAST_TTL(2)"
name: "ip_multicast_ttl"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ip_multicast_ttl/"
description: "ip_multicast_ttl – time-to-live value of outgoing multicast packets"
---

<p>IP_MULTICAST_TTL – time-to-live value of outgoing multicast packets</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;  /* Definition of IP* constants */
#include &lt;sys/socket.h&gt;
int setsockopt(int sockfd, IPPROTO_IP, IP_MULTICAST_TTL,
               const int *ttl, sizeof(int));
int getsockopt(int sockfd, IPPROTO_IP, IP_MULTICAST_TTL,
               int *ttl, sizeof(int));</code></pre><h2>DESCRIPTION</h2>
<p>Set or read the time-to-live value of outgoing multicast packets for this socket.</p>
<p>The default is 1 which means that multicast packets don't leave the local network unless the user program explicitly requests it.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const). See <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2). See <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7).</p> <h2>HISTORY</h2>
<p>Linux 1.2.</p> <h2>CAVEATS</h2>
<p>It is very important for multicast packets to set the smallest TTL possible.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7)</p>
