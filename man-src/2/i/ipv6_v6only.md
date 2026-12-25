---
title: "IPV6_V6ONLY(2)"
name: "ipv6_v6only"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ipv6_v6only/"
description: "ipv6_v6only – restrict to IPv6 only"
---

<p>IPV6_V6ONLY – restrict to IPv6 only</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;  /* Definition of IP* constants */
#include &lt;sys/socket.h&gt;
int setsockopt(int sockfd, IPPROTO_IPV6, IPV6_V6ONLY,
               const int *enable, sizeof(int));</code></pre><h2>DESCRIPTION</h2>
<p>If this flag is set to true (nonzero), then the socket is restricted to sending and receiving IPv6 packets only. In this case, an IPv4 and an IPv6 application can bind to a single port at the same time.</p>
<p>If this flag is set to false (zero), then the socket can be used to send and receive packets to and from an IPv6 address or an IPv4-mapped IPv6 address.</p>
<p>The default value for this flag is defined by the contents of the file <i>/proc/sys/net/ipv6/bindv6only</i>. The default value for that file is 0 (false).</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-ipproto_ipv6/">IPPROTO_IPV6</a></b>(2const). See <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2). See <b><a href="/docs/linux/man/7-ipv6/">ipv6</a></b>(7).</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, Linux 2.4.21, Linux 2.6.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ipproto_ipv6/">IPPROTO_IPV6</a></b>(2const), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/7-ipv6/">ipv6</a></b>(7)</p>
