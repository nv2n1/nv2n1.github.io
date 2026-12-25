---
title: "IP_NODEFRAG(2)"
name: "ip_nodefrag"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ip_nodefrag/"
description: "ip_nodefrag – don't defragmentate outgoing packets"
---

<p>IP_NODEFRAG – don't defragmentate outgoing packets</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;  /* Definition of IP* constants */
#include &lt;sys/socket.h&gt;
int setsockopt(int sockfd, IPPROTO_IP, IP_NODEFRAG,
               const int *val, sizeof(int));</code></pre><h2>DESCRIPTION</h2>
<p>If <i>val</i> is nonzero, the reassembly of outgoing packets is disabled in the netfilter layer.</p>
<p>This option is valid only for <b>SOCK_RAW</b> sockets.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const). See <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2). See <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7).</p> <h2>HISTORY</h2>
<p>Linux 2.6.36.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7)</p>
