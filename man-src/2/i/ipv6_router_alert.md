---
title: "IPV6_ROUTER_ALERT(2)"
name: "ipv6_router_alert"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ipv6_router_alert/"
description: "ipv6_router_alert – pass forwarded packets containing a router alert hop-by-hop to this socket"
---

<p>IPV6_ROUTER_ALERT – pass forwarded packets containing a router alert hop-by-hop to this socket</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;  /* Definition of IP* constants */
#include &lt;sys/socket.h&gt;
int setsockopt(int sockfd, IPPROTO_IPV6, IPV6_ROUTER_ALERT,
               const int *val, sizeof(int));</code></pre><h2>DESCRIPTION</h2>
<p>Pass forwarded packets containing a router alert hop-by-hop option to this socket.</p>
<p>Allowed only for <b>SOCK_RAW</b> sockets.</p>
<p>The tapped packets are not forwarded by the kernel, it is the user's responsibility to send them out again.</p>
<p>A positive integer indicates a router alert option value to intercept. Packets carrying a router alert option with a value field containing this integer will be delivered to the socket. A negative integer disables delivery of packets with router alert options to this socket.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-ipproto_ipv6/">IPPROTO_IPV6</a></b>(2const). See <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2). See <b><a href="/docs/linux/man/7-ipv6/">ipv6</a></b>(7).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ipproto_ipv6/">IPPROTO_IPV6</a></b>(2const), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/3-cmsg/">cmsg</a></b>(3), <b><a href="/docs/linux/man/7-ipv6/">ipv6</a></b>(7)</p>
