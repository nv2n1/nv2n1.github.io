---
title: "IPV6_MTU_DISCOVER(2)"
name: "ipv6_mtu_discover"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ipv6_mtu_discover/"
description: "ipv6_mtu_discover – path maximum transfer unit size discovery"
---

<p>IPV6_MTU_DISCOVER – path maximum transfer unit size discovery</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;  /* Definition of IP* constants */
#include &lt;sys/socket.h&gt;
int setsockopt(int sockfd, IPPROTO_IPV6, IPV6_MTU_DISCOVER,
               const int *val, sizeof(int));
int getsockopt(int sockfd, IPPROTO_IPV6, IPV6_MTU_DISCOVER,
               int *val, sizeof(int));</code></pre><h2>DESCRIPTION</h2>
<p>Set or receive the Path MTU Discovery setting for a socket.</p>
<p>See <b><a href="/docs/linux/man/2-ip_mtu_discover/">IP_MTU_DISCOVER</a></b>(2const).</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-ipproto_ipv6/">IPPROTO_IPV6</a></b>(2const). See <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2). See <b><a href="/docs/linux/man/7-ipv6/">ipv6</a></b>(7).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ipproto_ipv6/">IPPROTO_IPV6</a></b>(2const), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/7-ipv6/">ipv6</a></b>(7)</p>
