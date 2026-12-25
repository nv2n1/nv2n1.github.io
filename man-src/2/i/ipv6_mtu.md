---
title: "IPV6_MTU(2)"
name: "ipv6_mtu"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ipv6_mtu/"
description: "ipv6_mtu – path maximum transmission unit size"
---

<p>IPV6_MTU – path maximum transmission unit size</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;  /* Definition of IP* constants */
#include &lt;sys/socket.h&gt;
int setsockopt(int sockfd, IPPROTO_IPV6, IPV6_MTU,
               const int *val, sizeof(int));
int getsockopt(int sockfd, IPPROTO_IPV6, IPV6_MTU,
               int *val, sizeof(int));</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>getsockopt</b>():</dt> 
<dd>Retrieve the current known path MTU of the current socket. Valid only when the socket has been connected.</dd> 
<dt><b>setsockopt</b>():</dt> 
<dd>Set the MTU to be used for the socket. The MTU is limited by the device MTU or the path MTU when path MTU discovery is enabled.</dd>
</dl> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-ipproto_ipv6/">IPPROTO_IPV6</a></b>(2const). See <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2). See <b><a href="/docs/linux/man/7-ipv6/">ipv6</a></b>(7).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ipproto_ipv6/">IPPROTO_IPV6</a></b>(2const), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/7-ipv6/">ipv6</a></b>(7)</p>
