---
title: "IPV6_RECVPKTINFO(2)"
name: "ipv6_recvpktinfo"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ipv6_recvpktinfo/"
description: "ipv6_recvpktinfo – set delivery of the IPV6_PKTINFO control message on incoming datagrams"
---

<p>IPV6_RECVPKTINFO – set delivery of the IPV6_PKTINFO control message on incoming datagrams</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;  /* Definition of IP* constants */
#include &lt;sys/socket.h&gt;
int setsockopt(int sockfd, IPPROTO_IPV6, IPV6_RECVPKTINFO,
               const int *enable, sizeof(int));</code></pre><h2>DESCRIPTION</h2>
<p>Set delivery of the <b>IPV6_PKTINFO</b> control message on incoming datagrams. Such control messages contain a <i>struct in6_pktinfo</i>, as per RFC 3542.</p>
<p>Allowed only for <b>SOCK_DGRAM</b> or <b>SOCK_RAW</b> sockets.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-ipproto_ipv6/">IPPROTO_IPV6</a></b>(2const). See <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2). See <b><a href="/docs/linux/man/7-ipv6/">ipv6</a></b>(7).</p> <h2>HISTORY</h2>
<p>Linux 2.6.14.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ipproto_ipv6/">IPPROTO_IPV6</a></b>(2const), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/3-cmsg/">cmsg</a></b>(3), <b><a href="/docs/linux/man/7-ipv6/">ipv6</a></b>(7)</p>
