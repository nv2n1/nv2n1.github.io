---
title: "IPV6_ADDRFORM(2)"
name: "ipv6_addrform"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ipv6_addrform/"
description: "ipv6_addrform – turn an AF_INET6 socket into a socket of a different address family"
---

<p>IPV6_ADDRFORM – turn an AF_INET6 socket into a socket of a different address family</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;  /* Definition of IP* constants */
#include &lt;sys/socket.h&gt;
int setsockopt(int sockfd, IPPROTO_IPV6, IPV6_ADDRFORM,
               &amp;(const int){AF_INET}, sizeof(int));</code></pre><h2>DESCRIPTION</h2>
<p>Turn an <b>AF_INET6</b> socket into a socket of a different address family.</p>
<p>Only <b>AF_INET</b> is currently supported for that.</p>
<p>It is allowed only for IPv6 sockets that are connected and bound to a v4-mapped-on-v6 address.</p>
<p>This is useful to pass v4-mapped sockets as file descriptors to programs that don't know how to deal with the IPv6 API.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2). See <b><a href="/docs/linux/man/7-ipv6/">ipv6</a></b>(7).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ipproto_ipv6/">IPPROTO_IPV6</a></b>(2const), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/7-ipv6/">ipv6</a></b>(7)</p>
