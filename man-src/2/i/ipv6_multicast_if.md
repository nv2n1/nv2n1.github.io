---
title: "IPV6_MULTICAST_IF(2)"
name: "ipv6_multicast_if"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ipv6_multicast_if/"
description: "ipv6_multicast_if – local device for a multicast socket"
---

<p>IPV6_MULTICAST_IF – local device for a multicast socket</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;  /* Definition of IP* constants */
#include &lt;sys/socket.h&gt;
int setsockopt(int sockfd, IPPROTO_IPV6, IPV6_MULTICAST_IF,
               const int *ifindex, sizeof(int));
int getsockopt(int sockfd, IPPROTO_IPV6, IPV6_MULTICAST_IF,
               int *ifindex, sizeof(int));</code></pre><h2>DESCRIPTION</h2>
<p>Set the device for outgoing multicast packets on the socket.</p>
<p>This is allowed only for <b>SOCK_DGRAM</b> and <b>SOCK_RAW</b> socket.</p>
<p>The argument is a pointer to an interface index (see <b><a href="/docs/linux/man/7-netdevice/">netdevice</a></b>(7)) in an integer.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-ipproto_ipv6/">IPPROTO_IPV6</a></b>(2const). See <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2). See <b><a href="/docs/linux/man/7-ipv6/">ipv6</a></b>(7).</p> <h2>HISTORY</h2>
<dl> 
<dt><b>IPV6_MULTICAST_IF</b></dt> 
<dd>POSIX.1-2001.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ipproto_ipv6/">IPPROTO_IPV6</a></b>(2const), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/7-ipv6/">ipv6</a></b>(7)</p>
