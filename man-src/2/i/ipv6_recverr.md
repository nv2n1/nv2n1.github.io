---
title: "IPV6_RECVERR(2)"
name: "ipv6_recverr"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ipv6_recverr/"
description: "ipv6_recverr – extended reliable error message passing"
---

<p>IPV6_RECVERR – extended reliable error message passing</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;  /* Definition of IP* constants */
#include &lt;sys/socket.h&gt;
int setsockopt(int sockfd, IPPROTO_IPV6, IPV6_RECVERR,
               const int *enable, sizeof(int));
int getsockopt(int sockfd, IPPROTO_IPV6, IPV6_RECVERR,
               int *enabled, sizeof(int));</code></pre><h2>DESCRIPTION</h2>
<p>Control receiving of asynchronous error options.</p>
<p>See <b><a href="/docs/linux/man/2-ip_recverr/">IP_RECVERR</a></b>(2const).</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-ipproto_ipv6/">IPPROTO_IPV6</a></b>(2const). See <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2). See <b><a href="/docs/linux/man/7-ipv6/">ipv6</a></b>(7).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ip_recverr/">IP_RECVERR</a></b>(2const), <b><a href="/docs/linux/man/2-ipproto_ipv6/">IPPROTO_IPV6</a></b>(2const), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/3-cmsg/">cmsg</a></b>(3), <b><a href="/docs/linux/man/7-ipv6/">ipv6</a></b>(7)</p>
