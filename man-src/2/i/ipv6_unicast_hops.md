---
title: "IPV6_UNICAST_HOPS(2)"
name: "ipv6_unicast_hops"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ipv6_unicast_hops/"
description: "ipv6_unicast_hops – unicast hop limit"
---

<p>IPV6_UNICAST_HOPS – unicast hop limit</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;  /* Definition of IP* constants */
#include &lt;sys/socket.h&gt;
int setsockopt(int sockfd, IPPROTO_IPV6, IPV6_UNICAST_HOPS,
               const int *hops, sizeof(int));</code></pre><h2>DESCRIPTION</h2>
<p>Set the unicast hop limit for the socket.</p>
<p>A value of <b>-1</b> means use the route default; otherwise it should be in the range [<b>0</b>, <b>255</b>].</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-ipproto_ipv6/">IPPROTO_IPV6</a></b>(2const). See <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2). See <b><a href="/docs/linux/man/7-ipv6/">ipv6</a></b>(7).</p> <h2>HISTORY</h2>
<dl> 
<dt><b>IPV6_UNICAST_HOPS</b></dt> 
<dd>POSIX.1-2001.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ipproto_ipv6/">IPPROTO_IPV6</a></b>(2const), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/7-ipv6/">ipv6</a></b>(7)</p>
