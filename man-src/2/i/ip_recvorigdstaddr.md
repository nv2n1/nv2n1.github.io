---
title: "IP_RECVORIGDSTADDR(2)"
name: "ip_recvorigdstaddr"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ip_recvorigdstaddr/"
description: "ip_recvorigdstaddr – receive IP_ORIGDSTADDR control message"
---

<p>IP_RECVORIGDSTADDR – receive IP_ORIGDSTADDR control message</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;  /* Definition of IP* constants */
#include &lt;sys/socket.h&gt;
int setsockopt(int sockfd, IPPROTO_IP, IP_RECVORIGDSTADDR,
               const int *enable, sizeof(int));</code></pre><h2>DESCRIPTION</h2>
<p>This boolean option enables the <b>IP_ORIGDSTADDR</b> ancillary message in <b><a href="/docs/linux/man/2-recvmsg/">recvmsg</a></b>(2), in which the kernel returns the original destination address of the datagram being received.</p>
<p>The ancillary message contains a <b>sockaddr_in</b>(2type) structure.</p>
<p>Not supported for <b>SOCK_STREAM</b> sockets.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const). See <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2). See <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7).</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.29.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7)</p>
