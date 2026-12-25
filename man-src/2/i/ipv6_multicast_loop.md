---
title: "IPV6_MULTICAST_LOOP(2)"
name: "ipv6_multicast_loop"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ipv6_multicast_loop/"
description: "ipv6_multicast_loop – loop back sent multicast packets to local sockets"
---

<p>IPV6_MULTICAST_LOOP – loop back sent multicast packets to local sockets</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;  /* Definition of IP* constants */
#include &lt;sys/socket.h&gt;
int setsockopt(int sockfd, IPPROTO_IPV6, IPV6_MULTICAST_LOOP,
               const int *enable, sizeof(int));
int getsockopt(int sockfd, IPPROTO_IPV6, IPV6_MULTICAST_LOOP,
               int *enabled, sizeof(int));</code></pre><h2>DESCRIPTION</h2>
<p>Control whether the socket sees multicast packets that it has send itself.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-ipproto_ipv6/">IPPROTO_IPV6</a></b>(2const). See <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2). See <b><a href="/docs/linux/man/7-ipv6/">ipv6</a></b>(7).</p> <h2>HISTORY</h2>
<dl> 
<dt><b>IPV6_MULTICAST_LOOP</b></dt> 
<dd>POSIX.1-2001.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ip_multicast_loop/">IP_MULTICAST_LOOP</a></b>(2const), <b><a href="/docs/linux/man/2-ipproto_ipv6/">IPPROTO_IPV6</a></b>(2const), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/7-ipv6/">ipv6</a></b>(7)</p>
