---
title: "IP_HDRINCL(2)"
name: "ip_hdrincl"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ip_hdrincl/"
description: "IPPROTO_IP – include a user-supplied IP header"
---

<p>IPPROTO_IP – include a user-supplied IP header</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;  /* Definition of IP* constants */
#include &lt;sys/socket.h&gt;
int setsockopt(int sockfd, IPPROTO_IP, IP_HDRINCL,
               const int *enable, sizeof(int));</code></pre><h2>DESCRIPTION</h2>
<p>If enabled, the user supplies an IP header in front of the user data.</p>
<p>Valid only for <b>SOCK_RAW</b> sockets; see <b><a href="/docs/linux/man/7-raw/">raw</a></b>(7) for more information.</p>
<p>When this flag is enabled, the values set by <b><a href="/docs/linux/man/2-ip_options/">IP_OPTIONS</a></b>(2const), <b><a href="/docs/linux/man/2-ip_ttl/">IP_TTL</a></b>(2const), and <b><a href="/docs/linux/man/2-ip_tos/">IP_TOS</a></b>(2const) are ignored.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const). See <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2). See <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7).</p> <h2>HISTORY</h2>
<p>Linux 2.0.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7)</p>
